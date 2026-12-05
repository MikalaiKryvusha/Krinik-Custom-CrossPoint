# Plan 21 — epic 18, phase 3: verify JPEG bands before decoder integration

> **Created:** 2026-12-06 · **Parent:** [epic 18](18_EPIC_viewer_content_upscaling.md) → Ф3 · **Status:** JPEG band prototype passed on the host · **Outbound:** —

## Goal vector

Feed ordered source rows into the verified N stage from the actual pinned JPEGDEC callback contract. Verify width, stride and row completion independently from any unapproved content threshold.

## Acceptance

- For the native JPEGDEC baseline path, a bounded band buffer emits exactly the source width and height in order, and the band-fed N image matches N fed from a fully assembled reference frame from the same decoder.
- Exercise both a full-width callback and a multiple-fragment band, with an odd width, padded stride and a clipped last band. Include the owner's large JPEG controls.
- Reject a gap, overlap, premature end or refused output before treating a frame as complete. Put a progressive case through its existing fallback decision. The host prototype leaves firmware code and selector behavior untouched.

## Steps

Meta-plan anchor: **«Ф3 — декодеры и кэш»**.

- [x] Compiled the pinned JPEGDEC portable source alongside the scratch band assembler, using full-size grayscale baseline extraction.
- [x] Connected the band feed to the host N prototype and compared it with coordinate writes into the full reference frame.
- [x] Logged callback shapes and counts. With a refused output row JPEGDEC returned success, while the verified assembly and output both remained incomplete.
- [x] Recorded coverage and scope in the [host run](../testcases/reports/2026-12-06_upscale_jpeg_bands.md). The ESP32 target and device memory remain separate checks.
