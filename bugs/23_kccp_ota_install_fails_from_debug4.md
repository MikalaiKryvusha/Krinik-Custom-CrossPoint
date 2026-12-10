# Bug 23 — KCCP OTA detects debug7, then fails to install it from debug4

**Status:** 🔴 OPEN · **Severity:** S2 · **Version/build:** running `1.1.4-debug4`, offered `1.1.4-debug7`
**When/context:** `[OWNER]` 2026-12-10 19:26 +03:00 · chat: «ошибка обновления на твою `cp-2.0.0-kccp-1.1.4-debug7`».
**Fixing:** investigate the device failure path this session.

## Goal and acceptance

An Xteink X4 Pro running KCCP with its KCCP channel selected installs the advertised X4 Pro image over Wi-Fi and reboots into the advertised version. Verify the running version after reboot and the next update check against the same tag. Keep the existing app selected if installation fails.

## Symptom and reproduction

The owner's debug4 showed `kccp-1.1.4-debug7` as the new version and reported an update error after the installation attempt. The amount downloaded, device failure phase, and device log are unobserved. The legacy incorrect text before the check is tracked in [bug 24](24_DONE_ota_confirmation_channel_text.md).

## Forensics

- `OtaUpdater::checkForUpdate()` gets the release tag from `ReleaseJsonParser`, then matches the KCCP asset suffix. The confirmation screen renders the tag in “New Version”. About gets `CROSSPOINT_VERSION` from the running image.
- The public `releases/latest` response has tag `kccp-1.1.4-debug7` and asset `cp-2.0.0-kccp-1.1.4-debug7.bin`, 5,653,504 bytes. The downloaded file matches SHA-256 `5ff4db5691c2ca0837150cb9bed9168d766af31385b4f126f909dda503992847`. Both checked sources describe the same 0x640000 OTA slot size. Actual reader partition layout remains unobserved.
- The installed update client remains debug4 until reboot. Its UI groups HTTP, flash writes and OTA verification into the same visible error except a wrong-device hint. The newer target firmware cannot change the running updater before installation.

## Investigation

Identify whether the error is in the HTTPS transfer, OTA flash write, image validation or boot-slot selection. Compare the IDF Wi-Fi path with the existing SD install path and the factory layout on the affected device. Avoid replacing a released asset under the same tag while diagnosing the failure.

`[OWNER]` 2026-12-10 19:29 +03:00 · chat: «может ты логер включишь в дебаг 7, чтобы понять это?» Build a new diagnostic image from the debug7 source so the already published artifact has a single identity. Record the update channel, expected and written bytes, slot capacity, HTTP result and ESP errors at stage boundaries in `/.crosspoint/ota_trace.txt`. The trace must survive restart and must omit URLs, credentials and Wi-Fi network names. Device-side evidence for the debug4 attempt is still unavailable.

The upstream [ESP-IDF OTA API](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html) distinguishes failures at `esp_ota_begin`, `esp_ota_write`, `esp_ota_end` and `esp_ota_set_boot_partition`. The existing SD installer uses its own validated image path. The route difference alone does not establish where this Wi-Fi attempt failed. [CrossPoint issue #3767](https://github.com/crosspoint-reader/crosspoint-reader/issues/3767) concerned a missing asset for an older client. In this incident the KCCP tag was shown and the matching asset was independently downloaded, so this is not yet a match for that issue.

## Repro candidate: GitHub's download redirect

At 19:33 +03:00 a real HTTP/1.1 firmware request using debug4's User-Agent returned HTTP 302. The `Location` line was 957 bytes and `Content-Security-Policy` was 4,203 bytes. Debug4 pins SDK `548b401`, whose generic header line cap is 4,096 bytes and whose parser aborts before following the redirect if a header line is too long. SDK `e0447a9e` in debug7 contains the upstream fix `6a208c0c` that drains an oversized GitHub CSP header. Replaying a captured response on both implementations can reproduce this incompatibility independently from the owner's specific unlogged attempt. The app header, ESP32-S3 chip identifier, secure version 0, image XOR and embedded SHA-256 all match their expected checks for the downloaded debug7 binary.

**Reproduced:** `.tmp/cp210-rebase/replay-ota-redirect.cpp` ran the SDK's actual `SecureHttpClient` against that same captured response using its scripted transport. Both parsers retained the 947-byte `Location` URL. The debug4 SDK returned `GET=-1` when it reached the oversized header, so its client never follows the redirect. The debug7 SDK returned `GET=302`. This proves an HTTPS response-parser incompatibility on the debug4-to-debug7 route. The capture contains a temporary signed redirect and stays local. Installing debug7 or debug8 via Firmware from SD Card supplies the corrected parser for later Wi-Fi updates.

## Physical follow-up — debug8 to debug9

`[OWNER]` 2026-12-10 21:16 +03:00 · chat: «обновил по воздуху». Read back the debug8 journal from the card. Both requests returned HTTP 200. The updater wrote and validated all 5,654,912 bytes, then selected the target boot slot. The physical slot reported 8,257,536 bytes. The source-version journal persists after the attempt and was hash-checked through USB. Direct readback of debug9 in About and a repeat check on the reader are still open under the acceptance above. [Run report](../testcases/reports/2026-12-10_ota_debug9.md)
