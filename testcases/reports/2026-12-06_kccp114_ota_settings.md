# Test run report — 1.1.4 channel selection on regular and Mama profiles

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** KCCP working tree `wip/kccp-1.1.4`, based on `fc97043d` with the verified BMP and bug 18 changes

## 1. Work

Verify idea 12's default KCCP channel, switching to CrossPoint, retaining the choice over restart and switching back. Check the version and release-asset selection for both build identities. Basis: [idea 12](../../ideas/12_update_channel_kccp_or_crosspoint.md) and [the November replay](2026-11-18_kccp114_ideas11_12.md).

## 2. Contour

Native Windows X4 Pro and X4 Pro Mama simulators with the same recovered book and settings. The initial fixture omits `updateChannel`; each restart fixture contains the settings the previous run actually saved. `SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software` captured the window-independent frames. Both Windows simulator profiles exclude `OtaUpdater.cpp`, so the physical OTA fetch and install are separate verification.

## 3. Runs

| Moment (+03:00) | Command | Result |
|---|---|---|
| 2026-12-06 01:12:38–01:14:57 | `pio run -d firmware -e simulator_x4_pro_win -e simulator_x4_pro_mama_win` | Both SUCCESS |
| 2026-12-06 01:12:39 | Build `BmpToBmpTest LineArtFilterTest KccpVersionTest ReleaseJsonParserTest` with CMake, then CTest for the formerly selected suites | All 25 cases in BMP, line art and KCCP version passed |
| 2026-12-06 01:13:09 | `ctest --test-dir firmware/build/test -j1 --no-tests=error --output-on-failure -R '^ReleaseJsonParser\.'` | All 35 passed, including regular and Mama suffix selection |
| 2026-12-06 01:14:03 | `gh api repos/<repo>/releases/latest` for KCCP and CrossPoint, examining field order and asset names | Both observed responses put `tag_name` before `assets`. [KCCP 1.1.3](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.3) and [CrossPoint 2.0.0](https://github.com/crosspoint-reader/crosspoint-reader/releases/tag/2.0.0). |
| 2026-12-06 01:15:12, 01:15:20 | `SD_TEMPLATE=../.tmp/kccp114_ota_card sh tools/sim_run.sh kccp114_ota_home_<profile> '0:WAIT:Entering activity: EpubReader;1800:BACK;2000:WAIT:Entering activity: Home;2000:SHOT:home;3000:QUIT' ''` in the corresponding simulator env | Two Home frames, Mama profile shows the extra row |
| 2026-12-06 01:16:32, 01:16:45 | `SD_TEMPLATE=../.tmp/kccp114_ota_card sh tools/sim_run.sh kccp114_ota_toggle_<profile> '0:WAIT:Entering activity: EpubReader;1800:BACK;2000:WAIT:Entering activity: Home;2100:TAP:0.31,0.685;2300:WAIT:Entering activity: SettingsList;1400:CONFIRM;1600:WAIT:Entering activity: Settings$;1900:SHOT:default;2400:TAP:0.65,0.405;3900:SHOT:changed;4700:BACK;6300:QUIT' ''` in the corresponding simulator env | Both changed KCCP → CrossPoint and saved `updateChannel: 1` |
| 2026-12-06 01:17:34, 01:17:47 | Same input with `SD_TEMPLATE=../.tmp/kccp114_ota_reopen_<profile>` and run `kccp114_ota_restore_<profile>` | Both reopened on CrossPoint, switched back to KCCP and saved `updateChannel: 0` |

## 4. Checks

- Hygiene: both simulators built. All 60 selected host cases passed. The release parser exercises both asset name suffixes, and the version tests cover debug, test, RC and final ordering.
- Functional run: entered settings from Home in both profiles. Read the headed System screen and its channel label before and after each tap, the saved JSON field after exit, and the restored screen on the next boot.

| Case | Status | Observation |
|---|---|---|
| Ordinary Home and Mama Home | pass | Both reached Home. The Mama fixture displays «Для любимой Мамы». |
| Default, both profiles | pass | Without a saved field, both show KCCP. |
| CrossPoint, both profiles | pass | The label switches to CrossPoint. Saved value is 1, and both cold runs show CrossPoint again. |
| Return to KCCP, both profiles | pass | Both show KCCP after the tap and save value 0. |
| Selection from local release metadata fixture | pass | Ordinary selects `-kccp-1.1.4.bin`, Mama selects `-kccpm-1.1.4.bin`. |
| Physical fetch and install | blocked | This simulator excludes the device OTA implementation. The observed release metadata is read-only and carries the current release assets. |

## 5. Found

- The previous note attributed the missing device OTA verification to simulator networking. The configured simulator omits `OtaUpdater.cpp`, while other network simulations exist.
- The current public KCCP release still has only the old-name 1.1.3 image. The dual-image selection check used the planned 1.1.4 fixture rather than a live update.

## 6. Traces

`.tmp/kccp114_ota_runs/` holds all eight simulator runs. Build logs: `.tmp/kccp114_combined_sim_build.log`, `.tmp/kccp114_combined_host_test.log`, `.tmp/kccp114_ota_parser_test.log`.

## 7. Verdict

**partial** — both profile settings and local asset rules pass. The physical fetch and install remain a separate device case.
