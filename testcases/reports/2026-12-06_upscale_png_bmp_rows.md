# Test run report — PNG and BMP row producers for streamed N

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** Windows host prototype with installed PNGdec 1.1.6 and the built Bitmap host objects

## 1. Work

Complete the row-interface proof from [epic 18](../../plans/18_EPIC_viewer_content_upscaling.md) for PNG and BMP. Compare the streamed N output with the original pointer path on identical decoded grays. Measure codec input parity separately.

## 2. Contour

UCRT64 g++ 16.2.0. PNG uses the installed portable decoder with a host compatibility typedef for `uint` and the existing firmware grayscale conversion. BMP uses the Bitmap and BitmapHelpers objects from the freshly built BMP host target. Test images originate from private book fixtures or synthetic controls. No reader device participates.

## 3. Runs

- 2026-12-06 01:54–01:56 +03:00: compile the pinned PNGdec C/C++ sources with the scratch `host_png_compat.h`, link `probe_png.cpp` and run `probe_png.exe .tmp/upscale_stream_proto/png_rows`. Early probing found a gray mismatch; the final runner retains that observation separately from the pointer/stream comparison.
- 2026-12-06 01:58–02:00 +03:00: repeat the PNG run with constant filters, repacked IDAT boundaries, an identical filtered stream re-compressed and a structured synthetic input with mixed filters. `png_probe.log` records decoder-vs-Pillow differences and N parity separately.
- 2026-12-06 02:03:27 +03:00: compile `probe_bmp.cpp` with the existing BMP target's host includes and link the two built Bitmap objects, then run `probe_bmp.exe .tmp/upscale_stream_proto/bmp_rows`.

## 4. Checks

- Hygiene: stable gray raster lengths and exact output row counts; reference N retains the host raster, while the tested N consumes logical rows.
- Functional run: decode every fixture and feed the actual emitted grays into the row-fed prototype. Read the byte-comparison results, callback refusals and BMP short-read behavior.

| Case | Status | Observation |
|---|---|---|
| PNG 8-bit, 1-bit and RGBA | pass | Exact row-fed N vs pointer N on the emitted decoder grays, including alpha against white in the existing conversion. |
| PNG early output refusal | pass | Decoder result 8, one output row accepted and no completed stream. |
| PNG known equivalent compression pair | partial | The portable decoder output of the original compressed stream differs from Pillow in 74 grays with a maximum delta of 62, and the recompressed identical scanline data is exact. N matched its reference in both cases. [Bug 19](../../bugs/19_pngdec_portable_gray_divergence.md) |
| BMP 8-bit top-down and bottom-up | pass | Identical input grays in logical row order and exact N output. |
| Native 2-bit BMP and truncated BMP | pass | Exact palette grays and N for the native input. The truncated bottom-up file refuses its first logical row. |

## 5. Found

- The PNG mismatch survives a different division into IDAT chunks. The original and rebuilt compressed streams expand to identical filtered bytes with zlib. The prototype preserves the native decoder's grays without substituting Pillow as the live oracle.
- Logical BMP row reads give the same order with both physical file orientations. A short read leaves the prototype incomplete.

## 6. Traces

`.tmp/upscale_stream_proto/png_rows/png_probe.log`, `.tmp/upscale_stream_proto/bmp_rows/bmp_probe.log` and the fixtures beside them. [JPEG companion run](2026-12-06_upscale_jpeg_bands.md)

## 7. Verdict

**partial** — exact N parity on all emitted test rows. The portable PNG decoder difference and device verification remain open.
