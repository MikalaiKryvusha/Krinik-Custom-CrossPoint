# Test run report — KCCP 1.1.4 viewer scaler selection

**Created:** 2026-12-10 18:58 +03:00 · **Version/build:** KCCP 1.1.4-debug7 at `59db5979` over CrossPoint 2.1.0rc, with SDK `e0447a9e`

## 1. Work

Exercise the general picture selector against the owner's accepted small formula, three larger GEB examples, hatched arches, and both newly accepted sparse engineering sheets. Check ordinary rendering controls, full native host integration, and the two X4 Pro build profiles. Basis: [plan 20](../../plans/20_epic18_p2_content_signals.md) and [viewer cases 15–20](../TC_idea14_smart_filter.md#content-based-n-in-the-full-screen-viewer).

## 2. Contour

KCCP's isolated CrossPoint RC firmware and simulator trees, pinned SDK `e0447a9e`, native Windows UCRT64, two simulator build profiles and SDL software capture. The simulator replay opens images from Browse Files on dedicated card copies. The image fixtures include the owner's panel curve. Private GEB assets and screen captures remain in `.tmp/`.

## 3. Runs

- 2026-12-10 18:35–18:58 +03:00, `ctest --test-dir .tmp/cp210-rebase/firmware/build/test -j 1 -R '^(SharpContentTest\.|SharpUpscaleTest\.)' --output-on-failure`: the first synthetic 90° control failed. The revised checks passed 15/15 after testing both edges, both bucket phases, reciprocal bounds and the sparse-outline fixture.
- 2026-12-10 18:43–18:50 +03:00, `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-selector-replay.py`: first cross-format run exposed a 498×479 JPEG/PNG fit against 498×480 BMP. After the integer N fit, all 22 image openings reached the expected decision and produced matching PNG/BMP and cross-profile caches. The legacy formula frame remained pixel-identical. This run preceded the two sparse-sheet positives.
- 2026-12-10 18:50–18:58 +03:00, `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/upscale_stream_proto/measure_diagram_ink.py .tmp/b18_geb_orig/geb.epub`: light-ink stroke analysis matched both sparse engineering sheets in four orientations. The contact sheet of 16 extra GEB candidates contains text, glyphs, notation and line schemes.
- 2026-12-10 18:58 +03:00, `.tmp/upscale_stream_proto/jpeg_band/probe_production.exe .tmp/upscale_stream_proto/jpeg_band`: the native JPEGDEC harness detected the progressive fixture and bypassed complete row decoding. Incomplete baseline streams remained rejected. This exercises the codec classification, and the default Windows viewer sim uses a shim that always reports baseline.
- 2026-12-10 18:58–19:00 +03:00, `ctest --test-dir .tmp/cp210-rebase/firmware/build/test -j 1 --output-on-failure` with `PYTHONUTF8=1`: 1,289 of 1,293 pass, the four listed failures are unchanged Windows exclusions.
- 2026-12-10 18:56–19:01 +03:00, `pio run -d .tmp/cp210-rebase/firmware-sim -e simulator_x4_pro_win -e simulator_x4_pro_mama_win -j 7` and `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-selector-replay.py`: 13 image cases per profile, 52 frames, matching PNG/BMP and cross-profile caches. The old formula frame remains pixel-identical. Both engineering sheets use N.
- 2026-12-10 19:00–19:02 +03:00, `.pio-venv/Scripts/python.exe -I -X utf8 .tmp/cp210-rebase/run-114-regression.py` then `--reuse` to check the captured runs against the prior RC's expected section-cache invalidation: seven reader and Home runs with 27 screenshots. Reflow clears the mismatched section cache and renders the page, as in the same fixture on `d37868bb`.
- 2026-12-10 19:00 +03:00, `SharpContentMutant.exe --gtest_filter=SharpContentTest.SparseOutlinesRequireLongStrokesInBothDirections`: a scratch compilation with the sparse branch disabled failed the positive assertion. The regular build passes the same check.
- 2026-12-10 19:07–19:11 +03:00, full `ctest`, then fresh `run-selector-replay.py` and `run-114-regression.py` executions after the incomplete-probe fallback correction. 1,290 of 1,294 host cases passed with the four known exclusions, all 26 viewer openings passed, and all seven reader cases passed. The added fallback check distinguishes a completed ambiguous probe, texture, incomplete decode, and the permanent workspace limit.
- 2026-12-10 19:16–19:18 +03:00, `gh release create kccp-1.1.4-debug7 --draft` and `gh release view kccp-1.1.4-debug7` in `MikalaiKryvusha/Krinik-Custom-CrossPoint`: uploaded source archives for firmware `59db5979` and SDK `e0447a9e`, confirmed the draft metadata and archived bytes. The SDK pin matches the firmware tree. The publishing judge verified the brief release notes against the simulator evidence and firmware version. The owner's separate proofreading was not run for this debug note.
- 2026-12-10 19:18–19:20 +03:00, `pio run -d .tmp/cp210-rebase/firmware -e x4pro-krinik-debug`: built the 5,653,504-byte image with the embedded version `cp-2.0.0-kccp-1.1.4-debug7` and board tag `x4pro`. `gh release upload kccp-1.1.4-debug7` attached the binary and `SHA256SUMS.txt`. Verified all four draft asset sizes and SHA-256 digests before `gh release edit kccp-1.1.4-debug7 --draft=false --latest`. The public release response and page both show the published debug7 build as Latest.
- 2026-12-10 19:20 +03:00, `curl.exe --fail --location https://api.github.com/repos/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/latest`, the production release-parser harness `check-ota-feed.exe`, and an unauthenticated download of the selected binary: the parser selected the public image for debug6, did not offer it to debug7, and returned the expected size and URL. The public download SHA-256 is `5ff4db5691c2ca0837150cb9bed9168d766af31385b4f126f909dda503992847`, equal to the local image. The test rejected the previous public 1.1.3 feed when expecting debug7.
- 2026-12-10 19:22 +03:00, `pio run -d .tmp/cp210-rebase/firmware -e x4pro-krinik-debug -e x4pro-krinik -e x4pro-mama -j 8`: all three builds succeeded, including both standard hardware profiles. The OTA publication contains the regular X4 Pro debug image.

