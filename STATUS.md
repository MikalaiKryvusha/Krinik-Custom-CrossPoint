# STATUS — Krinik Custom CrossPoint (KCCP)

Updated 2026-12-10 (KAIF 2.11 migration and CrossPoint 2.1.0rc handover). Licence: MIT (owner, 2026-11-08: «как у оригинального CP, или MIT»); fonts OFL, firmware images GPLv3.
 Moved off the owner's laptop, where it lived as a loose folder (`~/Xteink`) beside an unrelated
work project. From now on it is a standalone project.

## Where to continue

- **KCCP 1.1.4 RC1 published, 2026-12-10 23:47 +03:00.** `[OWNER]` 23:27 · «оформляй и выпускай RC1» and «релиз ноутсы пишем и оформляем, актуализируем ридми гитхаба». [GitHub release](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.4-rc1) and the bilingual GitHub README are live at `8da7c76`. Both release images, the firmware/SDK sources and SHA-256 manifest were downloaded anonymously and matched. The actual Latest feed offered the 5,657,888-byte ordinary image or 5,661,536-byte Mama image for debug9. Both HTTP redirects passed the production parser. The local negative matrix suppressed an offer when its edition was missing. A physical RC1 boot remains unobserved. [Run report](testcases/reports/2026-12-10_114_rc1.md) · [Release notes](docs/releases/kccp-1.1.4-rc1.md). Battery display formats remain in the plan.

