# Test run report — CrossPoint 2.1.0rc firmware replay

**Created:** 2026-12-10 16:56 +03:00 · **Run by:** Codex · **Version/build:** firmware `d37868bb` over `d2270389`, SDK `e0447a9e`

## 1. Work

Validate the local firmware replay and the [integration case set](../TC_crosspoint210rc_rebase.md). The source baseline for KCCP behavior is checkpoint `f3de415d`.

## 2. Contour

Windows 11 with UCRT64 GCC 16.2.0. CMake and PlatformIO build in independent worktrees under `.tmp/cp210-rebase`. Native simulator uses upstream `20ded4d` with KCCP grayscale-preview reset and X4 Pro viewable insets.

## 3. Runs

| Moment | Command | Result |
|---|---|---|
| 2026-12-10 16:45 +03:00 | `cmake -S .tmp/cp210-rebase/firmware/test -B .tmp/cp210-rebase/firmware/build/test -G Ninja` with the already available GoogleTest v1.17.0 source | Configured 1,287 cases after build. |
| 2026-12-10 16:47 +03:00 | `cmake --build .tmp/cp210-rebase/firmware/build/test --parallel 10 -- -k 0` | First compile exposed the stale CSS flags size assertion and the new host fixtures that passed wide paths to narrow file APIs. |
| 2026-12-10 16:50 +03:00 | `cmake --build .tmp/cp210-rebase/firmware/build/test --parallel 10 -- -k 0` | All test binaries except the known `BookMetadataCacheTest` discovery failure. |
| 2026-12-10 16:53 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/firmware/test/test_side_button_orientation.py` | Exit 0. Existing 3,360 button mappings, legacy migration and all 16 preview states. |
| 2026-12-10 16:53 +03:00 | `ctest --test-dir .tmp/cp210-rebase/firmware/build/test -j 1 --output-on-failure` | 1,283 passed and four known host failures. Before the device build caught the image getter omission documented below. |
| 2026-12-10 16:57 +03:00 | `ctest --test-dir .tmp/cp210-rebase/firmware/build/test -j 1 -R '^(PageImageTargetTest\.|SideButtonOrientation$|CssParserTest\.BreakInside)' --output-on-failure` | 6 passed after the image-target fix. |
| 2026-12-10 17:01 +03:00 | `c++ -std=c++20 -Wall -Wextra -Werror .tmp/cp210-rebase/reading-session-offset-smoke.cpp -o .tmp/cp210-rebase/reading-session-offset-smoke.exe` then `reading-session-offset-smoke.exe` | UCRT production offset function returned +180 for MSK-3 and −300 for EST5. |
| 2026-12-10 17:02 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-mama simulator_x4_pro_mama_win .tmp/b18_geb_kel .tmp/cp210-rebase/mama-smoke.txt --binary .tmp/cp210-rebase/program-mama-preview.exe` | Opened the book, entered Mama and returned Home. |
| 2026-12-10 17:04 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-main simulator_x4_pro_win .tmp/b18_geb_kel .tmp/cp210-rebase/reader-smoke.txt` | Seven frames. Book, all three toolbar tabs, shade, and Home. Exposed missing-font metrics after shade close. |
| 2026-12-10 17:04 +03:00 | Per `<format>` = jpeg, png, bmp, photo: `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-view-<format> simulator_x4_pro_win .tmp/n-stream-fixtures/<format> .tmp/cp210-rebase/viewer-smoke.txt` | All four viewer frames match pre-rebase reference pixels. JPEG, PNG and BMP log streamed N. |
| 2026-12-10 17:08 +03:00 | `ctest --test-dir .tmp/cp210-rebase/firmware/build/test -j 1 -R '^(PageImageTargetTest\.|SideButtonOrientation$|CssParserTest\.BreakInside|PageSqueeze\.|ChapterAnchorPageTest\.|TextBlockDisplay\.)' --output-on-failure` | 44 passed after the font metric change. |
| 2026-12-10 17:08 +03:00 | `.pio-venv/Scripts/pio.exe run -d .tmp/cp210-rebase/firmware-sim -e simulator_x4_pro_win -e simulator_x4_pro_mama_win -j 10` | Both Windows simulator profiles built with the final code fixes. |
| 2026-12-10 17:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-shade-final simulator_x4_pro_win .tmp/b18_geb_kel .tmp/cp210-rebase/shade-preview-smoke.txt` | Upright glyph over landscape, relative rotation after tap, portrait reading after closing. The two missing-font messages did not recur. |
| 2026-12-10 17:10 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-image-final simulator_x4_pro_win .tmp/cp210-rebase/embedded-pxc-only .tmp/cp210-rebase/cached-image-smoke.txt` | Valid 2,204-byte pixel cache used for the page. A tap recreated the absent original and entered the viewer. Back repainted the source page. |
| 2026-12-10 17:10 +03:00 | Per `<mode>` = visible, hidden, plugins: `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-opds-<mode> simulator_x4_pro_win .tmp/cp210-rebase/opds-card-<mode> .tmp/cp210-rebase/home-route-smoke.txt` | Visible OPDS opened the browser's Wi-Fi path. Hidden OPDS was listed in File Transfer. Plugins opened the plugin catalog. |
| 2026-12-10 17:04–17:13 +03:00 | `.pio-venv/Scripts/pio.exe run -d .tmp/cp210-rebase/firmware -e x4pro-krinik -e x4pro-mama -j 10` | Both X4 Pro firmware builds passed. Flash used 5,641,930 and 5,644,806 bytes out of 6,553,600, respectively. |
| 2026-12-10 17:14 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-mama-final simulator_x4_pro_mama_win .tmp/b18_geb_kel .tmp/cp210-rebase/mama-smoke.txt` | Replayed the Mama route on the final simulator build. |
| 2026-12-10 17:14–17:15 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-legacy-cache simulator_x4_pro_win .tmp/cp210-rebase/old-cache-card .tmp/cp210-rebase/old-cache-smoke.txt` and the same run with `old-cache-card-six` | Both copies rebuilt CSS 21 → 22 and section 78 → 79. Both started in the saved spine. |
| 2026-12-10 17:18 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-stop-shade simulator_x4_pro_win .tmp/b18_geb_kel .tmp/cp210-rebase/shade-preview-smoke.txt` | Final committed simulator opened the shade and reflowed the reader. Four frames, zero missing-font messages. |
| 2026-12-10 17:18 +03:00 | `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-firmware-smoke.py rc-stop-png simulator_x4_pro_win .tmp/n-stream-fixtures/png .tmp/cp210-rebase/viewer-smoke.txt` | Opened the PNG viewer through Browse Files. Streamed N ran and the final picture WebP was byte-identical to the prior viewer. |

