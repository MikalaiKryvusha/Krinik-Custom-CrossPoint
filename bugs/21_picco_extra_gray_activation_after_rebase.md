# Bug 21 — The SDK replay adds an activation to Picco YRD's retained-gray update

**Status:** Fixed and verified on the recording-bus fixture. Hardware observation pending.
**Version/build:** SDK replay `727c3c61` over `de19f154` · **When/context:** 2026-12-10 16:10 +03:00, epic 22 phase 2
**Severity:** S2 · **Fixing:** this session

**Goal vector.** Preserve the RC Picco image sequence and the KCCP X4 Pro's separate booster activation after power-off.

**Fix accepted when.** `run_picco.py` observes two activations for a retained-gray overlay on the YRD fixture, and `run_pro.py` observes a separate `0xC0` activation before the X4 Pro's `0xCC` factory gray paint when the panel starts powered down.

## Symptom and reproduction

Run `python3 libs/display/FreeInkDisplay/test/host/run_picco.py` in the replayed SDK. On the YRD fixture, `expectRetainedGrayStrip` stops at `planes == 2 && activations == 2u`. The same harness passes on the RC base `de19f154`. The host is Windows 11 with UCRT64 GCC 16.2.0 and the SDK's recording bus.

## Root cause and fix

KCCP change `3ec71096` calls `powerOn(bus)` inside the SSD1677 factory image path. Its observed symptom was uneven gray on the X4 Pro after a clean that powered down the panel. In the RC, the shared factory path also drives Picco retained-gray overlays. An unconditional call adds a third activation after a powered-down Picco update.

Use the existing X4 Pro board identity to scope the separate power-on. Keep the existing RC Picco and KCCP Pro assertions. Their recording-bus fixtures exercise the production driver.

TWINS: searched the SDK display drivers for the migrated booster settle and factory image branches. The unconditional call from `3ec71096` occurs once, in `Ssd1677Driver::displayGray`. The text AA and optional non-factory pre-power-up branches use their original RC conditions.

## Verification

Hygiene: `run_picco.py` exits 0 on the RC, fails on the unscoped replay, and exits 0 with the X4 Pro condition. `run_pro.py` exits 0 with its original X4 Pro cold/warm activations. Correction committed as `e0447a9e`.

Functional run: NONE

## Decisions made without the owner

- Applied the extra activation to the documented X4 Pro profile. The RC test supplies the expected result for Picco, and the original KCCP test supplies the expected result for X4 Pro.

## Links

- [SDK phase plan](../plans/24_epic22_p2_freeink_sdk.md)
- [Host run report](../testcases/reports/2026-12-10_crosspoint_210rc_sdk.md)
