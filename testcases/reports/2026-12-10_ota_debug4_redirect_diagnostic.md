# Test run report — debug4 OTA redirect and diagnostic build

**Created:** 2026-12-10 · **Version/build:** debug4 `9cbf7708`, debug7 `59db5979`, debug8 `2e399b38`

## 1. Work

Reproduce the failed upgrade offer from debug4, correct the confirmation and progress display, and add OTA diagnostics. Basis: [OTA failure](../../bugs/23_kccp_ota_install_fails_from_debug4.md) and [channel warning](../../bugs/24_DONE_ota_confirmation_channel_text.md).

## 2. Contour

The public KCCP release asset and its real GitHub HTTP/1.1 redirect, replayed against the two pinned FreeInk HTTP parsers with a scripted transport. OTA UI checks use the Windows X4 Pro simulator and existing separate cards for the KCCP and CrossPoint channels. Hardware traces are exercised only after installation on a reader.

## 3. Runs

- 2026-12-10 19:33–19:36 +03:00, `curl.exe --http1.1` with the exact debug4 User-Agent, then `.tmp/cp210-rebase/replay-ota-debug4.exe` and `.tmp/cp210-rebase/replay-ota-debug7.exe` with the captured redirect: SDK `548b401` returned `GET=-1`. SDK `e0447a9e` returned `GET=302` and retained the entire 947-byte URL. The actual CSP header had 4,203 bytes.
- 2026-12-10 19:35–19:36 +03:00, `ctest --test-dir .tmp/cp210-rebase/firmware/build/test -j 1 -R '^(OtaProgressTest\.|KccpVersionTest\.|ReleaseJsonParser\.|confirmation_translations$)' --output-on-failure`: 46 checks passed, including two-decimal formatting in English and Russian.
- 2026-12-10 19:43 +03:00, `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py ota-final-confirm-<channel> simulator_x4_pro_win <card> .tmp/cp210-rebase/ota-warning-smoke.txt`: opened Check for Updates from the System screen with two saved channel values. Both messages fit without truncation. Confirm on the initially selected Cancel returned to System without entering `OtaUpdate`. The output is recorded in `ota-final-confirm-kccp-81_1f6m1` and `ota-final-confirm-crosspoint-tlmn2zld`.
- 2026-12-10 19:44–19:47 +03:00, `pio run -d .tmp/cp210-rebase/firmware -e x4pro-krinik-debug -j 10`: built the final 5,654,912-byte `cp-2.0.0-kccp-1.1.4-debug8.bin`. Read the image magic, embedded version, x4pro board tag and `/.crosspoint/ota_trace.txt` marker from the binary. SHA-256 `9d5b302e41006cdf38caf4279c6d1c196e34b03304d275adf56e7899e80a9f4c`.
- 2026-12-10 19:45–19:47 +03:00, `gh release edit kccp-1.1.4-debug7 --notes-file .tmp/cp210-rebase/ota-debug7-notes.md` followed by `gh release view kccp-1.1.4-debug7 --json body,tagName,isDraft,assets`: the release notes now explain the redirect replay and SD fallback. The four published debug7 assets are unchanged.

## 4. Checks

Hygiene: independent source review and judge, 46 selected checks and 1,291 of 1,295 full host checks with the four known Windows exclusions. The final diagnostic build and binary identity checks passed.

Functional run: the real HTTP redirect was read and replayed over both production header parsers. The payload's app checksum and embedded SHA-256 were recomputed and passed. Both simulator popups display their complete channel-specific messages and Cancel returns to System.

## 5. Found

- Debug4's 4,096-byte per-line cap rejects a live GitHub download redirect. The parser port already present in debug7 drains the oversized CSP header.
- The first OTA confirmation had an unconditional CrossPoint warning. After routing the warning by channel, its first long draft revealed the popup's three-line limit.
- The ongoing transfer previously showed raw bytes without a unit. The display now uses two decimal digits and a space before both units. Transfer and diagnostic counters remain in bytes.

## 6. Traces

Production build logs and simulator captures are under `.tmp/cp210-rebase/`. The private raw response with an expiring Location URL lives there as `debug7-redirect-private.headers`. The release asset is on [GitHub](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.4-debug7). The debug8 trace path is `/.crosspoint/ota_trace.txt`.

## 7. Verdict

**Partial.** The header incompatibility is reproduced, and debug7's parser accepts the same redirect. The channel confirmation is verified in the simulator, decimal MB formatting is verified on the host, and the diagnostic debug8 image is available locally. Real OTA installation from a newer running client and the trace on a physical SD card remain unobserved.