## 4. Checks

Hygiene: CSS, EPUB anchors and layout, bitmap palettes and source filtering, reader input, frontlight and version checks passed in the full native host run. The four recorded failures match `tools/host_tests_known_failures.txt`.

Functional run: both X4 Pro simulator profiles. Read the existing Home, book, toolbar, shade, Mama and image frames or their screen text. The saved position reopens on the copy of the owner's card. The three locally seeded Home configurations exercise the OPDS/Plugins routing.

| Case | Status | Observation |
|---|---|---|
| CP210-01 | pass | Seven reader and Home frames and the activity log. |
| CP210-02 | pass | Mama screen showed its header, heart and message. Back returned to Home with the same book and Mama row. |
| CP210-03 | pass | The host matrix covers all 16 states. In the actual shade screenshots the glyph starts upright on landscape, turns after tap, and the reader reflows on close. |
| CP210-04 | pass | The shared optional slot follows the saved order and opens OPDS or Plugins. File Transfer lists OPDS when the slot is hidden. |
| CP210-05 | pass | Seeded four-byte progress reopened spine 11, page 0 and rewrote to ten bytes. Archived ten-byte simulator state restored spine 11 near the saved text: page 59 → 60, offset 20,929 → 20,848. The seeded six-byte form restored the chapter fraction to page 59. Both archived-cache copies rebuilt CSS 21 → 22 and section 78 → 79. |
| CP210-06 | pass | Independent `fontFamily` and `break-inside: avoid` properties survive cache hydration. Existing caption, heading, shaping and anchor cases passed. |
| CP210-07 | pass | Three streamed N scenarios and the photo control retain pixel-identical viewer frames. Palette checks pass on the host. |
| CP210-08 | pass | Front- and side-button mappings, frontlight state, Home and shade model, and release selection host assertions passed. |
| CP210-09 | blocked | No reader volume present. Physical refresh, contrast, USB and flash are pending. |
| CP210-10 | pass | Source file absent from the seeded scratch card, then present after the tap. The logged viewer and reader-return paths both ran. |

## 5. Found

- The CSS wire allows a distinct `break-inside` state, but the original in-memory size check still required four bytes. Verify the compact six-byte bound independently of wire layout.
- Windows test path handling needed `path.string()` at narrow file API boundaries. Assertions and fixtures are preserved.
- The original shade test extracted the RC fixed-tile drawing block. The test extracts the KCCP configurable tile drawing and checks the same expected angles and coordinates.
- Build exposed a missing source getter left by the replay. The reader needs both the cache path and the internal EPUB path to open a full-size image from a page drawn using cached pixels.
- Native Windows required the UCRT time conversion calls in the RC reading-session logger. The simulator fork now uses upstream `20ded4d` with the two relevant KCCP display adjustments.
- [Bug 22](../../bugs/22_DONE_epub_cached_font_metrics_after_shade.md) — cached-page metrics now resolve the font variant through the same path as text rendering.
- The pinned RC source sets `crosspoint.version = 2.0.0` in PlatformIO. Ancestry and the SDK pin identify the trial source. Release image naming is a separate release decision.

## 6. Traces

- `.tmp/cp210-rebase/firmware-range-diff.txt` and `.tmp/cp210-rebase/{fw-host-build-native,fw-host-ctest-final,fw-orientation,fw-image-fix-host-test}.log`
- `.tmp/cp210-rebase/{fw-device-release-pair,fw-sim-pair,fw-sim-pair-final}.log`
- `.tmp/cp210-rebase/rc-mama-jhso5tto/{simulator.log,shots/}`
- `.tmp/cp210-rebase/{rc-main-lk450aec,rc-shade-final-z9zv3uok,rc-image-final-o7jxht93}/`, `rc-view-*` and `rc-opds-*`
- `.tmp/cp210-rebase/{fw-sim-font-final,fw-font-host-tests,fw-device-release-pair-final}.log`
- `.tmp/cp210-rebase/{rc-mama-final-3d2iyv07,rc-legacy-cache-453zh2lr,rc-legacy-cache-six-ofxk0bc4}/`
- `.tmp/cp210-rebase/{rc-stop-shade-wi019g31,rc-stop-png-r2cworxj}/`

## 7. Verdict

partial — the host and simulator gates and both device builds passed with the reported stand limits. The tested source patch matches the committed diff. Physical checks remain pending until the readers are available.
