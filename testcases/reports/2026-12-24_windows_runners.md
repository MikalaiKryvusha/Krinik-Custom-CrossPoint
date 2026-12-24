# Test run report — Windows host and simulator runners

**Created:** 2026-12-24 23:00 +03:00 · **Run by:** the agent · **Version/build:** KCCP tools on 8a4af9e

## 1. Work

[Bug 30](../../bugs/30_DONE_windows_test_runners.md). Preserve unrelated data, run real tests from Git Bash and surface failures.
INTENT: the old runners trusted arbitrary destinations and process output. The project map requires fresh cards and observed test results. Reject unsafe resets and incomplete runs.

## 2. Contour

Windows 11 Pro, Git Bash, UCRT64, Ninja, CMake 4.4.5. Local firmware 9cbf7708 with inherited edits.
For the simulator copy `.tmp/pr11/bin/after.exe` (d078739a) to `.tmp/qa30/firmware/.pio/build/x4/program.exe`.
Use the default template with no books. Times below are 2026-12-24 Minsk (+03:00).

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-24 22:51:02 | `sh .tmp/qa30/tools/sim_run.sh '' '100:QUIT' ''` on a disposable pre-fix copy only | 1, template sentinel lost |
| 2 | 2026-12-24 22:51:26 | `TARGETS=AbsoluteGrayscaleTest sh tools/host_tests.sh` before the fix | 2, CMake missing |
| 3 | 2026-12-24 22:55:28, 22:56:54 | `. tools/ucrt64.sh` then `cmake --fresh -S "$fw/test" -B "$fw/build/test" -G Ninja -DFETCHCONTENT_FULLY_DISCONNECTED=ON -DFETCHCONTENT_SOURCE_DIR_GOOGLETEST="$(cygpath -am firmware/build/test/_deps/googletest-src)"` for `fw=firmware` and `fw=.tmp/cp210-rebase/firmware` | 0 both |
| 4 | 2026-12-24 22:55:42, 22:57:24, 22:59:37 | `sh tools/check_test_runners.sh` | first interrupted by an edit, then 0 twice including final nested book case |
| 5 | 2026-12-24 22:57:17, 22:57:30, 22:59:06, 23:00:06 | `SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software FW_DIR=.tmp/qa30/firmware SIM_ENV=x4 SIM_TIMEOUT=20 sh tools/sim_run.sh qa30-20261224 '2000:SHOT:home;2600:QUIT' ''` | 0 each |
| 6 | 2026-12-24 22:58:17, 22:58:55 | `FW_DIR=firmware TARGETS=AbsoluteGrayscaleTest sh tools/host_tests.sh` | 0, 5 of 5 both times |
| 7 | 2026-12-24 22:58:44 | `GTEST_FILTER=MissingSuite.* FW_DIR=firmware TARGETS=AbsoluteGrayscaleTest sh tools/host_tests.sh` | 2 as expected, GoogleTest itself returned 0 |

## 4. Checks

Hygiene: shell syntax, independent diff review, disposable directory controls, inspection of both compiler caches.
Functional run: Git Bash built and executed AbsoluteGrayscaleTest. Read the five-test summary. The X4 Pro simulator logged Home and produced a legible Russian WebP with the file browser selected.

- Pass. Missing name, traversal, missing ownership marker, descending script times and nested card or book refused with exit 2. Missing program returned 127 through both runners.
- Pass. Source book, backup and position stayed intact. The new card contained the substitute. A sentinel added after the first real launch disappeared on the next launch.
- Pass. Both caches now point to F:/_devtools/msys64. The main checkout compiled the selected target. A pre-existing dangling-else warning remains in AbsoluteGrayscaleTest.cpp.

## 5. Found

- The initial reset erased the fixture. The December 19 path change had corrected a comment. Independent review caught nested inputs and the page wrapper modifying the source. All covered by the final checks.
TWINS: searched /f/ai_sandbox/msys64 - found 1 other executable site besides host_tests.sh: tools/sim_run.sh. Both now source tools/ucrt64.sh.

## 6. Traces

`.tmp/host_tests_AbsoluteGrayscaleTest.log`, local `.tmp/qa30-evidence/log.txt` and `.tmp/qa30-evidence/shots/home.webp`. Repeatable guard in `tools/check_test_runners.sh`.

## 7. Verdict

Pass for bug 30. Verified with caveats. Only the selected host target ran. The page wrapper was exercised on error paths with a synthetic book. No complete page-turn session, firmware rebuild or physical reader test.
