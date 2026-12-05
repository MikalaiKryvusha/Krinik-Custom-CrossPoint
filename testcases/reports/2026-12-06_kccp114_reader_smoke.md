# Test run report — 1.1.4 reader and toolbar smoke on X4 Pro and Mama

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** combined local `wip/kccp-1.1.4` source, base `fc97043d`

## 1. Work

Replay the core reading path, the three reader toolbar panels, the shade and return to Home on both release-line profiles. Verify portrait panel capacity and figure captions on the Mama profile. The test basis is [the toolbar case set](../TC_kccp114_toolbar_lists_circle.md) and [bug 18](../../bugs/18_figure_caption_torn_on_reader.md).

## 2. Contour

Windows X4 Pro simulators `simulator_x4_pro_win` and `simulator_x4_pro_mama_win` built for the [update settings run](2026-12-06_kccp114_ota_settings.md). Recovered bound GEB EPUB, owner settings, Literata in landscape and a portrait copy of the same card. Commands used `SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software CROSSPOINT_SIM_SCREEN_TEXT=1`.

## 3. Runs

| Moment (+03:00) | Command | Result |
|---|---|---|
| 2026-12-06 01:19:46, 01:19:55 | Per profile `SD_TEMPLATE=../.tmp/b18_geb_kel sh tools/sim_run.sh kccp114_reader_toolbar_<profile> '0:WAIT:Entering activity: EpubReader;4000:SHOT:book;5000:TAP:0.5,0.5;6400:SHOT:toolbar;7600:QUIT' ''` | Measured toolbar targets |
| 2026-12-06 01:20:26 | Landscape main path with only two Back events after opening the shade from an open toolbar | Timed out waiting for Home. All six earlier frames were saved. The second Back closed the toolbar and left the book open. |
| 2026-12-06 01:21:59, 01:22:24 | Per profile `SD_TEMPLATE=../.tmp/b18_geb_kel SIM_TIMEOUT=39 sh tools/sim_run.sh kccp114_reader_smoke_back_<profile> '0:WAIT:Entering activity: EpubReader;3200:SHOT:book;4000:TAP:0.5,0.5;5100:SHOT:toolbar;5650:TAP:0.188,0.894;6900:SHOT:contents;7500:TAP:0.503,0.894;8900:SHOT:text;9500:TAP:0.818,0.894;11000:SHOT:more;11800:BACK;13500:SWIPE:0.5,0.0,0.5,0.5,300;13900:WAIT:Entering activity: FrontlightPanel;2100:SHOT:shade;2900:BACK;4700:BACK;5900:BACK;6200:WAIT:Entering activity: Home;1500:SHOT:home;2500:QUIT' ''` | 7 frames each, reached Home |
| 2026-12-06 01:23:44 | Same main-profile sequence using `SD_TEMPLATE=../.tmp/kccp114_reader_portrait`, toolbar tap height .945 | 7 frames, including Portrait contents, text settings and More |
| 2026-12-06 01:23:44 | `CARD=.tmp/kccp114_caption_smoke START=28 SIM_ENV=simulator_x4_pro_mama_win SIM_TIMEOUT=40 sh tools/sim_pages.sh kccp114_caption_mama 11 8` | 8 frames, caption carry visible through page 36 |

## 4. Checks

- Hygiene: the two simulator builds succeeded. 25 targeted host cases and 35 release parser cases passed on the same working source. See the [update settings run](2026-12-06_kccp114_ota_settings.md).
- Functional run: read the actual book, toolbar, panel, shade and Home frames. Read the Mama figure and caption frames after page turns. The scripts logged nine known FreeType auto-hinting errors per reader run.

| Case | Status | Observation |
|---|---|---|
| Book → toolbar in both profiles | pass | The book opens in the owner's landscape orientation and the three toolbar icons are available. |
| Contents, Text, More in both landscape profiles | pass | Each panel has four rows visible. |
| Portrait panels | pass | Contents 7 rows, Text 5, More 7. |
| Shade and return to Home | pass | The night circle is visible and the app returns to Home using the documented Back sequence. |
| Bound book in Mama profile | pass | Figure 17 shares page 30 with both caption lines. Figure 18 shares page 35 with five lines and its caption continues on page 36. |

## 5. Found

- Navigation from an open toolbar after opening the shade includes one extra Back action before reaching Home. The corrected input walks all three layers.
- The observed caption layout survives integrating the BMP and JPEG detector changes.

## 6. Traces

`.tmp/kccp114_reader_smoke/` holds all frames and logs. Builds and host tests are linked from the [update settings run](2026-12-06_kccp114_ota_settings.md).

## 7. Verdict

**pass** for the listed simulator cases on both profiles. The run did not exercise the physical panel or a released image.