- **1.1.4 prepared locally, 2026-12-10 23:03 +03:00.** Both release images, firmware and SDK sources, and SHA-256 checksums are in [the local package](.tmp/cp210-rebase/release-1.1.4/). Firmware HEAD is still `c48027b5`, SDK `e0447a9e`. The [two-file patch](qa_runs/kccp-1.1.4-local-release/firmware-release.patch) restores the Mama frontlight and updates the source README. It reproduces the packaged firmware tree `f490f9ba`. Russian Display, About, Mama Home, reader routes and local OTA asset selection passed. [Release-pair run](testcases/reports/2026-12-10_114_local_release_pair.md) · [draft notes](docs/releases/kccp-1.1.4.md). The package is local and awaits a publication decision. The owner estimates a full `/resume` entry at about 98,000 tokens.
- **Subagent limit for KCCP.** `[OWNER]` 2026-12-10 22:14 +03:00 · chat: «запускать можно ТОЛЬКО ОДНОГО СУБАГЕНТА» · «Поменяй настройки, чтобы это была high Astra 6.2». Use one concurrent subagent with `gpt-6.2-astra` at `high`. See [HOUSE_RULES П9](HOUSE_RULES.md#п9-один-субагент-с-gpt-62-astra-high) and `.codex/config.toml`.
- **Handover 2026-12-10, end of chat.** Start with `git -C .tmp/cp210-rebase/firmware rev-parse --short HEAD` (`c48027b5`) and `git -C .tmp/cp210-rebase/firmware submodule status` (SDK `e0447a9e`). The public `debug9` bundle was built from `97e0919c`. The later localization commit is preserved in the local trial checkout and as a patch under `.tmp/cp210-rebase/localization-handover/`. Resume the approved 1.1.4 release preparation from there. The battery indicator request is in the backlog, with no version assigned. Keep the 1.1.4 panel and codec checks in the owner's simulator scope; use the two run reports before deciding which verification remains. Completed deliveries and obsolete debug checkpoints moved to [the chronicle](PROJECT_HISTORY.md#2026-12-10--debug9-session-handover).
- **KNOWLEDGE:** the running OTA client produced the persistent device trace; the native codec probe and simulator viewer resolve different levels of the PNGdec report; the translation generator exposes Russian fallback counts. The observations are in the three run reports below and the native codec build recipe is in [EXPERIENCE](EXPERIENCE.md).
- **Verification ledger and worktree notes.** The test hook still lists native simulator and direct host invocations that it could not associate with source edits. The checked controller, codec, OTA and localization runs have separate reports. The legacy scratch entries and pre-existing uncommitted KAIF-hook, backlog and review-record edits remain in their worktrees. Reconcile those against their original reports before publishing them.
- **Russian firmware localization fixed.** `[OWNER]` 2026-12-10 21:46 +03:00 · chat: «появились строки на англ языке в прошивке привыбранном русском в системе. найти и локализовать». Firmware `c48027b5` fills all 42 missing Russian entries, translates known font browser groups and errors, and corrects About labels. The catalog generator recorded zero English fallbacks in Russian. The simulator passed System, Display, Controls, About and two offline font catalog routes. The X4 Pro build passed. The changes are available for the next image. [Bug 25](bugs/25_DONE_russian_ui_english_fallback.md) · [Run report](testcases/reports/2026-12-10_russian_firmware_localization.md)
- **Battery indicator plan written.** `[OWNER]` 2026-12-10 22:58–22:59 +03:00 asked whether the gauge supplies voltage to the processor. X4 Pro reads voltage and charge percentage from the CW2017 over I²C. A device log contains 4,163 mV and 94% in the same sample. Local docs commit `85dc2db` records the implementation and simulator checks for all three requested formats. Release version remains open. [Idea and plan](ideas/16_battery_indicator_format.md) · [Reader sample](qa_runs/battery_log-2026-11-13-final.csv#L2) · [CW2017 specification](https://www.cellwise-semi.com/Public/assests/menu/20260416/69e07c54c971c.pdf)
- **1.1.4 simulator checks complete.** `[OWNER]` 2026-12-10 21:33 +03:00 · chat: «все это тестируй на симуляторе». UC8179 and UC8279 passed the grayscale contrast and calibration, shade return and sleep/wake scenarios. All 18 cold openings and two warm JPEG reopens passed at 2,048×1,536. The first draw took 40–54 ms for JPEG, 30–39 ms for PNG and 72–85 ms for BMP on Windows. Raw PNGdec reproduced the 74 differences. The viewer caches and frames matched in both simulator profiles. [Run report](testcases/reports/2026-12-10_debug9_controller_simulator.md)
- **Debug9 OTA published and exercised on the reader.** [GitHub Latest](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.4-debug9) serves `cp-2.0.0-kccp-1.1.4-debug9.bin` from firmware `97e0919c` and SDK `e0447a9e` with both source archives and checksums. Verified the public feed, live redirect and binary SHA-256 `a0ee7f74…`. `[OWNER]` 2026-12-10 21:16 +03:00 · chat: «обновил по воздуху». The SD trace from debug8 records `downloaded`, `validated` and `boot_selected` for all 5,654,912 bytes. The physical OTA slot reported 8,257,536 bytes. The trace was copied and hash-checked over USB. About and the next check on the reader remain unobserved. [Run report](testcases/reports/2026-12-10_ota_debug9.md)
- **KAIF context hook defect fixed locally.** `[OWNER]` 2026-12-10 20:02 +03:00 · chat: «меняй хук, заводи баг в КАИФ - приказ пользователя важнее любых хуков». A fresh direct owner order now continues its turn when only the local measured-window guard would deny it. Stop consumes the grant and restores the pending handover. Blank and synthetic prompts and actual compaction do not grant continuation. The event replay failed on the old code and passed at 87% and 92% after the fix. Reported upstream as [KAIF #234](https://github.com/MikalaiKryvusha/KAIF/issues/234). [Local ticket](bugs/KAIF/02_codex_owner_order_denied_after_context_threshold.md)
- **Prior handover debt.** The KAIF test hook has unresolved ledger entries for native simulator and scratch commands it did not recognize. Physical display checks remain open. The handover deferred its full README refresh and push.
- **Device OTA failure from debug4.** `[OWNER]` 2026-12-10 19:26 +03:00 · chat: «ошибка обновления на твою `cp-2.0.0-kccp-1.1.4-debug7`». Replayed the live GitHub redirect on both production HTTP parsers. Debug4 rejected its 4,203-byte header and debug7 accepted the redirect. Installing debug7 or debug8 via SD supplies the corrected parser. The later debug8 trace records successful OTA delivery to the boot slot. [Failure evidence](bugs/23_kccp_ota_install_fails_from_debug4.md) · [channel warning](bugs/24_DONE_ota_confirmation_channel_text.md)
- **Active 1.1.4 autonomous run.** `[OWNER]` 2026-12-10 18:27 +03:00 · chat: «делаем 1.1.4» · «работай автономно. буду нужен - зови голосом. Вопросы - в интерактивном контуре.» Queue mode for the approved 1.1.4 scope. The shared viewer selector and release-line PC regression are checked. The remaining items are live OTA and the hardware cases. Call for a needed physical action under [HOUSE_RULES П7](HOUSE_RULES.md#п7-зови-николая-голосом-когда-нужна-его-помощь), and use the review contour for owner decisions.
- **Next chat.** `[OWNER]` 2026-12-10 17:40 +03:00 · chat: «закрывай, в новом чате продолжим». Run `resume`, then confirm the firmware and SDK checkpoints listed below. Run `Get-Volume` to see which reader is connected and identify its controller before any device test. Follow [CP210-09](testcases/TC_crosspoint210rc_rebase.md) for contrast, calibration, shade over gray and sleep/wake. Keep the 1.1.4 debug-image gate in [HOUSE_RULES П5](HOUSE_RULES.md#п5-имена-образов-и-состав-релиза) in force.
- **Verified worktrees.** `git -C .tmp/cp210-rebase/firmware rev-parse --short HEAD` → `59db5979`, `git -C .tmp/cp210-rebase/firmware submodule status` → `e0447a9e`. The tested RC baseline was `d37868bb`. Local device images are under `.tmp/cp210-rebase/firmware/.pio/build/`. Their embedded base version remains `2.0.0` from the official RC configuration. Original `firmware/` is still at `9cbf7708` with its ten pending files preserved in `f3de415d`.
- **KNOWLEDGE:** paired Pro/Picco driver probes catch changes leaking across boards ([EXP-0048](EXPERIENCE.md)). Legacy progress and the CSS/section cache rebuild recipes are in the [firmware report](testcases/reports/2026-12-10_crosspoint_210rc_firmware.md). The stop hook groups historical scratch paths and has no native simulator mapping. The simulator replay is recorded, and hardware panel and OTA checks await a reader.
- **CrossPoint 2.1.0rc SDK replay.** Trial branch `trial/kccp-sdk-cp210rc` is at `e0447a9e` with `de19f154` as its RC ancestor. Pro/Picco display, SD/USB and both frontlight harnesses pass. The [host report](testcases/reports/2026-12-10_crosspoint_210rc_sdk.md) records the board-specific power-up correction and native sanitizer limitation.
- **Firmware replay and local gates complete.** Trial `trial/kccp-114-cp210rc` at `d37868bb` descends from `d2270389`, includes the ten pending files and pins SDK `e0447a9e`. Both firmware builds and both simulator profiles pass. [Verification report](testcases/reports/2026-12-10_crosspoint_210rc_firmware.md) covers cache migration, Home/OPDS, N and EPUB image taps. `[OWNER]` 2026-12-10 16:28 +03:00 · [interview 008 Q1](interviews/interview_008_shade_orientation_preview.md): «B) Показывать поворот от текущей страницы, как в CrossPoint». Verified in all 16 host states and the landscape simulator run. Remaining gate is physical UC8179/UC8279 behavior. No removable reader volume was present.

- **New reader, pictures calibration fixed.** Local bug 20 (`bugs/20_DONE_pictures_calibration_first_open_hang.md`): debug6 supplies the actual B/W image for the detected UC8179. `[OWNER]` 2026-12-10 15:13 +03:00 · chat: «заработало. … продолжаем делать 1.1.4». The rebase carries the controller-specific fix. The debug6 checks remain in the local bug and calibration notes.
- **Bug 20 fix on the affected SD.** `[OWNER]` 2026-12-10 14:51–14:52 +03:00 · chat: «фикси» · «нужна прошивка, которая и этот контроллер тоже поддерживает» · «и работает с пониманием того, на каком контроллере она работает». KCCP 1.1.4-debug6 (`27013c7d…`) copied to `/.firmware/`, SHA-256 matched, card ejected. The same image selects the base at runtime using the detected controller. Both simulator profiles passed. Physical contrast remains pending. Local evidence is in `testcases/reports/2026-12-10_bug20_calibration.md`.

- **1.1.4 viewer selector.** The trial firmware selects streamed N for aligned labels and sparse outlines in enlarged JPEG, PNG and BMP. Both simulator profiles passed all 26 openings, including the two engineering sheets chosen in [homework 10](homeworks/10_DONE_sparse_diagram_upscale.md), the ordinary hatched drawing, the dot pattern, and the original formula. Seven reader, Home, shade and cache scenarios also passed. Physical decoder memory and timings are pending. [Run report](testcases/reports/2026-12-10_kccp114_viewer_selector.md)
- **Bug 18 and BMP checkpoints.** The bound GEB EPUB is in `.tmp/kel_out3/`, with original and repaired simulator cards in `.tmp/b18_geb_orig` and `.tmp/b18_geb_kel`. [Replay](testcases/reports/2026-12-06_bug18_replay.md) · [JPEG detector](testcases/reports/2026-12-06_bug18_filter.md) · [BMP](testcases/reports/2026-12-06_bmp_viewer.md). The EPUB and progress were copied beside the original in the reader delivery above.
- **Open decoder issue.** [Bug 19](bugs/19_pngdec_portable_gray_divergence.md) reproduces a portable PNGdec difference on equivalent compressed streams. Verify on the physical reader before deciding a library fix.
- **KNOWLEDGE (2026-12-09):** deleting old images from the card's `/.firmware/` is refused by the auto-mode classifier → [HOUSE_RULES §2](HOUSE_RULES.md#2-стенды-окружения-и-устройства), row «Сборка под читалку».
- **KNOWLEDGE (2026-12-06):** headless SDL software capture is equivalent for the tested PNG → [HOUSE_RULES](HOUSE_RULES.md#2-стенды-окружения-и-устройства). Fresh CMake discovery isolates stale BMP tests → [EXPERIENCE](EXPERIENCE.md). Exact streaming N and decoder boundaries → [research](researches/2026-12-06_idea14_streaming_upscale.md).

- **Owner debug gate for 1.1.4.** `[OWNER]` 2026-12-06 00:53 +03:00 · chat: «мне дебаг есть смысл собирать, когда весь скоум версии будешь считать сделанным». The owner made specific exceptions for debug4 on 2026-12-09 and bug 20 debug5 on 2026-12-10. See [HOUSE_RULES П5](HOUSE_RULES.md#п5-имена-образов-и-состав-релиза).
- **New Year release goal.** `[OWNER]` 2026-12-06 00:08 +03:00 · chat: «скоро Новый год. Я очень хочу подарить маме читалку, поэтому нужно постараться скорее сделать стабильную прошивку со всеми хотелками николая на эту прошивку». The active release line is `wip/kccp-1.1.4`, starting with bug 18.
- **Autonomous 1.1.4 work.** `[OWNER]` 2026-12-06 00:35 +03:00 · chat: «работай автономно». Working pool in order:
  1. Bug 18 detector passed the two target and two control simulator cases. Both device environments built locally.
     The full Windows host run exposed stale BMP coverage. The bound EPUB and device check still await the card.
  2. Full-screen BMP [passed the simulator cases](testcases/reports/2026-12-06_bmp_viewer.md) on the isolated checkout. The
     fresh host suite ran 1016 cases with nine known Windows failures and no new failures. The seven source files were
     transferred byte for byte to `wip/kccp-1.1.4` before subsequent build and test annotations. The primary checkout
     passed 25 selected BMP, line-art and version cases.
  3. Update settings and local asset selection [passed on both X4 Pro profiles](testcases/reports/2026-12-06_kccp114_ota_settings.md).
     The [combined reader smoke](testcases/reports/2026-12-06_kccp114_reader_smoke.md) passed for both profiles, including the Mama caption carry.
     Physical OTA is separate.
  4. Idea 14's content-based N and large-source path: [epic 18](plans/18_EPIC_viewer_content_upscaling.md).
     Phase 1's row-fed prototype matched the current N in 111 cases with no missed horizontal rows or repeated vertical
     calculations. [Phase 2](plans/20_epic18_p2_content_signals.md) measures content cues. Production decoder integration follows.
  The direct card check waits for the reader. FB2 is assigned to 1.1.5.
  `[OWNER]` 2026-12-06 01:07 +03:00 · chat: «работай автономно до переполнения контекста». Use the current chat's measured
  limits and handover steps in [HOUSE_RULES П6](HOUSE_RULES.md#п6-пороги-контекстного-окна).
  `[OWNER]` 2026-12-06 01:10 +03:00 · chat: «не забудь в конце работы мягко закрыть чат». Close softly at the work or
  measured context boundary.
- **KAIF 2.11 stable (v2.11).** `[OWNER]` 2026-12-10 17:53 +03:00 · chat: «обнови KAIF до 2.11 релиз». The shared autonomous loop follows KCCP's pre-build review, agent-run testing and named staging rules. The deployment fill now points to [HOUSE_RULES П2](HOUSE_RULES.md#п2-тестирует-агент-а-не-николай). Codex discovers both new skills and reports all 18 KCCP project hook registrations trusted on the lowercase drive path. On the uppercase drive path it reports 18 untrusted. The context thresholds remain in [HOUSE_RULES П6](HOUSE_RULES.md#п6-пороги-контекстного-окна). See the [field report](reports/KAIF_UPDATES/KCCP_KAIF_2.11_UPDATE_REPORT.md).
- **The repo's GitHub issues #1–#4 (filed 2026-11-11, never tracked in `bugs/` or here)** — checked against the code
  2026-11-20 15:39 +03:00 on the owner's question «из этого мы всё починили?»: #1 (Library duplicates / stale book cache after
  USB Drive) not fixed — `UsbDriveActivity::onExit` marks nothing, the EPUB cache is keyed by path only; #2 (`text-align:
  inherit` → left) not fixed — `CssParser::interpretAlignment` falls to `Left`; #3 (`text-indent: 0` ignored) partly — 1.1.4
  bug 15 keeps the indent off headings, body paragraphs with `text-indent: 0` still get it; #4 (SVG cover small) not fixed —
  the «never enlarge» clamp at `ChapterHtmlSlimParser.cpp` ≈ 1893. Release: 1.1.5 — `[OWNER] 2026-11-20 16:11 +03:00 ·
  chat: «4 в 1.1.5»`.
- **Release-line checks.** The toolbar, shade, Home and update settings passed on both simulator profiles. The integrated caption carry was checked on the Mama profile. The reader OTA trace confirms that debug8 validated the debug9 payload and selected its boot partition. The two-panel and large-image checks in the owner's simulator scope passed. The Russian localization fix passed locally. Direct About and repeat OTA readback on the reader remain open in the OTA report.
- **Open owner decisions inherited from November.** Interview #007 contains RU/EN build preferences, fonts and feature retention. Idea 11 still has the Back behavior from Settings/Library/Transfer over a book, and idea 12 the warning before changing to official CrossPoint. See STATUS trim 9 in the [project history](PROJECT_HISTORY.md).

- **Firmware verification debt.** The 2026-11-18 08:44 chat's closing judge pass was deferred on `[OWNER] 2026-11-18 10:41 ·
  chat: «пока этот чат закрывать. Сразу после твоего суб-агента, без судейства»`. On 2026-12-06 the two November 18 run reports
  and linter commit `6343dcc` were located, and the original reports explicitly record their simulator scope. A full replay still needs the scratch fixtures. The November 20 debug3 closing judgement also remains in the archived handover.

- **Moved (STATUS trim 10):** the GEB proofreading record of 2026-11-18 (its book is bug 18's first step), the trim-8 pointer and the 2026-11-18 chat's KNOWLEDGE line → `PROJECT_HISTORY.md` → «STATUS trim 10».
- **Epic 16 «FB2 → EPUB converter» — KCCP 1.1.5** (`[OWNER]` 2026-12-06 00:15 +03:00 · chat: «fb2 переносим на 1.1.5»).
  The owner's word 2026-11-18 09:45 (`ideas/04`, verbatim): PC prototype first (a
  hybrid of the best open converters + Krinik EPUB Linter, custom error handling), tested on the simulator (09:46); the
  device only after the full extended simulator testing, positive and negative (09:46); then a seamless open on the reader
  (a converter screen with a progress bar and percent, the EPUB clone beside the FB2) and a «Настройки конвертора»
  section with few options. Research `researches/2026-11-18_fb2_to_epub3_converters.md`; meta-plan
  `plans/16_EPIC_fb2_converter.md`.
- **DEBT — the 1.1.3 release judge pass** (`/fable-judge` over the published `kccp-1.1.3` notes and the README 1.1.3
  rows: every claim against firmware `c1c38089` vs `198d385e`, the Known list, EN = RU) — skipped on the owner's word
  `[OWNER] 2026-11-17 22:00 · chat: «судью отзывай, нет на него времени» · «судейство - наш долг на потом»`; a refuted
  claim is corrected where it stands (the release body via `gh release edit`, the README). Also not done before the
  release: the full 1.1.3 regression pass on the simulator (features were run phase by phase) and the owner's
  proofreading of the README and the notes.

- **Bug 08** (the shade's night button leaves pictures under the sheet negative, `bugs/08_…`): upstream issue
  #4515 opened 2026-11-17 10:24 +03:00 — `[OWNER] 2026-11-17 10:21 «Пофиксить бы, в будущем. Пока как баг заведи и нам
  и в апстрим»` (`bugs/08_…`); watch for an upstream fix.
- **❓ homework 09** (`homeworks/09_guide_settings_proofread.md`): the page did not work for the owner (21:49 «Кратко
  блять и тезисно»); the four lines and three A/B questions went to him in chat 21:51 as theses — his answer awaited.
- **❓ awaiting the owner (one action):** wire the guard `tools/hooks/pretool-deny-server-timeout.mjs` (refuses
  `timeout … review.mjs` page launches — the contour server died that way twice, EXP-0013/0024) into
  `.claude/settings.json` → `hooks.PreToolUse`, matcher `Bash|PowerShell` (the exact block is in the script's header);
  the agent's hook writes are refused by the auto-mode classifier.
- **Older pending work.** Bug 01's upstream slot and proofreading, simulator bugs 05 and 06, the test-hook mapping for native tests and [on-device guide](plans/15_guide_settings_for_1_1_3.md). The earlier open list and review queue are in [the chronicle](PROJECT_HISTORY.md#2026-12-06--status-trim-for-the-114-viewer-handover).

## Language contract

- Documents the agent reads (this file, plans, researches, code comments, commit messages) — **English**.
- Every word to the owner — chat, questions, reports — **Russian**.
- Interviews for the owner and owner-facing documents — **Russian**.
- Files under `legacy/` and older `researches/`, `interviews/`, `qa_runs/` notes are Russian; they are an archive, translate only
  what an active task needs.

## Task 0 — moved

The «START HERE — Task 0» checklist moved verbatim to `PROJECT_HISTORY.md` → «STATUS trim 8»; its open boxes (the KEINKT
clone, the owner's decision on the laptop bulk, retiring `~/Xteink`) wait there.

## Next after Task 0 — rename the firmware krinik → KCCP

Owner, 2026-11-08: the custom firmware is renamed from **krinik** to **KCCP** (Krinik Custom CrossPoint). Docs of this repo
already say KCCP. In the firmware fork it is still krinik:
- [ ] version string `2.0.0-krinik…` → `…-kccp…` (the OTA check compares the CrossPoint part — keep it working), env names
  `x4pro-krinik*` / `simulator_x4_pro_mama`, on-device strings, the fork README, the Russian guide `РУКОВОДСТВО.epub`;
- [ ] next releases and tags as `kccp-<version>`; released `krinik-*` tags, branch names and image file names stay as history;
- [ ] build, host tests and simulator. The agent verifies the remaining device behavior when the card and logs are accessible.

## Carry-over backlog — moved

The 2026-11-08 laptop backlog moved verbatim to `PROJECT_HISTORY.md` → STATUS trim 7 (its device items shipped in 1.1.3).
Live from it: upstream PRs #4328 #4332 #4375 #4376 #4377 open (five per author, never closed to free a slot); 04
`pr/screen-clean-return` waits for a slot; 11–14 and two `lib/hal/` issue drafts wait for the owner's proofreading —
`qa_runs/prs-2026-11-06/queue.json`, `qa_runs/prs-2026-11-07-batch2/`.

## Code map — where the code lives

**Rule (owner, 2026-11-08):** the fork `MikalaiKryvusha/crosspoint-reader` exists only to send pull requests to upstream `develop` — keep it
clean. KCCP releases live in **this repo** (all of them: `kccp-1.1.2` and the historical `krinik-*` / `v2.0.0-krinik.1`).
- The 1.1.3 firmware source: `[OWNER] 2026-11-17 21:59 · chat: «у нас есть KCCP проект в гите»` (asked where to publish
  it) → the firmware and SDK source archives are attached to the `kccp-1.1.3` release of THIS repo; the fork untouched.
  `[OWNER] 2026-11-17 21:59 · chat: «форк оригинального кроспоинта нам ТОЛЬКО ДЛЯ ПОДГОТОВКИ АПСТРИМ ПР И ВСЁ»` → the
  decision below is taken: the KCCP firmware branches move into the KCCP project (how — a task for the next chat).
- [ ] Owner decision (Russian interview on the PC): where the KCCP firmware branches (`nikolai`, `release/*`, `wip/*`, `pr-assets`) live
  instead of the fork, then move them and leave the fork with `develop` and `pr/*` only.

The firmware code is not in this repo; it is in the owner's public forks.

| What | Repo · branch | HEAD |
|---|---|---|
| KCCP 1.1.4 (in work) = release 1.1.3 + bugs 14, 15 (`d727eeef`) + version 1.1.4-debug1 (`21671e33`, image 2026-11-18 09:44) + idea 11 (`b493939b`, `fb217e8d`) + П5 names / debug2 (`253d5712`) + idea 12 (`357f2101`) + the otatest env (`78d89fcd`) + the version order (`b2b92ef5`) + lists variant 2 and the night circle (`48d7d52c`) + bug 16 the status-bar gap (`7173e6bd`, default 12 `8a8b44bc`) + idea 14 the line-art filter and N (`5a9e1624`, `353cb8b5`, `f06f8850`) + version debug3 (`fc97043d`, image 2026-11-20 17:16) + bug 18 dense-ink JPEG line art and the full-screen BMP viewer path (`0f136820`) + version debug4 (`9cbf7708`, image 2026-12-09 18:13) — local, not pushed | crosspoint-reader · `wip/kccp-1.1.4` | 9cbf7708 |
| Krinik EPUB Linter (sub-project, clone `epub-linter/`) = 1.0.0 + the figure captions (`krinik_figures.py`, 1.1.0; `8ef77a9`, the judge fixes `6343dcc`) — local, not pushed | `MikalaiKryvusha/Krinik-EPUB-Linter` · `main` | 6343dcc |
| 1.1.3-debug2 (in work) = debug1 + epic 01 Ф2 «Кнопки в шторке» (`41718c61`) + LF fix (`376bcf11`) + Ф3 the shade (`261e5c63`) + idea 09 the viewer opens by shape (`9027b99a`) + epic 05 Ф1 the Home button model (`be6e9a16`) + Ф2 Home draws the model (`f9ae704b`) + Ф3 the button list scrolls (`a47582b0`) + Ф4 «Кнопки домашнего экрана» on the shared rows screen (`2fa20f3f`) + comment fixes (`5da8f37f`) + bug 07 the Cover Grid polarity (port of upstream `b9c23473`, `07df1501`) + the mama row «Для Мамы» on the Home buttons screen (`da382c2f`, interview #006) + epic 07 Ф1 figure keep-together (`869a5bd3`) + version 1.1.3-debug3 (`0d56b23a`) — local, not pushed; image `cp-2.0.0-krinik-1.1.3-debug3.bin` 2026-11-17 11:29 + epic 07 Ф2 caption (`90406599`, after the image) + epic 05 Ф5 the long tap on a Home button (`de8feb20`) + bug 09 span footnote targets (`df4fab1a`) + bug 11 note backlink (`87b8ead1`) + version 1.1.3-debug4 (`3e223b4d`) — image `cp-2.0.0-krinik-1.1.3-debug4.bin` 2026-11-17 20:32 + bugs 12/13 the shade (`3db21be8`) + version 1.1.3-debug5 (`e4afb337`) — image `cp-2.0.0-krinik-1.1.3-debug5.bin` 2026-11-17 21:24 | crosspoint-reader · `wip/kccp-1.1.3-debug2` | e4afb337 |
| 1.1.3-debug1 = debug10 + release 1.1.2 merged (`c6998e86`) + version 1.1.3 / `-debug1` + «Точная температура» ≤ 9 % (`d56b53e9`) + the dither test fix (`84c33f85`) + the remote-button test stub fix (`bcbd6dab`, red since debug10 `8538f3dd`) — local, not pushed; two judges passed; host suite 773/781 = the 8 known (`sh tools/host_tests.sh`, 19:22); NO image (the owner 19:01: not needed yet) | crosspoint-reader · `wip/kccp-1.1.3-debug1` | bcbd6dab |
| simulator fix: a plain refresh ends the absolute gray mode (bugs/06) — local, not pushed | crosspoint-simulator · `fix/gray-absolute-reset` (from `windows` = PR #62) | 49ded1a |
| debug2–5 work (was uncommitted on top of `nikolai-debug`) | `MikalaiKryvusha/crosspoint-reader` · `wip/krinik-debug5` | 78cfbf36 |
| its SDK delta | `MikalaiKryvusha/freeink-sdk` · `wip/krinik-debug5` | 548b401 |
| base of the debug line (1.1.1-debug) | crosspoint-reader · `nikolai-debug` | 2ccdbe38 |
| KCCP 1.1.2 release (tag `kccp-1.1.2`) | crosspoint-reader · `release/krinik-1.1.2` | 198d385e |
| krinik stable | crosspoint-reader · `nikolai` | a06a20d6 |
| Home flashlight, uncommitted worktree state | crosspoint-reader · `wip/home-flashlight` (on top of `pr/home-flashlight`) | 98ec9cab |
| SDK release line | freeink-sdk · `krinik-1.1.2` | 40ce5c3 |
| PR branches | crosspoint-reader · `pr/*` (table above) | — |
| PR images (raw links in PR bodies) | crosspoint-reader · `pr-assets` | f5c4082 |
| calibration tool | `MikalaiKryvusha/KEINKT` · `main` | a176601 |
| UI test runner dependency | `MikalaiKryvusha/KUIPS` v1.3.0 (`kuips-runner/package.json`) | — |

## What is in this repo

The tree and each part's role: `PROJECT_STRUCTURE_EXTERNAL_MAP.md` (the old list moved to `PROJECT_HISTORY.md`, «STATUS
trim 5»).
