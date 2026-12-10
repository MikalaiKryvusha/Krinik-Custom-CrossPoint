# Bug 25 — English labels on Russian firmware screens

**Status:** fixed and verified 2026-12-10 · **Severity:** S2 · **Affected build:** KCCP 1.1.4-debug9 · **Fix:** `c48027b5`

`[OWNER]` 2026-12-10 21:46 +03:00 · chat: «появились строки на англ языке в прошивке привыбранном русском в системе. найти и локализовать».

## Goal and acceptance

**Achieve.** The firmware's Russian settings and other on-device screens resolve their interface text in Russian. The Russian catalog contains every English catalog key. When Russian is selected, opening System and Display in the simulator shows the localized file-extension and UI-font rows. Font browser errors use translated strings, including the file name where the original error included it.

## Symptom and cause

The debug9 simulator showed `Show File Extensions` under «Система» while the other rows were in Russian. The equivalent Display run exposed `UI Font`. The catalog generator fell back to English for 42 missing keys, including settings, library and dictionary entries. The font browser also assigned English errors directly to the string it renders. The About screen displayed several English labels or units inside its Russian information list.

## Fix

Fill the missing Russian entries and route the font browser's direct messages through the catalogs. Use Russian wording and units on the existing Russian About screen. Check the catalog inventory, formatting placeholders and rendered Settings routes.

## Verification

The production generator counted 42 inherited English values on the original catalogs and zero after the fix. Both the native simulator and X4 Pro firmware built. The RU simulator showed Russian labels in System, Display and Controls and a Russian About flash size. An offline HTTP fixture produced Russian group names and reused the translation in the group header. A 503 fixture displayed «Не удалось получить список шрифтов». [Run report](../testcases/reports/2026-12-10_russian_firmware_localization.md)

## Decisions made without the owner

- Resolved the built-in font groups by manifest tag and kept the supplied label for a tag without a matching Russian translation. The catalog supplies font-family descriptions independently of the firmware UI language.
- Shortened the Russian checksum-read error after reviewing its width with a filename on the 480-pixel display.
