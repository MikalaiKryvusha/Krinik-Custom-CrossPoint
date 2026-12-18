# Bug 27 — X4 Pro frontlight goes out on Back from No updates

**Released in:** [KCCP 1.1.4](../docs/releases/kccp-1.1.4.md)
**Status:** released, simulator verified, hardware unverified · **Severity:** S2
**Build:** ordinary KCCP 1.1.4 RC1 · **Environment:** owner's X4 Pro with frontlight on, and ordinary RC1 Windows simulator
**Evidence:** `[OWNER]` 2026-12-10 23:54 +03:00 · «когда из Обновлений нет перехожу назад - гаснет подсветка и обратно плавно загорается».

## Description

The physical frontlight goes dark and fades back in when dismissing «Обновлений нет». The owner separately reported PASS for installation from debug9, the running RC1 identity and suppression of the repeat offer.

## Steps to reproduce

1. With the light on, open Settings → System on RC1, select the KCCP channel and check for updates while RC1 is Latest.
2. Confirm and wait for «Обновлений нет».
3. Press Back and observe the frontlight.

## Expected result

Leaving the result screen preserves the brightness and warmth visible before pressing Back.

## Actual result and cause

The physical reader goes dark and fades up. In the RC1 simulator the same navigation through System, confirmation and Wi-Fi selection displayed «Обновлений нет». Pressing Back logged `Exiting activity: OtaUpdate` followed by `Silent restart (target=home)`. The OTA and ESP restart are stubs in the simulator, so this run observes the restart request. The light transition itself was observed on the reader.

In the released sources, `OtaUpdateActivity::onExit()` disconnects Wi-Fi and calls `silentRestart()` whenever the radio is active. The device implementation in `src/main.cpp` calls `ESP.restart()` to reclaim fragmented network heap. Startup restores the light through `HalFrontlight::begin()`, which starts the enabled ramp from zero. The successful update's separate reboot belongs to the install path.

## Fix acceptance

Exercise repeated no-update checks and Back on X4 Pro. Verify the return to System with continuous illumination, the Wi-Fi teardown and the available contiguous heap over repeated visits. Include a light-off control and the successful-install reboot. Local reproduction log: `.tmp/cp210-rebase/rc1-observed-ota-mw73tmu8/simulator.log`.
