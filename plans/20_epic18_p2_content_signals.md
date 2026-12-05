# Plan 20 — epic 18, phase 2: measure content signals

> **Created:** 2026-12-06 · **Parent:** [epic 18](18_EPIC_viewer_content_upscaling.md) → Ф2 · **Status:** measurement complete, product choice still open · **Outbound:** evidence for blind comparisons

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

**Risk:** density and regular spacing alone can mistake halftone or stipple for text. The owner's line-art background preference and the N-mode decision are independent.
