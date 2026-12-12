#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Render a board sweep from one local hardware-validation commit, without fetching."""
import argparse
from collections import Counter
import os
import re
import subprocess
import sys
from typing import NamedTuple

import yaml

MAIN = "refs/remotes/origin/main"
STATES = ("working", "partial", "broken", "untested", "na")
REQUIRED = {"working": "evidence", "partial": "evidence", "broken": "issue", "na": "note"}


class Row(NamedTuple):
    key: str
    state: str
    date: object
    kernel: str | None
    source: str
    name: str


class UniqueLoader(yaml.SafeLoader):
    """Don't silently overwrite a result with a second copy of the same key."""

    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise ValueError(f"duplicate YAML key near line {node.start_mark.line + 1}")
        return mapping


def git(repo, *args):
    proc = subprocess.run(
        ["git", "--no-lazy-fetch", "-C", repo, *args],
        env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0",
                 GIT_ALLOW_PROTOCOL="", GIT_NO_REPLACE_OBJECTS="1"),
        capture_output=True, text=True,
    )
    if proc.returncode:
        raise ValueError(proc.stderr.strip() or "Git input unavailable")
    return proc.stdout


def snapshot(repo, board, revision):
    if not re.fullmatch(r"[a-z0-9-]+", board):
        raise ValueError("invalid board id")

    def resolve(ref):
        return git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()

    tip = resolve(MAIN)
    commit = resolve(revision) if revision else tip

    def read(path):
        try:
            obj = git(repo, "show", commit + ":" + path)
        except ValueError as exc:
            raise ValueError(f"{path} unavailable offline at {commit}. No fallback. {exc}") from exc
        doc = yaml.load(obj, Loader=UniqueLoader)
        if not isinstance(doc, dict) or "features" not in doc:
            raise ValueError(f"{path} lacks a features section")
        return doc["features"]

    return tip, commit, read("features.yml"), read(f"status/{board}.yml")


def matrix(board, features, status):
    """Use tools/hv applies semantics. Status is a sparse lookup, never the roster."""
    if status is None:
        status = {}
    if not isinstance(features, list) or not features or not isinstance(status, dict):
        raise ValueError("expected a feature list and a status mapping")
    rows = []
    seen = set()
    for feature in features:
        key = feature["id"]
        if key in seen:
            raise ValueError(f"duplicate feature {key}")
        seen.add(key)
        boards = feature.get("boards")
        if boards is not None and not isinstance(boards, list):
            raise ValueError(f"{key} has invalid boards")
        if boards and board not in boards:
            continue
        entry = status.get(key)
        if entry is None:
            entry = {}
        if not isinstance(entry, dict):
            raise ValueError(f"invalid status for {key}")
        state = entry.get("state")
        source = "recorded"
        if state not in STATES:
            state = "untested"
            source = "unknown" if key in status else "absent"
        field = REQUIRED.get(state)
        if field and (not isinstance(entry.get(field), str) or not entry[field].strip()):
            raise ValueError(f"{key} needs {field} for {state}")
        rows.append(Row(key, state, entry.get("date"), entry.get("kernel"), source, feature["name"]))
    if not rows:
        raise ValueError(f"no features for {board}")
    return rows


def render(board, tip, commit, features, status):
    rows = matrix(board, features, status)
    counts = Counter(row.state for row in rows)
    absent = sum(row.source == "absent" for row in rows)
    label = "Local origin/main" if tip == commit else "Historical or alternate snapshot"
    lines = [
        f"# {board} validation sweep", "",
        f"**{label}** `{commit}`.",
        f"Local origin/main resolves to `{tip}`." if tip != commit else "",
        "These are recorded states. This report runs no hardware tests and does not contact the remote.", "",
        f"{len(rows)} in scope, {len(rows) - counts['na']} applicable, "
        f"{len(rows) - absent} with a status key, {absent} absent.",
        " · ".join(f"{counts[state]} {state}" for state in STATES), "",
        "| Feature | State | Date | Kernel | Status key | Checklist |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    def cell(value):
        return str(value or "—").replace("|", r"\|").replace("\n", " ")

    for key, *values in rows:
        lines.append(f"| `{key}` | " + " | ".join(map(cell, values)) + " |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board")
    parser.add_argument("--repo", default=".", help="hardware-validation checkout")
    parser.add_argument("--revision", help="explicit local snapshot (default local origin/main)")
    args = parser.parse_args()
    try:
        report = render(args.board, *snapshot(args.repo, args.board, args.revision))
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
        parser.error(str(exc))
    sys.stdout.write(report)


if __name__ == "__main__":
    main()
