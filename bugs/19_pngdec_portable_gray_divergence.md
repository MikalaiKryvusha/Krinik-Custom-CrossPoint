# Bug 19 — portable PNGdec emits different grays for equivalent compressed pixel streams

**Status:** 🔴 OPEN · **Severity:** S2 · **Version/build:** installed PNGdec 1.1.6, portable C/C++ build under Windows UCRT64
**When/context:** 2026-12-06 01:54–02:01 +03:00, checking native scanlines for idea 14
**Fixing:** verify the same sample on the X4 Pro decoder when the physical reader is available

## Goal and acceptance

Equivalent legal PNG encodings of the same pixels yield identical decoded gray bytes. The sample and its repacked control must compare byte for byte in the device decoder, with the tested build and pixel format recorded.

## Symptom

The host build of the installed PNGdec returned success for both grayscale files. The original compression
emitted 74 grays different from the source with a maximum absolute delta of 62. The recompressed control emitted
the expected 159,873 grays exactly.

## Repro

1. Use the private fixtures in `.tmp/upscale_stream_proto/png_rows/`. `i_056.png` is a Pillow grayscale PNG of
   the 331 × 483 source. `mixed_rebuilt.png` uses the same filtered scanline bytes, recompressed with Python zlib.
2. Link `probe_png.cpp` against the pinned PNGdec and its zlib sources. On Windows the portable `-D__LINUX__`
   build uses the local `host_png_compat.h` typedef for `uint` in the vendor C sources.
3. Run `probe_png.exe .tmp/upscale_stream_proto/png_rows` and compare the two `Pillow differences` lines.
   The test uses the firmware grayscale-row conversion in both cases.

## Forensics

- The original and the one-IDAT repack have the same compressed bytes, SHA-256 `45f2e6043676d28790cce9a017b32eb67b9586ffb102a995f541e404b1136cef`. Both diverge at the same count and maximum delta.
- The rebuilt compressed stream begins `f274c7750a6b3550`. All three independently inflated filtered streams have
  SHA-256 `f379f52ad91d409bcf664f4e2b63f62a1b100758a500f4081aa45e2c9e6636c8`. Pillow reads identical pixels from them.
- Native output on the first diagnostic stopped at `x=18, y=272: 254 vs 255`. The unfiltered gray oracle is the
  original source and the second decoder comparison uses exactly the emitted rows, so this is separate from row-fed N.

## Hypothesis and follow-up

The difference is associated with the compressed stream rather than the IDAT split or the filtered scanline contents.
The host results do not isolate inflate from the vendor input buffering around it. Compare both inputs through the
reader's installed path before deciding on a library fix. Preserve a new failure (if observed) as a regression case
with known pixels and a public-safe fixture before any upstream report.

## Links

[Streaming upscale research](../researches/2026-12-06_idea14_streaming_upscale.md) · `.tmp/upscale_stream_proto/png_rows/png_probe.log`
