# SPDX-License-Identifier: GPL-2.0-only
"""Offline regression tests for sweep_matrix.py."""
import unittest
from unittest.mock import call, patch

import yaml

import sweep_matrix as sweep


class MatrixTests(unittest.TestCase):
    features = [
        {"id": "touchid-internal", "name": "Internal", "boards": ["j700"]},
        {"id": "touchid-external", "name": "Magic Keyboard"},
        {"id": "notch", "name": "Notch", "boards": ["j714s"]},
        {"id": "other", "name": "Other", "boards": []},
    ]

    def test_sparse_status_is_not_the_roster(self):
        status = {
            "touchid-internal": {"state": "working", "evidence": "internal receipt"},
            "notch": {"state": "working", "evidence": "wrong board"},
            "obsolete": {"state": "working", "evidence": "old receipt"},
        }
        rows = sweep.matrix("j700", self.features, status)
        self.assertEqual([row.key for row in rows], ["touchid-internal", "touchid-external", "other"])
        self.assertEqual(rows[1], ("touchid-external", "untested", None, None, "absent", "Magic Keyboard"))
        self.assertNotIn("touchid-external", status)
        self.assertEqual(rows[2].state, "untested")
        report = sweep.render("j700", "tip", "tip", self.features, status)
        self.assertIn("3 applicable, 1 with a status key, 2 absent", report)
        self.assertIn("1 working · 0 partial · 0 broken · 2 untested", report)

    def test_unknown_cannot_be_promoted_by_metadata(self):
        for entry in (None, {}, {"state": "unknown"}, {"state": "PASS", "evidence": "x"}):
            with self.subTest(entry=entry):
                row = sweep.matrix("j700", self.features, {"touchid-external": entry})[1]
                self.assertEqual((row.state, row.source), ("untested", "unknown"))

    def test_updated_external_record_and_na(self):
        status = {
            "touchid-external": {"state": "partial", "evidence": "external receipt"},
            "other": {"state": "na", "note": "not installed"},
            "touchid-internal": {"state": "broken", "issue": "open issue"},
        }
        report = sweep.render("j700", "tip", "previous", self.features, status)
        self.assertIn("Historical or alternate snapshot", report)
        self.assertIn("3 in scope, 2 applicable", report)
        self.assertIn("0 working · 1 partial · 1 broken · 0 untested · 1 na", report)
        self.assertEqual(report.count("touchid-external"), 1)

    def test_reject_unsupported_claims_and_ambiguous_input(self):
        for state in ("working", "partial", "broken", "na"):
            with self.subTest(state=state), self.assertRaises(ValueError):
                sweep.matrix("j700", self.features, {"other": {"state": state}})
        with self.assertRaisesRegex(ValueError, "duplicate feature"):
            sweep.matrix("j700", self.features * 2, {})
        with self.assertRaisesRegex(ValueError, "invalid boards"):
            sweep.matrix("j700", [{"id": "x", "boards": "j7000"}], {})
        with self.assertRaisesRegex(ValueError, "duplicate YAML key"):
            yaml.load("features: {x: {state: partial, state: working}}", Loader=sweep.UniqueLoader)

    @patch("sweep_matrix.git")
    def test_missing_tip_blob_never_uses_checkout(self, git):
        git.side_effect = ["tip\n", "features: []", ValueError("missing blob")]
        with self.assertRaisesRegex(ValueError, "status/j700.yml unavailable offline at tip"):
            sweep.snapshot(".", "j700", None)
        self.assertEqual(git.call_args_list, [
            call(".", "rev-parse", "--verify", "--end-of-options", sweep.MAIN + "^{commit}"),
            call(".", "show", "tip:features.yml"),
            call(".", "show", "tip:status/j700.yml"),
        ])

    @patch("sweep_matrix.git")
    def test_both_inputs_are_pinned_even_if_ref_moves(self, git):
        git.side_effect = ["tip\n", "old\n", "features: [{id: new, name: New}]", "features: {}"]
        report = sweep.render("j700", *sweep.snapshot(".", "j700", "HEAD"))
        self.assertIn("Historical or alternate snapshot", report)
        self.assertIn("1 untested", report)
        self.assertEqual(git.call_args_list[-2:], [
            call(".", "show", "old:features.yml"),
            call(".", "show", "old:status/j700.yml"),
        ])


if __name__ == "__main__":
    unittest.main()
