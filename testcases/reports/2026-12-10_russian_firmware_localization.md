# Test run report — Russian firmware localization

**Created:** 2026-12-10 · **Affected build:** KCCP 1.1.4-debug9 · **Fixed firmware:** `c48027b5`

## 1. Work

Remove English language fallbacks from the Russian firmware UI and localize the English strings found in the About screen and font browser. Preserve network and font install behavior.

## 2. Contour

Native Windows X4 Pro simulator with `language: RU` in saved settings, the generated firmware catalogs, and the X4 Pro PlatformIO build. Font cases run through the simulated Wi-Fi selector and the HTTP mock with unmatched requests refused.

## 3. Runs

- 2026-12-10 21:56 +03:00. Ran the production catalog loader on both the original and updated inputs. The old Russian catalog inherited 42 entries from English. The corrected catalog inherited zero. Ran the existing `confirmation_translations` CTest successfully.
- 2026-12-10 21:59–22:01 +03:00. Native X4 Pro simulator and device environment built. The Russian simulator reached System, Display, Controls and About through Settings. The on-screen log and saved WebP frames showed «Показывать расширения файлов», «Шрифт интерфейса», «Кнопка питания», «Боковые кнопки» and «Встроенная флеш-память». The extensions label fits as two rendered lines.
- 2026-12-10 22:02–22:03 +03:00. Opened «Управление шрифтами» through Reading settings. The local manifest had `latin`, `cyrillic` and an unknown test tag. The list displayed «Латиница» and «Кириллица», and the selected list used «Кириллица» in its heading. With a local 503 response the UI displayed «Не удалось получить список шрифтов».

## 4. Checks

Functional run: walked the Russian firmware menus in the simulator, read the rendered labels and opened the font catalog success and error paths with local responses. Verified the former English Settings strings were absent from the replayed screens. Verified the formatter placeholders, all 22 known font group tags and byte accounting for the localized manifest labels. Two independent review rounds completed.

## 5. Found

- The generator fell back to English for 42 Russian keys. Several font-browser errors bypassed the catalogs, and the About screen mixed Russian labels with English notation.
- The first font replay rendered the expected text and its automation timed out because the Windows process environment changed Cyrillic in the scripted WAIT pattern. The second run matched the ASCII activity log and checked the rendered Russian text separately.

## 6. Traces

`.tmp/cp210-rebase/` contains the `localized-ru-*` simulator runs, including `localized-ru-fonts-groups-final-*` and `localized-ru-fonts-error-final-*`, the offline font fixtures, and `debug9-russian-{device,simulator}-build.log`.

## 7. Verdict

**Pass for the built-in Russian interface.** The two previously observed fallbacks are localized, the loader reports zero Russian English fallbacks, and both font browser paths render the expected Russian labels. The verified firmware change is local and is ready to be included in the next image.
