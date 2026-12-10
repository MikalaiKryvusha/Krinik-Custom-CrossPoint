# Bug 24 — “Check for updates” shows the CrossPoint warning on the KCCP channel

**Status:** ✅ fixed and verified on the simulator · **Severity:** S2 · **Version/build:** owner reproduced on `1.1.4-debug4`; fix in diagnostic `debug8`
**When/context:** `[OWNER]` 2026-12-10 19:25 +03:00 · chat: «я же говорил, что пр канале KCCPдругое писать нужно в диалоге».
**Fixing:** this session.

## Goal and acceptance

- With the KCCP channel selected, the first confirmation states that the reader checks for a KCCP update.
- With the CrossPoint channel selected, the confirmation explains that installing replaces KCCP with official CrossPoint.
- Cancel remains the default. Dismissing the dialog must leave the updater unopened. The existing channel-specific release lookup remains in force.
- `[OWNER]` 2026-12-10 19:30 +03:00 · chat: «и прогрес не в байтах нужно писать, а в мегабайтах, с двумя знаками после точки, и писать единицу измерения через пробел». The download line uses decimal megabytes, a decimal point and two digits, plus a space before each localized unit. Example: `1.23 МБ / 5.65 МБ`.

## Symptom and root cause

In Settings → System, choose KCCP and select Check for updates. The generic confirmation says the official CrossPoint firmware will be installed. `SettingsActivity` hardcodes the legacy Russian sentence before opening `OtaUpdateActivity`. `OtaUpdater` reads the selected channel separately, so the warning does not identify the selected download source.

INTENT: the first confirmation hardcodes the CrossPoint warning for both channels; the owner expects different wording when KCCP is selected; idea 12 assigns a different update source to each channel.

## Verification

The first simulator run selected the correct localized message for each channel, but the popup's three-line limit cut the long draft before its final words. Shorten both messages and require the complete sentence in the simulator, with Cancel still selected.

## ✅ STATUS: DONE (2026-12-10 19:43 +03:00)

Hygiene: independent source review, 46 version/parser/translation and progress checks. Functional run: both saved channels opened the complete confirmation on the simulator and default Cancel returned to System without entering OTA. The OTA progress formatter gives the requested decimal MB display. [Run report](../testcases/reports/2026-12-10_ota_debug4_redirect_diagnostic.md)