## 4. Checks

Hygiene: independent source review, tracked code diff, 16 passing targeted host cases, and 1,290/1,294 across the final full host suite. `TrustedTimeTimezone`, `CssParserTest.FailedPromotionRestoresTheOnlyBackupCache`, `BookMetadataCacheTest_NOT_BUILT`, and `PatchAnimatedGif` match the project's Windows list.

Functional run: opened 13 images through Browse Files on each profile and checked their logs and bitmap caches. Both engineering-sheet caches selected N. The full-screen capture of the first sheet shows the numbered details. The suite also exercised Home and the Mama route, reader toolbar and shade return, delayed orientation change, two legacy-cache inputs, and a cached EPUB image opened at full size. The reflow frame shows a portrait page after the shade closes. The production GitHub feed and binary download passed the public readback. The physical installation and reboot have no observation yet.

## 5. Found

- A two-axis dot grid can mimic short lines of text. The new selector assigns texture before the small-image fallback. Both the synthetic checked variants and the small PNG simulator fixture remain on ordinary scaling.
- A single edge bucket and asymmetric aspect bounds can make the same letters fail after rotation. The updated host fixtures cover both failures.
- The different output height came from float rounding on the JPEG/PNG side. The selected N path now shares the existing integer BMP fit. Ordinary conversions retain their established layout.
- `BookMetadataCacheTest` discovery returned `0xc0000374`, an existing Windows exclusion. Without `PYTHONUTF8=1`, three Python script checks read UTF-8 C++ as cp1251. They pass under the documented environment.

## 6. Traces

`.tmp/cp210-rebase/selector-simulator_*` contains logs, screenshots and converted BMP caches. Final build and host logs: `.tmp/cp210-rebase/selector-debug7-*.log`. The public response and matching downloaded image are `ota-debug7-public.json` and `ota-debug7-public.bin` in the same scratch root. [GitHub release](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.4-debug7). The original owner choices are in [homework 10](../../homeworks/10_DONE_sparse_diagram_upscale.md).

## 7. Verdict

**Partial.** The content selector, both sparse positives, ordinary controls and reader regression pass on both simulator profiles. The native JPEG harness identifies the progressive case. The published debug7 is offered to a debug6 client using the production GitHub feed, and its binary download is identical to the validated local image. Physical decoder memory, e-ink rendering, installation and reboot remain pending.
