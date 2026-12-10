# Test run report — FreeInk SDK rebase for CrossPoint 2.1.0rc

**Created:** 2026-12-10 16:13 +03:00 · **Run by:** Codex · **Version/build:** KCCP SDK `e0447a9e`, RC base `de19f154`

## 1. Work

Check the display protocols and board profiles, SD and USB storage, and frontlight behavior in [epic 22 phase 2](../../plans/24_epic22_p2_freeink_sdk.md).

## 2. Contour

Native Windows 11, UCRT64 GCC 16.2.0 and Python 3.11. The tests compile SDK sources with register, bus and filesystem models. The HAL frontlight run uses the production KCCP HAL from the original firmware source and the trial SDK. No physical panel or SD was part of these runs.

## 3. Runs

PowerShell at the KCCP root. For Python harnesses, add the UCRT64 bin directory to `PATH` and set `TEMP` and `TMP` to `.tmp/cp210-rebase`. Native PowerShell wrapper `.tmp/cp210-rebase/run-sdk-native.ps1` uses the SDK shell runners' compiler flags and fixture sources.

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-10 16:07 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_pro.py` | 1, new AA-window assertion on unguarded replay `727c3c61` |
| 2 | 2026-12-10 16:09 +03:00 | `& '.tmp/cp210-rebase/run-sdk-native.ps1' -Suite SDCardManager` | 0, stream, raw SPI, SDMMC, startup errors, recovery and retry |
| 3 | 2026-12-10 16:09 +03:00 | `& '.tmp/cp210-rebase/run-sdk-native.ps1' -Suite UsbMassStorage` | 0, checked writes, flush failures and ownership |
| 4 | 2026-12-10 16:09 +03:00 | `& '.tmp/cp210-rebase/run-sdk-native.ps1' -Suite FrontlightManager -Sdk (Resolve-Path '.tmp/cp210-rebase/sdk-rc-baseline').Path` | 1, GPIO stub compile error also reproduced on the RC |
| 5 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_picco.py` | 1, YRD retained-image activation count before the board condition |
| 6 | 2026-12-10 16:11 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk-rc-baseline/libs/display/FreeInkDisplay/test/host/run_picco.py` | 0, same suite on RC |
| 7 | 2026-12-10 16:11 +03:00 | `& '.tmp/cp210-rebase/run-sdk-native.ps1' -Suite FrontlightManager` | 0, Picco and KCCP channel balance after test stub repair |
| 8 | 2026-12-10 16:11 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/test_frontlight_dither_on_sdk.py` | 0, X4 Pro with dithering on and off, X4 without frontlight |
| 9 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/hardware/BoardConfig/test/host/run_serial.py` | 0, six transports and simulator branches |
| 10 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_bus.py` | 0, interrupt, hook and fallback waiting |
| 11 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_uc8279.py` | 0, overlay, absolute, cleanup and wake |
| 12 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_uc8279c_a4.py` | 0, A4 fast cadence, grayscale, power |
| 13 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_uc8253_power.py` | 0, rollback, polling, baseline, power, direct gray |
| 14 | 2026-12-10 16:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_e1001.py` | 0, full and windowed fast refresh and deep sleep |
| 15 | 2026-12-10 16:12 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/text-aa-native.py` | 0, scalar parity across 400 pages |
| 16 | 2026-12-10 16:12 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/papermono-native.py` | 0, eight PMIC and IO-expander scenarios |
| 17 | 2026-12-10 16:12 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_pro.py` | 0, Pro/Classic plus Sticky, Metalio and OnePage in dual and single mode, and three detected controller identities |
| 18 | 2026-12-10 16:12 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/sdk/libs/display/FreeInkDisplay/test/host/run_picco.py` | 0, Picco probes, gray and AA, Sticky SSD1677/SSD2677 and prior-plane allocation failure |

## 4. Checks

Hygiene: Pro, Picco and supporting SDK host harnesses passed against modeled peripherals. The new text-AA assertion failed on the unguarded replay. The Picco YRD assertion failed before the X4 Pro board condition and passed on the RC base.

Functional run: NONE

| Case | Status | Observation |
|---|---|---|
| KCCP image, inversion, shade and cleanup | pass | Direct image and subsequent DU and GC passes observed on the recording bus. Single-buffer preserves gray outside the rectangle until Half refresh, and dual-buffer uses its normal whole-frame fallback. |
| RC text AA and window eligibility | pass | Pro harness retains AA while updating only the requested text pixels and refuses a KCCP image rectangle during text AA. |
| SSD1677 power-up split | pass | X4 Pro uses an extra pre-paint power-on when cold. Picco retains its RC YRD activation count. |
| SD diagnostics and interruption | pass | Unmounted type 0 and mounted FAT32 asserted. Checked zero and scan error differ. Interrupted save, raw access and retry suites passed. |
| USB transfer ownership | pass | Checked write, suspend, in-flight drain and capacity retry passed. |
| Light | pass | Picco startup, wake, warmth and smooth ramp passed. HAL used the new SDK and passed the X4 Pro 9%/10% boundary and no-dither control. |
| Sanitizer instrumentation | blocked | Native UCRT64 could not link `-lubsan` in the vendor runners. Runs 15 and 16 use their exact fixture sources and scenarios with the sanitizer compiler option removed in scratch copies. |
| Consumer firmware and physical behavior | skipped | The remaining firmware replay and its test phase own consumer images, simulator scenarios and physical observations. |

## 5. Found

- [Bug 21](../../bugs/21_picco_extra_gray_activation_after_rebase.md) — Picco retained-image path inherited an extra power-on activation.
- The [phase plan](../../plans/24_epic22_p2_freeink_sdk.md#replay-decisions) records the display API interoperation defect and pre-existing missing GPIO declaration in the Picco frontlight harness.

## 6. Traces

- `.tmp/cp210-rebase/{pro_red,pro_final,run_picco,rc-picco,picco_final}.log`
- `.tmp/cp210-rebase/{SDCardManager-native,UsbMassStorage-native,FrontlightManager-native,FrontlightManager-rc-baseline,hal-light}.log`
- `.tmp/cp210-rebase/{BoardSerial,BoardPapermono,papermono-native,run_text_aa,text-aa-native}.log`

## 7. Verdict

partial — the host behavior and history checks pass. The independent review confirmed the conditional display paths and maintained test assertions. Integrated simulator, device, and sanitizer observations remain outside this run.
