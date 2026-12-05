# Test run report — content cues for selecting the viewer scaler

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** host measurement and offline reference renderer

## 1. Work

Measure locally aligned compact components against the GEB comparisons recorded in [idea 14](../../ideas/14_viewer_smart_filter_bw_lowres.md). Compare row-wise components with a full-frame oracle, check the dot-pattern false positive and prepare same-geometry scaler comparisons.

## 2. Contour

Python with Pillow, the recovered original GEB EPUB and the owner's panel curve. Out-of-book examples come from [Barber’s engineering sketch-book](https://www.gutenberg.org/ebooks/58391) and [Hausmann’s catalogue of Dürer prints](https://www.gutenberg.org/ebooks/40637). Those samples test transfer of the cue. None carries an owner preference label.

## 3. Runs

- 2026-12-06 01:38:29–01:38:32 +03:00: `python -I -X utf8 .tmp/upscale_stream_proto/content_probe.py .tmp/b18_geb_orig/geb.epub .tmp/upscale_stream_proto/content_probe.csv`. 174 GEB inputs, 12 selected images compared exactly with the full-frame oracle and synthetic 8-connected boundaries checked.
- 2026-12-06 01:39:26 +03:00: count CSV candidates at 0.50, 0.55, 0.60 and 0.65, requiring 12 compact components and an existing line-art verdict. Counts were 39, 33, 30 and 27 of 109.
- 2026-12-06 01:40:20–01:40:22 +03:00: `python -I -X utf8 .tmp/upscale_stream_proto/make_content_pairs.py .tmp/b18_geb_orig/geb.epub .tmp/b18_geb_orig/.crosspoint/panel_curve.txt .tmp/upscale_stream_proto/ab`. Seven blind pairs with identical geometry, cleanup, panel curve and gray quantization per pair.
- 2026-12-06 01:41 +03:00: rerun six sample measurements at gray thresholds 88, 96 and 104 and at four rotations.
- 2026-12-06 01:43:16 +03:00: score eight spaced illustrations per held-out book by archive-member name, with any image above the area cap reduced before measurement.

## 4. Checks

- Hygiene: the scanline output agreed exactly with the frame oracle on all selected controls. The 480 × 800 alternating checkerboard returned one 8-connected region, with a peak of 480 spans across two rows and 240 active roots after row merges. The observed GEB peaks were 234 spans and 139 post-merge roots. These counters omit completed boxes retained for scoring.
- Functional run: measured the candidate classifier on actual files, checked rotations and threshold sensitivity and rendered blind scaler pairs from the same corrected pixels. Firmware still uses its established selector.

| Case | Status | Observation |
|---|---|---|
| Large GEB reference comparisons | pass | At the experimental 0.55 score threshold, `i_056` and `i_078` pass and `i_088` stays out. The same outcomes held for the measured ink thresholds and rotations. |
| Dot pattern `i_087` | pass | The coarse alignment counter selected it. The local-neighbor score dropped to 0.182 or below across rotations. |
| Previously accepted small samples | partial | The text cue alone misses the old small examples. Their current N path supplies the compatibility control. |
| Sparse drawing transfer | partial | The 16 held-out images all stayed below 0.55, including mechanical plates with sparse indices. The cue favors dense or repeated text. |
| Blind pairs | pass | Seven matching-geometry A/B files and their order key are available. Mixed illustration `i_022` remains a useful review case. |

## 5. Found

- Neighbor alignment removes the clear `i_087` false positive while preserving the three accepted large choices in the measured settings.
- The independent review proposed a 60 × 60 synthetic grid of identical 3 × 3 dots spaced every 6 pixels. A rerun found 100 compact components, a line-art verdict and an alignment score of 1.000. The local cue still has a repeat-pattern false positive.
- The broad word “diagram” includes sparse mechanical sheets whose content is quite different from the GEB layer diagram. The cue supports a conservative positive text signal.
- These are controlled offline comparisons. Pillow's ordinary renderer does not model the device JPEG decoder's fixed-point block interpolation byte for byte.
- Host grayscale measurements use Pillow data. Native JPEG band boundaries are a separate integration case.

## 6. Traces

`.tmp/upscale_stream_proto/content_probe.py`, `content_probe.csv`, `content_probe.log`, `content_triage.webp`,
`ab/`, `heldout/selection.json`, `heldout/selection.webp` and `heldout/metrics.log`. [Research](../../researches/2026-12-06_idea14_streaming_upscale.md)

## 7. Verdict

**partial** — the measurements support a narrower content cue on the accepted GEB controls. Treatment of sparse and mixed diagrams remains a product choice.
