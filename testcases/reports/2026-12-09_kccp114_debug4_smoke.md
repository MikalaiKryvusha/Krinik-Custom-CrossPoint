# Test run report — KCCP 1.1.4-debug4 smoke before the reader

**Created:** 2026-12-09 · **Run by:** Claude Code · **Version/build:** firmware `wip/kccp-1.1.4` `9cbf7708` (= checkpoint `c5e6c35f` committed as `0f136820` + version bump), image `cp-2.0.0-kccp-1.1.4-debug4.bin`

## 1. Work

The simulator smoke the canon requires before an image goes to the owner's reader (`AGENT_GUIDE.md` → Test harness, item 3), for the commit the debug4 image was built from. Basis: the 2026-12-06 reader smoke, the bug 18 filter replay and the BMP viewer report. The owner asked for debug4 ahead of the full 1.1.4 scope (`STATUS.md`, 2026-12-09 18:06 +03:00).

## 2. Contour

Native Windows simulator, profiles `simulator_x4_pro_win` and `simulator_x4_pro_mama_win`, both built from `9cbf7708`. Headless `SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software` (HOUSE_RULES §2). Cards: `.tmp/b18_geb_kel` (the owner's settings and the bound GEB), `.tmp/b18_replay_2026-12-06/b18_dec06_view_{15,17}/sd` (debug3 caches), `.tmp/b18_view_control_140` (photo control). Device image built with `x4pro-krinik-debug`.

## 3. Runs

| Moment (+03:00) | Command | Result |
|---|---|---|
| 2026-12-09 18:08–18:13 | `pio run -d firmware -e x4pro-krinik-debug` | SUCCESS, 333 s; version string in the image `cp-2.0.0-kccp-1.1.4-debug4` |
| 2026-12-09 18:13 | `ctest --test-dir firmware/build/test -j1 -R '^(BmpToBmpTest\|LineArtFilterTest)\.'` | 16/16 pass, five new cases present; executables newer than the sources |
| 2026-12-09 18:14 | `pio run -d firmware -e simulator_x4_pro_win`, then `-e simulator_x4_pro_mama_win` | SUCCESS, 47 s and 43 s |
| 2026-12-09 18:15:35, 18:15:59 | Per profile `SD_TEMPLATE=../.tmp/b18_geb_kel SIM_TIMEOUT=39 sh tools/sim_run.sh debug4_smoke_<profile> '<the 2026-12-06 smoke_back script>' ''` | 7 frames each, Home reached |
| 2026-12-09 18:16:39, 18:16:49 | Per figure `15`, `17`: the 2026-12-06 `b18_dec06_fixed_home_<id>` script into `debug4_fig_<id>` | 2 frames each |
| 2026-12-09 18:16:59 | `SD_TEMPLATE=../.tmp/b18_view_control_140 SIM_TIMEOUT=20 sh tools/sim_run.sh debug4_ctrl_140 '0:WAIT:Entering activity: BmpViewer;3000:SHOT:view;4000:QUIT' ''` | 1 frame |
| 2026-12-09 18:17 | `tools/shot_diff.py .tmp/b18_filter_2026-12-06/<run>/shots qa_runs/<debug4 run>/shots` (22 32 for pages, 0 0 for the control) | 0 differing pixels in all five frames |

## 4. Checks

- Hygiene: device and both simulator builds; 16 host cases of the two changed modules.
- Functional run: opened the bound GEB through the reader path on both profiles and read the book, toolbar, contents, text, More, shade and Home frames; tapped figures 15 and 17 on debug3-era caches and read the page and viewer frames; opened the photo control in the viewer.

| Case | Status | Observation |
|---|---|---|
| smoke: book → toolbar → shade → Home, main profile | pass | All seven frames read; Home without the Mama row |
| smoke: same, Mama profile | pass | All seven frames; Home ends with «Для любимой Мамы» |
| Figure 15 page and viewer | pass | Clean white background; the page requested the `_f2` cache key (filter version 2); pixel-identical to the verified 2026-12-06 frames |
| Figure 17 page and viewer | pass | Same as figure 15 |
| Photo control i_140 | pass | Grays kept, pixel-identical to the 2026-12-06 control frame |
| Log errors | pass | Only the known FreeType auto-hinting lines: 9 per reader run, 5 per figure run, 4 for the control — the 2026-12-06 counts |

## 5. Found

none

## 6. Traces

`.tmp/debug4_2026-12-09/` — runs `debug4_smoke_win`, `debug4_smoke_mama_win`, `debug4_fig_15`, `debug4_fig_17`, `debug4_ctrl_140` (shots and `log.txt`; parked with `tools/park_runs.sh`: the book pages and pictures are third-party). Image `firmware-builds/cp-2.0.0-kccp-1.1.4-debug4.bin`, SHA-256 `3e66b1482e4f6b5787e06844fa94ec57f3c5f92428f9709c1e2a542917a739a0`; the copy on the reader's card `/.firmware/` hashed to the same value, then the reader was ejected (2026-12-09 18:18).

## 7. Verdict

pass — debug4 matches the verified 2026-12-06 checkpoint on the simulator. Not verified on the reader: the e-ink panel, the flash itself and the physical OTA install. The repaired GEB EPUB (captions of figures 17 and 18) is still not on the card.
