# Bug 26 — Mama release omitted the KCCP frontlight

**Status:** fixed in the locally prepared 1.1.4 pair · **Severity:** S2 · **Affected build:** X4 Pro Mama profile at `c48027b5`

**Build:** X4 Pro release environments at `c48027b5`, SDK `e0447a9e`.
**Environment:** PlatformIO, Windows. Inspect both resolved production environments.
**Evidence:** The Mama environment omitted four frontlight definitions consumed by `BoardConfig.h`, `FrontlightManager.cpp` and `SettingsList.cpp`.

## Description

The Mama release lost precise-temperature control and changed PWM resolution and frequency.

## Expected result

The firmware README promises the ordinary KCCP feature set plus the Mama Home entry. Both release images must use the 11-bit, 39,062 Hz frontlight and expose «Точная температура» in Display. Selecting the row must change the saved preference. Each build must retain its own version and OTA asset.

## Steps to reproduce

1. Check out firmware `c48027b5`. Run `pio project config --json-output`.
2. Compare the resolved X4 Pro and Mama release flags. Look up their defaults in the pinned SDK and the setting's condition in `src/SettingsList.cpp`.

## Actual result

Mama independently enumerated the board flags and omitted the PWM resolution, frequency, logarithmic curve and dithering. The SDK fell through to 10 bits and 25,000 Hz. The conditional in `src/SettingsList.cpp` excludes the precise-temperature row when dithering is disabled. The host driver test previously supplied its own flags, so a passing driver test could miss the release configuration error.

## Fix and verification

Both profiles now read the release flags from `kccp_x4pro_release`. Their version strings and Mama's Home feature remain in their respective environments. This changes the Mama configuration and uses the existing X4 Pro frontlight implementation. [Release pair checks](../testcases/reports/2026-12-10_114_local_release_pair.md)

## Status — done, 2026-12-10 23:03 +03:00

Hygiene: compared expanded PlatformIO profiles, ran the HAL/SDK harness, built both images and inspected the validated ESP32-S3 applications.

Functional run: in the Russian ordinary and Mama simulators the Display menu showed «Точная температура». Each profile saved 0, restarted, and saved 1 on the next toggle. The Mama Home entry and return to the book's Home screen passed.
