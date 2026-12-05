# Test run report — native JPEGDEC callback bands into streamed N

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** Windows host prototype linked against the installed device JPEGDEC portable source

## 1. Work

Verify [epic 18's JPEG band prototype](../../plans/21_epic18_p3_jpeg_band_prototype.md) with the actual decoder library used by the firmware build. Compare N fed through completed source rows with N fed from a fully assembled raw grayscale reference frame.

## 2. Contour

UCRT64 g++ 16.2.0, installed `firmware/.pio/libdeps/x4pro-krinik/JPEGDEC/src`, using its portable host build. The JPEGDEC C++ source SHA-256 starts `90131a36` and the decoder core starts `938dddc7`. The prototype decodes from a host RAM file fixture. The input oracle copies the same callback pixels by absolute `x,y` address, checks coverage once per pixel and feeds the original N implementation. The streaming route uses at most one 16-row source band. Host parity covers the callback contract and grayscale N arithmetic.

## 3. Runs

- 2026-12-06 01:50:12 +03:00: compile the installed `JPEGDEC.cpp` to `.tmp/upscale_stream_proto/jpeg_band/JPEGDEC.o` with `g++ -std=c++20 -O2` and the decoder's source include path. Compile `probe_bands.cpp` with `-Wall -Wextra -pedantic`, link the object and run `probe_bands.exe .tmp/upscale_stream_proto/jpeg_band`.
- 2026-12-06 01:51:33 +03:00: rebuild the host harness and repeat the same run after adding the sticky error check and the extra callback control. Exit 0. The installed header logged a Windows macro redefinition warning.

## 4. Checks

- Hygiene: inspected the installed callback fields, buffer limit and cropped-edge logic. Three owner JPEGs and two generated odd-sized JPEGs cover the two band heights and split bands. The header-check control covers progressive JPEG.
- Functional run: decoded the five baseline files, validated ordered bands and padded stride, pushed their rows into the N prototype and compared every output byte to the independently assembled full-frame oracle. Exercised failure of the output sink with the real library.

| Case | Status | Observation |
|---|---|---|
| GEB text sheet `i_056` | pass | 16-row bands, two chunks at most, padded blocks, exact output match at 480 × 700 |
| GEB layer diagram `i_078` | pass | 16-row bands, one chunk at most, exact output match at 498 × 480 |
| Previously accepted formula `i_016` | pass | Exact output match at 316 × 800 |
| Generated baseline 4:4:4 and 4:2:0 | pass | 8-row single-chunk and 16-row split bands, respectively, both with clipped widths and exact output matches |
| Early refused output | pass | JPEGDEC returned 1 after the sink refused the second output row. The sticky callback failure and both incomplete signals prevented completion. |
| Progressive JPEG | pass | The header routed it away from full-row rendering. |
| Incomplete band, bad stride, repeat or extra fragment | pass | Rejected by the host assembler before it could report completeness. |

## 5. Found

- The pinned decoder on `i_056` actually emits a split band, which a full-row simulator shim cannot test.
- JPEGDEC's return code alone cannot establish completion. The adapter needs separate sticky failure, source-row and output-row checks before publishing a cache.
- Device heap, read scheduling with SD interrupts, the production cutoff table and integration of the content cue remain outside this host result.

## 6. Traces

`.tmp/upscale_stream_proto/jpeg_band/` contains the exact harness, fixtures and `band_probe.log`. [Research](../../researches/2026-12-06_idea14_streaming_upscale.md)

## 7. Verdict

**pass** for portable native JPEGDEC baseline band assembly and raw grayscale N parity on the listed cases.
