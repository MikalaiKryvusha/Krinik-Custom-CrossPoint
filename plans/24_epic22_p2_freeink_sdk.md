# Plan 24 — Rebase the KCCP FreeInk SDK onto the CrossPoint 2.1.0rc pin

> **Created:** 2026-12-10 · **Parent:** [epic 22, phase 2](22_EPIC_crosspoint_210rc_rebase.md#фазы-и-условия-перехода) · **Status:** SDK replay and host checks complete 2026-12-10 16:13 +03:00. The [firmware replay](25_epic22_p3_firmware_replay.md) has the tested SDK locally. · **Outbound:** —

## Goal vector

- **Achieve.** Rebase the local SDK series ending at `548b401f` onto `de19f154` for the firmware trial.
- **Maintain.** Keep RC text antialiasing and SD/USB safety with KCCP absolute-image and shade transitions, mounted-volume type, and precise frontlight behavior. The [approved conflict map](../researches/2026-12-10_crosspoint_210rc_rebase.md#карта-для-обсуждения) is the behavior basis.
- **Avoid.** Keep the original firmware checkout, SDK pin, and pending 1.1.4 snapshot available for comparison.

## Acceptance criteria

1. The SDK trial descends from `de19f154`, has no unmerged paths, and its range diff accounts for the complete original series. The original firmware status, SDK pin and saved snapshot retain their starting identities.
2. The display host harness observes RC text AA and both KCCP absolute-image transitions, including a shade update and the next refresh. The SDK SD and USB harnesses assert save recovery and USB teardown, and distinguish mounted FAT type, an empty volume, and scan failure. The frontlight harnesses exercise the upstream I²C profile and KCCP dithering threshold.
3. The exact SDK revision is available locally to the firmware trial. Record consumer builds and simulator/device observations when their firmware phase can run. Both X4 Pro builds and physical display behavior are explicit gates in epic 22.

## Execution checklist

- [x] Confirm the isolated trial is at `4b2ee770` on top of `de19f154`. Record toolchain availability and starting source state.
- [x] Resolve the SD diagnostic interface and the overlapping checked usage implementation. Keep the protected upstream writes and add mounted and unmounted fixtures.
- [x] Resolve the display interface, driver sequences and the recording-bus tests. Keep the KCCP absolute-image path and the RC text-only AA path.
- [x] Resolve the board and frontlight changes. Keep the KCCP build flags, PWM resolution and raw-duty path alongside the upstream I²C changes.
- [x] Re-read each staged resolution, complete the SDK replay, and reconcile `git range-diff` against the [conflict inventory](../researches/2026-12-10_crosspoint_210rc_rebase.md). Of 21 original commits, 18 were replayed, one SD change already existed upstream, and two commits cancel each other.
- [x] Run the [SDK host harnesses](https://github.com/Free-Ink/freeink-sdk/blob/de19f154/docs/testing.md) under the existing native Windows toolchain. [Host report](../testcases/reports/2026-12-10_crosspoint_210rc_sdk.md)
- [x] Record the phase verdict with an independent review, show the SDK revision and its ancestor proof, and make pin `e0447a9e` available in `.tmp/cp210-rebase/firmware/freeink-sdk`.

## Verification

| Smoke or dimension | Expected observation |
|---|---|
| Display protocol, positive | The Pro recording bus observes both supported panel identities, a complete gray image refresh, and RC text AA's window eligibility checks. |
| Display state transitions | After inversion and a KCCP shade update over a Direct image, the recording bus shows the ordered DU and GC passes. A single-buffer build defers that cleanup to Half refresh. A dual-buffer build takes its whole-frame fallback when opening the shade. |
| SD state and failure boundaries | FAT type on mounted and unmounted volumes, zero used space versus scan failure, recovery from interrupted replacement and USB teardown with an in-flight write. |
| Light state and threshold | The RC Picco fixture covers I²C wake, failure, retry and off/on. The established KCCP dither checks cover the 9%/10% boundary and duty behavior. |
| History and preservation | Both pinned baselines resolve. The SDK ancestor check passes, backup snapshot stays `f3de415d`, and the source checkout still has the same pending files. |

Real panel contrast, physical light output and on-card behavior need an integrated firmware run. Host evidence covers command sequences and modeled peripheral behavior. Prior setup lessons are [EXP-0007](../EXPERIENCE.md#exp-0007--2026-11-09---build-git-crlf) for line endings and EXP-0040 for isolated build directories.

## Replay decisions

- `4b2ee770`: co-located the two SD declarations and added mounted/unmounted cases to the existing host fixture.
- `d54160cd`: kept both window interfaces and both sets of Pro harness cases. The RC text update and KCCP absolute-image rectangle remain separate entry points.
- `2fdc4576`: kept the RC text AA state invalidation and the KCCP pending-gray predicate for the following clean.
- `04a247fa` and adjacent revert `4feaf66d`: omit the pair from the replay. `git diff --exit-code 04a247fa^ 4feaf66d` proves that the pair has an empty final delta. This preserves current behavior and avoids merging an obsolete delay into the RC text/absolute dispatch.
- `50196ef1`: absorbed by RC commit `121d6440`. The two-commit range diff shows the same checked return, cache, legacy wrapper, clamp and cases. Keep the RC implementation and the FAT-type coverage introduced at the beginning of the replay.
- `25615e0b`, `121765c2`, `f75cf959` and `40ce5c37`: keep the upstream E1001 profile, Picco table and I²C lock, and retain the KCCP X4 Pro frequency, resolution, debug log level and fractional duty path.
- SDK trial `727c3c61` is a descendant of `de19f154`. Git's range diff displays the first FAT-type commit as dropped and inserted because its two fixture files lower the similarity score. Their old and new changes were checked directly.
- The SDK trial inherits `core.autocrlf=true` and checks out shell harnesses as CRLF. Read their LF text for Bash or use the equivalent compiler commands directly. Both choices keep the SDK source and original checkout configuration independent of the test stand.
- The new text-AA control failed on `727c3c61`: the image rectangle wrote B/W pixels while the driver still exposed the previous AA history. Both rectangle implementations now decline during active on-panel text AA. The approved image-shade route stays available after an absolute paint, and the facade retains its existing normal-refresh fallback.
- RC `de19f154` and replay `727c3c61` both failed to compile the Picco frontlight harness at `BoardConfig::driveReleasingHold` because its fake GPIO header lacked `gpio_set_level`. The same SDK already supplies that fake in the Picco input harness. Add it to the frontlight test header. Production GPIO code keeps the RC implementation.
- Picco YRD's retained-gray fixture passed on RC `de19f154` and failed after the replay at the expected two activations. KCCP `3ec71096` supplied an X4 Pro booster settle activation that was running on every SSD1677 factory image path. Limit it to the documented X4 Pro board. The Pro and Picco fixtures independently cover both sides.
