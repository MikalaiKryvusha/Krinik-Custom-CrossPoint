# Test run report — full-screen BMP cleanup

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** local diff in `.tmp/bmp_worktree_2026-12-06/`, based on `ee134d23` plus the bug 18 detector and BMP review fixes

## 1. Work

Verify [idea 14's BMP continuation](../../ideas/14_viewer_smart_filter_bw_lowres.md), including the full-screen PNG and JPEG controls. Functional cases cover a small drawing, a photo, off, calibration and native 2-bit frames. Host cases cover the timing of the filter relative to interpolation and direct quantization of noncanonical 1- and 2-bit palettes.

## 2. Contour

Native Windows X4 Pro simulator `simulator_x4_pro_win`, simulator `190cff0`. The control executable was saved from the bug 18 JPEG candidate before integrating BMP, SHA-256 `605458669144d2ec20fc0602b5cea2c5945e2ddb091a57ca28edd008b29172dd`. The BMP templates were recovered by checksum from the Recycle Bin. Low-bit fixtures use a black stripe, optional gray stripe and white field at 64 × 48 or 820 × 120. The PNG fixture is an encoded 1-bit 480 × 800 frame. Host tests use a fresh Ninja/CMake build tree whose pre-build BMP discovery listed only `BmpToBmpTest_NOT_BUILT`.

## 3. Runs

| Moment (+03:00) | Command | Result |
|---|---|---|
| 2026-12-06 00:44 and 00:49 | `FW_DIR=D:/work/ai_sandbox/KCCP/.tmp/bmp_baseline SD_TEMPLATE=../.tmp/<card> SIM_ENV=simulator_x4_pro_win SIM_TIMEOUT=18 sh tools/sim_run.sh bmp_dec06_before_<case> '0:WAIT:Entering activity: BmpViewer;3000:SHOT:view;4000:QUIT' ''` | One frame per baseline BMP case |
| 2026-12-06 01:00:18 | `cmake --build .tmp/bmp_worktree_2026-12-06/build/test --target BmpToBmpTest LineArtFilterTest` then `ctest --test-dir .tmp/bmp_worktree_2026-12-06/build/test -j1 --no-tests=error --output-on-failure -R '^(BmpToBmpTest\|LineArtFilterTest)\.'` | 16/16 pass, including seven fresh BMP cases |
| 2026-12-06 01:00:18–01:02:45 | `pio run -d .tmp/bmp_worktree_2026-12-06 -e simulator_x4_pro_win` | SUCCESS, 145.92 s |
| 2026-12-06 01:01:19–01:04:41 | `cmake --build .tmp/bmp_worktree_2026-12-06/build/test -j 6 -- -k 0` then `ctest --test-dir .tmp/bmp_worktree_2026-12-06/build/test -j1 --output-on-failure` | 1016 tests, 9 known Windows failures, 0 new failures |
| 2026-12-06 01:03:24–01:04:16 | Same viewer script as baseline, with `FW_DIR=D:/work/ai_sandbox/KCCP/.tmp/bmp_worktree_2026-12-06` and `bmp_dec06_after_<case>` | 9 frames, 0 errors in each run |
| 2026-12-06 01:04:16, 01:04:26 | Repeat each seeded GEB tap command from the [detector replay](2026-12-06_bug18_filter.md) with the combined simulator and samples `bmp_dec06_jpeg_15` and `bmp_dec06_jpeg_17` | 2 frames each, both filters fired on both paths |
| 2026-12-06 01:06:04 | `tools/shot_diff.py <before>/shots <after>/shots 0 0` for six controls, with cache BMP SHA-256 | Zero differing pixels, identical BMP bytes for every control with a cache |
| 2026-12-06 01:06:31–01:07 | Repeat the PNG case with `SDL_VIDEODRIVER=dummy` first, then with both `SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software` | Dummy alone produced no shot. The software renderer produced an exact pixel match to the windowed PNG case. |

## 4. Checks

- Hygiene: independent review covered correctness, architecture, embedded resource use and text. The new native palette and interpolation tests passed in the freshly built executable. The full host run matches the tracked nine-case Windows list.
- Functional run: opened each image, read the WebP shots and log, inspected output BMP geometry, tested the filter toggle, and repeated original in-book JPEG taps. Verified bytes and pixels against the prior simulator.

| Case | Status | Observation |
|---|---|---|
| Small formula `i_016.bmp`, on | pass | Cut 203 and N at 316 × 800. The restored Pillow comparator found 0 differences in 252,800 output levels. |
| The same BMP with cleanup off and Turing `i_140.bmp` with it on | pass | Both match baseline at pixel and cache byte level. The photo's histogram ran without cutting. |
| Native 64 × 48 2-bit with a gray stripe | pass | Cut 160. The output is 64 × 48 at 2 bits. The black stripe remains level 0 and the gray stripe becomes level 3. |
| Fitting low-bit with cleanup off and fitting binary image | pass | Both keep direct drawing and match their baseline pixels without creating a viewer BMP cache. |
| Large 820 × 120 2-bit | pass | Cut 160 at source and output cached as 800 × 117 at 2 bits. |
| BMP calibration-path fixture and 1-bit source PNG | pass | Both match baseline pixels and cached BMP bytes. The PNG has a persistent viewer cache. The simulator PNG decoder logged normalized RGBA 8-bit, so the physical decoder's 1-bit histogram-skip condition was verified by code inspection. |
| GEB JPEG figures 15 and 17 | pass | Cut 160 inline and after tap. Both viewer WebP files match the bug 18 detector candidate byte for byte. |
| Headless PNG screenshot | pass | Windowed and `SDL_VIDEODRIVER=dummy SDL_RENDER_DRIVER=software` frames match pixel for pixel. |

## 5. Found

- Fresh CMake discovery removed the stale BMP test failure from the previous host tree. All seven BMP cases ran from the fresh executable.
- On the Windows simulator, the dummy SDL driver needs the software renderer for screenshot capture.
- Review addressed native palette conversion, bounded retries after failed cleanup/scale output, and preservation of the established PNG cache policy. The shortage-of-disk-space fallback was checked by tracing code. The run did not fill a physical card.

## 6. Traces

`.tmp/bmp_before_2026-12-06/` has the baseline BMP frames. `.tmp/bmp_viewer_2026-12-06/` has the candidate frames, PNG baseline, both headless runs and JPEG reruns. Logs: `.tmp/bmp_candidate_host_test.log`, `.tmp/bmp_full_host_test.log`, `.tmp/bmp_full_host_build.log`, `.tmp/bmp_candidate_sim_build.log`. Reference comparator: `.tmp/compare_view_cache_file.py`.

## 7. Verdict

**pass** for the listed simulator cases on the isolated checkout. The existing Windows host failures remain within the known list. The combined firmware will be checked on the primary branch as part of the full 1.1.4 scope.
