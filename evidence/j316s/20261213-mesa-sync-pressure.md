# Borealis cross-process test reporting on J316S

On 2026-12-13 the saved Linux boot ran the Python synchronization runner from [ba3f4838a683](https://github.com/aurora-silicon/mesa/commit/ba3f4838a68399eba6bd50cab5bce7c43ab97e9a) and [5b17e9819b37](https://github.com/aurora-silicon/mesa/commit/5b17e9819b37bda400ad34717367f4c1eb5c4405) under Python 3.15.2. The kernel was `7.3.0-8b06c2bae9f9-48687699427.1-aurora-edge` with Aura `dev-b93a92cf49ae`.

The synchronization runner groups four processes for `cross-process-pressure`. If a device cannot run the [two-queue layer test](https://github.com/aurora-silicon/mesa/issues/1427), exit 77 from that member used to count toward a group pass when another member passed. The candidate reports a skip.

Each revision ran the following checks with its own runner and the shipped manifest. The test directory contained short-lived executables with controlled exit statuses. The first command used the unit tests adjacent to the runner.

```sh
python3 -B -m unittest -v test_runner
python3 -B runner.py --bindir "$testdir" --seed 716 --timeout 8 --repetitions 3 cross-process-pressure
```

| Check | Baseline | Candidate |
| --- | --- | --- |
| Runner unit tests | 16/16 | 17/17 |
| One member skips and three pass | 3 PASS | 3 SKIP |
| Two members skip and two pass | 3 PASS | 3 SKIP |
| A skipped member and three passes with the group listed as an expected failure | 3 XPASS | 3 SKIP |
| A failure and a skip | 3 FAIL | 3 FAIL |
| Missing required executable and a failure | 3 HARNESS_ERROR | 3 HARNESS_ERROR |
| Four passes | 3 PASS | 3 PASS |

The 12 scenarios included a skipped final member, all skipped, expected failures and a second independent case. All 36 group records per revision retained the expected member statuses. The suite returned 77 when the candidate skipped every selected group and 0 when the independent case also passed.

This tests the host runner only. The child processes did not access Vulkan. GPU status and pixel results remain unchanged. The boot entry and running kernel were unchanged, boot success was set and the next entry was empty. SELinux stayed enforcing. No failed units, GPU errors or denials were observed. The temporary test tree was removed.

## Incomplete JSON output

The saved Linux boot on J316S ran the [baseline](https://github.com/aurora-silicon/mesa/commit/b9e15c4f7a54a3821606466db1d14efb4cd36010) and [candidate](https://github.com/aurora-silicon/mesa/commit/8d92b81a02c494dcddb8155ce15eb13b3f6aa73c) under Python 3.15.2 on 2026-12-13. Kernel `7.3.0-8b06c2bae9f9-48687699427.1-aurora-edge`, Aura `dev-b93a92cf49ae`. The baseline passed 17 unit tests. The candidate passed 19, including closed pipes and a full output device.

For each version run `python3 -B -m unittest -v test_runner` in `src/asahi/vulkan/tests/sync`. Then use a one-case manifest with a strict child that appends to a counter file and exits 0, 77 or 1. Also test a missing required executable. Request three repetitions of each case with normal stdout, a regular JSONL file, a pipe with the read end already closed and `--jsonl /dev/full`. The 16 results per version matched the host replay.

| Output | Baseline exit | Candidate exit |
| --- | --- | --- |
| Normal stdout or file | 0, 77, 1, 2 respectively | 0, 77, 1, 2 respectively |
| Closed pipe | 0 for all four | 2 for all four |
| Full device | 1 with traceback | 2 without traceback |

Both versions stopped at the first lost record. The candidate reports the output failure on stderr. The missing executable never started. No GPU workload ran in this reporting test. The saved boot and health snapshots matched. No GPU errors, access denials or failed units appeared.
