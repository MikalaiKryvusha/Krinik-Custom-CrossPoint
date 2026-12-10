# Research — choosing the sharp viewer upscale by content and streaming larger images

> **Created:** 2026-12-06 · **Parent:** [idea 14](../ideas/14_viewer_smart_filter_bw_lowres.md#n-by-content-not-by-scale-2026-11-20-16301652-0300) · **Status:** local and industry recon, preliminary GEB measurements · **Outbound:** blind comparison on the owner's book after the prototype passes its reference checks

## What the viewer has to reproduce

The owner preferred bilinear for the hatched arches (`i_088`) and N for the text sheet (`i_056`) and diagram with small text (`i_078`). N had already been accepted for `i_016` and `i_001`. The two large positive cases cannot use today's N path because the whole-source cap is 8192 pixels. The scale limits and the background classifier address different decisions. The bug 18 JPEG filter stays responsible for removing bright noise. A separate content decision would choose the scaler. [Owner comparisons](../ideas/14_viewer_smart_filter_bw_lowres.md#n-by-content-not-by-scale-2026-11-20-16301652-0300)

## Existing implementation

- `SharpUpscale.h` holds the exact fixed-point horizontal and vertical bicubic passes, the three blur passes and the unsharp step. Its output API already walks rows. The remaining whole-source access is in `hRow`, which reads `src_ + sy * sw_`. The 5-row horizontal ring and 10-row bicubic ring have different lifetimes. An adapter that merely waits for a complete output row before producing any intermediate row can evict source rows during initial look-ahead.
- The viewer already streams a finished 2-bit pixel cache to SD. Keep its cache publication and failure fallback. A two-pass path can count/classify before choosing a cutoff, then apply the cutoff as each source row enters the horizontal pass. Producer → horizontal row → vertically resampled row → final sharpened row describes the existing stage order.
- The device JPEG decoder delivers raster-ordered MCU groups, including horizontal chunks of one band. At full scale those bands are at most 16 rows high on the checked decoder cases. The adapter has to honor the stride `iWidth` and use only `iWidthUsed` columns, count every logical row, and retain errors when a callback ends a decode early. The current Windows JPEG shim provides one complete row at a time. It cannot certify MCU stitching or progressive-JPEG behavior. [JPEG reader](../firmware/lib/Epub/Epub/converters/JpegToFramebufferConverter.cpp) · [Simulator JPEG shim](../simulator/src/JPEGDEC.h)
- The PNG callback is already scanline-based. A 1-bit PNG can intentionally skip histogram collection when no source copy is requested. Preserve that existing decision until the row-stream API explicitly distinguishes a required source from an optional histogram. BMP can use logical rows from `Bitmap::readRowGray`, with reverse physical seeks for a bottom-up BMP unless its adapter handles the row order separately. [PNG reader](../firmware/lib/Epub/Epub/converters/PngToFramebufferConverter.cpp) · [Bitmap](../firmware/lib/GfxRenderer/Bitmap.cpp)

## Working memory calculation

| Target | Source | Automatic orientation and target | Current N working buffers | JPEG slab | Sum before codec and reserve |
|---|---:|---|---:|---:|---:|
| Text sheet `i_056` | 331 × 483 | portrait, 480 × 700 | 29,280 + 600 B | 5,296 B | 35,176 B |
| Layers `i_078` | 241 × 232 | landscape, 498 × 480 | 30,378 + 623 B | 3,856 B | 34,857 B |

This uses 61 bytes per output column for the exact existing N stage, one gray row and one packed display row. The LUT is another 256 bytes. The local decoder minimums are 36 KiB for JPEG and 60 KiB for PNG. These are estimates to check against peak allocation and contiguous blocks when the reader still holds its open EPUB. For comparison, creating a grayscale SD scratch file would allow the decoder to finish before N runs, at the price of writing and rereading 159,873 or 55,912 additional bytes respectively. The straight row path fits the project's current direction and avoids those writes. Keep the SD-pull approach as a reference prototype for checking the ordering.

## Content measurement

Docstrum and stroke-width work give two reasons to look for repeated groups of similarly sized marks with nearby baselines and similar stroke widths. Both use more than the overall fraction of light and dark pixels. Leptonica's page segmentation also uses spatial structure to distinguish text from halftones, with assumptions about input density. These support testing low-cost component geometry and local parallel texture. They do not establish a threshold for the KCCP book corpus. [O’Gorman, 1993](https://oamonitor.ireland.openaire.eu/national/search/publication?pid=10.1109%2F34.244677) · [Epshtein et al., CVPR 2010](https://iacl.ece.jhu.edu/proceedings/cvpr2010/papers/1509.pdf) · [Leptonica page segmentation source](https://github.com/DanBloomberg/leptonica/blob/master/src/pageseg.c)

First probe on the recovered EPUB, using full-size Pillow grayscale pixels before cleanup. Eight-neighbor components of at least three pixels below gray 96. Count compact boxes whose dimensions lie between 3 pixels and one-fifth of their image axis and whose width/height is 0.18–5. An alignment group contains at least three compact boxes with bottoms or right edges in the same 2-pixel bucket. This is a raw alignment count, without a neighbor-distance test.

| Image | Compact boxes | Row-aligned | Column-aligned | Larger share |
|---|---:|---:|---:|---:|
| `i_056`, text | 718 | 607 | 658 | 91.6% |
| `i_078`, diagram | 99 | 88 | 41 | 88.9% |
| `i_088`, hatching | 194 | 91 | 96 | 49.5% |
| `i_016`, accepted formula | 11 | 3 | 4 | 36.4% |
| `i_001`, accepted short text | 0 | 0 | 0 | 0% |
| `i_021`, dense drawing | 17 | 0 | 3 | 17.6% |
| `i_140`, photo | 24 | 0 | 4 | 16.7% |
| `i_144`, halftone | 47 | 14 | 3 | 29.8% |

The proposed cutoff 80% with at least 12 boxes selects 31 of 109 images classified as line art in the full-size census. It separates the three large known preferences and misses both previously approved small examples. It is an experiment threshold. The next comparison needs size-consistent *local* runs, ink coverage and a separate compact-text case. Keep a second book or edition aside as a whole; rotations and recompressions of one source belong to the same group. [Group-wise validation](https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data)

The thumbnail inspection caught a specific false positive, the dot pattern `i_087`. Try it as a texture control
before choosing a mode. `i_022` and `i_136` are mixed illustrations with labels or digits, so their best visual
treatment is open. The 38 private thumbnails and raw metrics are
`.tmp/upscale_stream_proto/content_triage.webp` and `.tmp/kccp114_content_metrics.log`.

## Prototype exit tests

1. Reproduce the current exact N output for tiny inputs, zero pixel differences against the same source, scaling size, tone curve and Bayer offsets. Preserve the accepted formula fixtures.
2. Prototype ordered source rows and the exact fixed-point cores first. Exercise MCU groups in more than one horizontal chunk, noncontiguous stride, partial right/bottom blocks, premature end, repeated output rows and both orientations. A native decoder check is necessary before calling the JPEG adapter verified.
3. Use `i_056` and `i_078` as positive visible samples and `i_088` as the hatching control. Keep `i_140` and `i_144` as controls for background classification. Include ambiguous diagrams and captions from the corpus. Compare renderers at matched geometry, with blind A/B or a draw.
4. Record stage peak memory, the decoder's largest contiguous requirement, read/write traffic and time against the established viewer. For allocation or decode failure, no partial cache should be published and the existing scaler should still render the image.

These are prototype criteria. The current firmware still contains the original N input cap and scale rule.

## Host result for ordered source rows

The scratch implementation feeds each source row into the 5-row horizontal ring, produces each ready vertical
bicubic row, and immediately drains eligible final rows before the next vertical row can evict data. It retains
the current 10 bicubic rows, three 7-row vertical-pass rings and two scratch rows. A caller supplies one output
row. The scratch comparator keeps full images as its reference and comparison data.

The host run in `.tmp/upscale_stream_proto/probe.log` matched all five GEB fixtures, six boundary sizes and 100
deterministic generated size pairs byte for byte. The two large accepted samples matched all 336,000 and 239,040
output bytes. The harness rejected a missing initial row, left partial input incomplete, rejected an extra row
and stopped when the output callback refused a row. This establishes parity for the fixtures at the row interface.
The decoder adapters and X4 Pro operating memory still need verification.

The final instrumented run counted 7,015 input rows and 10,616 output rows, zero horizontal misses and zero
recalculations of already-built vertical rows. It verified sticky refusal at the first output and a refusal after
one accepted output. The recovered EPUB regenerates the same raw fixture hashes. [Host run](../testcases/reports/2026-12-06_upscale_stream_prototype.md)

## Local alignment and transfer

A two-row span scan reproduced full-frame component bounds and areas for 12 GEB controls. Observed live roots peaked
at 139 in the 174-image GEB set and at 240 for a 480 × 800 checkerboard. Require neighboring components of similar
height within each baseline group before counting it. This lowers the dot pattern `i_087` from the coarse positive
set to a score of 0.182. The two large accepted sharp examples scored 0.602 and 0.838, while `i_088` scored 0.046.

An experimental threshold of 0.55 with at least 12 compact components selects 33 of 109 line-art images. The three
large reference choices stayed the same across the measured ink thresholds and rotations. The two small accepted
examples still need the existing path. On the fixed 16-picture sample from the two other books, no image met the
threshold. The result supports a narrow text cue, with sparse drawing coverage open. Seven blind pairs are prepared
for review. [Content probe](../testcases/reports/2026-12-06_upscale_content_probe.md)

## Sparse engineering sheets, 2026-12-10

The two `58391-01` and `58391-03` sheets from the [content probe](../testcases/reports/2026-12-06_upscale_content_probe.md) received a positive N preference in [homework 10](../homeworks/10_DONE_sparse_diagram_upscale.md). The component-aligning cue stays below its threshold on both. Straight runs are established features for technical drawings. Orthogonal structuring elements extract straight marks in [OpenCV's example](https://docs.opencv.org/3.4.20/dd/dd7/tutorial_morph_lines_detection.html). Run-length line and arc detection works from equivalent foreground spans in [Keysers and Breuel](https://www.dfki.de/fileadmin/user_upload/import/2005_KeysersBreuelOptLineArcDetec.pdf#page=1). The KCCP cue only counts long horizontal and vertical runs of ink. No vectorization is needed for the scaling choice.

Measured with `.tmp/upscale_stream_proto/measure_diagram_ink.py`: the positive sheets have 3.54% and 5.39% dark pixels and 298 and 312 compact components. At a minimum run length of one twenty-fourth of the shorter axis, their weaker axis carries 4.8% and 8.7% of the ink. The proposed branch requires at most 10% ink, one compact component per 1,024 image pixels, and at least 4% of the ink in qualifying runs along each axis. A dot grid with no such runs stays outside. The six other engineering-book samples contributed four additional candidates. None of the eight Dürer-book controls qualified. The 16 GEB candidates are text, line diagrams, notation or glyphs on contact-sheet inspection. These counts come from the offline corpus and do not establish device latency.

## Native JPEG band prototype

The portable build of the installed JPEGDEC supplies two chunks per 16-row band for `i_056`, and one for the shorter
`i_078` width. The band-fed stream matched a full reference frame on both, the small `i_016` and two generated
odd baseline images. The 4:4:4 fixture had 8-row bands and the 4:2:0 fixture had 16-row split bands. On a refusal
after one output row the library returned success, so the future firmware path must check the sticky error and both
row counts before cache publication. Progressive JPEG remains the ordinary path. [Native band run](../testcases/reports/2026-12-06_upscale_jpeg_bands.md)

The native PNGdec host probe also matched the row-fed N output against the pointer oracle on its actual emitted
grays. One compressed form of an 8-bit PNG returned 74 differing grays against Pillow despite reporting success.
Recompressing identical filtered rows removed the difference. This is tracked as a portable decoder defect.
[Bug 19](../bugs/19_pngdec_portable_gray_divergence.md)

The BMP host objects emitted identical logical rows for top-down and bottom-up 8-bit fixtures, and exact palette
grays for a 2-bit sample. The truncated bottom-up fixture stopped on its first logical row. All complete BMP and
PNG fixtures matched the pointer N on the grays emitted by their decoder. [PNG and BMP run](../testcases/reports/2026-12-06_upscale_png_bmp_rows.md)
