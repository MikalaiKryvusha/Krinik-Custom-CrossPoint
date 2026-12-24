# Bug 30 — unsafe simulator run reset and stale Windows test paths

**Created:** 2026-12-24 22:50 +03:00 · **Source:** project review, STATUS (December 22), EXP-0015/0037
**Priority:** high · **Status:** fixed

## Plan

**Goal vector.** Protect QA evidence and restore repeatable Windows checks after the MSYS2 move.

**Acceptance criteria.** A missing name, path traversal, a template or an unrelated existing
directory must fail before changing any sentinel file. A new named run and its repeat must
each start with a clean copy. From plain Git Bash a selected host test must actually execute
using UCRT64. A missing simulator must return failure. A successful headless run must leave
a readable screenshot and log. Keep the existing WAIT timing guard and the known-failure policy.

**Steps**

- [x] Reproduce the unsafe reset on a disposable copy. Check both executable toolchain paths.
- [x] Confine resets to owned runs and propagate launch failures. Share Windows PATH setup.
- [x] Review independently, then run the regression cases, a host target and the simulator.

**Verification.** Use a disposable workspace under `.tmp` for negative paths in
`tools/check_test_runners.sh`. Record the real Git Bash commands, checks and traces in
`testcases/reports/2026-12-24_windows_runners.md`.

**Risks.** High — data loss, never run the old reset against real QA data. Medium — cached
absolute compiler paths, reconfigure locally. Medium — old run directories lack proof of
ownership, leave them intact and request a different name.

## Symptom and cause

`tools/sim_run.sh` used the first argument directly as a recursive deletion target and
swallowed nonzero simulator exits. Both runners still searched the former MSYS2 directory.
The December 19 change updated only the simulator comment in executable scripts.
Both local CMake caches still name the former Ninja and C++ paths.

## ✅ STATUS: DONE (2026-12-24 23:00 +03:00)

The guard refuses an unknown directory, a source below the destination or a missing
name. Page setup now edits the single disposable copy. Both launchers use the same
UCRT64 path. TARGETS rejects an empty selection. [Report](../testcases/reports/2026-12-24_windows_runners.md).
