# Plan 20 — epic 18, phase 2: measure content signals

> **Created:** 2026-12-06 · **Parent:** [epic 18](18_EPIC_viewer_content_upscaling.md) → Ф2 · **Status:** both simulator profiles passed the content selector on 2026-12-10, including both approved sparse sheets · **Outbound:** physical memory and latency observations in phase 4

## Goal vector

Identify a lightweight positive signal for text and labels in the viewer. Retain the owner's accepted small-image examples and surface ambiguous drawings for comparative observation.

## Acceptance

- Recompute the exploratory component measurements from bounded row-wise labeling. Compare component bounds and areas against a full-image host reference before interpreting any classification result.
- Include the owner's positive and negative samples and the dot false positive `i_087`. Report the feature values, selected and rejected examples and remaining ambiguous cases. Existing small N examples are independent controls.
- Record peak live active spans and regions in the row-wise experiment. Keep thresholds provisional until the reference and held-out comparisons are complete.

## Steps

Meta-plan anchor: **«Ф2 — признак содержания»**.

- [x] Implemented and compared a host row-wise component probe with the full-image oracle, including odd edges and dense rows.
- [x] Measured local alignment and size diversity. The exact-alignment texture counterexample still triggers the cue, and the sparse plates remain below the sample threshold.
- [x] Prepared same-size blind comparisons and recorded the open decision in the [research note](../researches/2026-12-06_idea14_streaming_upscale.md). See the [run report](../testcases/reports/2026-12-06_upscale_content_probe.md).

## Owner comparison, 2026-12-10

`[OWNER]` 2026-12-10 18:21 +03:00 · chat: «во всех картинках, что ты открыл, правильный вариант - правый» · «1 схема, 2 схема, 3 рисунок».

This refers to the three GEB comparisons shown in this order. The right-hand mode comes from the key in `.tmp/upscale_stream_proto/ab/key.txt`.

| Shown | Source | Owner's classification | Preferred mode |
|---|---|---|---|
| 1 | `i_022`, tree scheme with small labels | Scheme | N |
| 2 | `i_078`, layers scheme | Scheme | N |
| 3 | `i_088`, hatched arches | Drawing | Ordinary |

Use `i_022` as an additional positive control for the content selector. Retain the prior text-sheet control `i_056` and the small formula controls. The three pairs did not include sparse engineering sheets.

Recomputed from `content_probe.csv` after the comparison: `i_022` scores 62/73 = 0.849 and `i_078` scores 83/99 = 0.838. Both qualify at the experimental 0.55 threshold. `i_088` scores 9/194 = 0.046 and stays on ordinary scaling. The existing text-sheet control `i_056` also qualifies (432/718 = 0.602). These scores check the candidate on the four known examples. The regular dot grid and sparse sheets remain controls before the selector is enabled in firmware.

## 1.1.4 selector integration

Meta-plan anchor: **«Ф2 — признак содержания»**. The production selector assesses source pixels for every eligible picture. The named source images are regression samples.

- [x] Check whether requiring one dominant alignment direction rejects dot grids and preserves the four confirmed large examples, including rotations. The measured candidate keeps all 33 GEB selections, matches the four confirmed modes in 16 rotations, and rejects the uniform and varied dot grids. Rendered sparse-label comparisons in `.tmp/upscale_stream_proto/ab`; both examples still score below the threshold.
- [x] Add a bounded scan to the full-screen viewer on `trial/kccp-114-cp210rc`, retaining N for the accepted small examples and using the content cue on enlarged line art. An incomplete analysis takes the retryable scratch path. The viewer cache key carries the selector revision.
- [x] Verify the production result on JPEG, PNG and BMP, including enlargement below ×2, a ×1 control, drawings, dots, photos, setting off, and a resource refusal. Independent review, the host cases and both simulator profiles passed. [Run report](../testcases/reports/2026-12-10_kccp114_viewer_selector.md)
- [ ] Continue with the release regression and X4 Pro memory and latency observations in phase 4.

INTENT: the rebased viewer still selects N by the original width and source-pixel limits; confirmed examples require content-based selection for larger source images; epic 18 specifies N for enlarged text-bearing diagrams, ordinary rendering for the hatched drawing, and an ordinary retryable fallback when resources fail.

FORK: run content analysis on the existing gray row interface | combine spatial analysis with the decoder histogram · price of error: memory and opening latency on X4 Pro, risk to inline EPUB rendering · consulted: decoder interfaces, [row and memory research](../researches/2026-12-06_idea14_streaming_upscale.md), and the native JPEG/PNG/BMP fixtures. Gate the additional read with the existing line-art histogram and keep it confined to enlarged viewer pictures. Measure before adopting device latency and memory claims.

First host pass: the synthetic U-shaped glyph rows selected N before rotation and failed the 90° control. A single bottom-edge bucket changes to the opposite edge under some rotations. Compare both component edges and both bucket phases against the same fixture and the confirmed image corpus before rerunning the production test.

The revised probe checks either edge and both bucket phases, and uses reciprocal compact aspect bounds. Its independent census selects 36 of 174 GEB images, retaining the original 33 with additions of two labelled diagrams and one annotated musical score. The GEB controls, synthetic glyphs and both dot grids keep their intended decisions. Independent source review confirmed the cache handling and new rotation controls. The Windows simulator's JPEG shim reports baseline for all JPEGs, so a progressive fixture needs a native-decoder observation or a separate harness.

Format replay selected N for all three encodings of `i_078`. The old float fit truncated an exact 480-pixel edge to 479 for JPEG and PNG. BMP's existing integer fit emitted 480. For the shared N output use BMP's integer fit on all three formats and retain the established fit for ordinary JPEG/PNG rendering. Replay the parity comparison on `i_078` and the old formula control.

`[OWNER]` 2026-12-10 18:49 +03:00 · [homework 10](../homeworks/10_DONE_sparse_diagram_upscale.md): `58391-01`, «справа лучше» (B = N); `58391-03`, «слева лучше» (A = N). Both are positive sparse-diagram controls. The label alignment alone still selects ordinary for both. Find an additional bounded pixel cue and verify these examples along with the ordinary hatching and dot controls before closing the selector.

**Risk:** density and regular spacing alone can mistake halftone or stipple for text. The owner's line-art background preference and the N-mode decision are independent.
