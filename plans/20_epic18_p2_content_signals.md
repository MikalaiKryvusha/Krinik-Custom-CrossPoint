# Plan 20 — epic 18, phase 2: measure content signals

> **Created:** 2026-12-06 · **Parent:** [epic 18](18_EPIC_viewer_content_upscaling.md) → Ф2 · **Status:** measurement in progress · **Outbound:** evidence for blind comparisons

## Goal vector

Identify a lightweight positive signal for text and labels in the viewer. Retain the owner's accepted small-image examples and surface ambiguous drawings for comparative observation.

## Acceptance

- Recompute the exploratory component measurements from bounded row-wise labeling. Compare component bounds and areas against a full-image host reference before interpreting any classification result.
- Include the owner's positive and negative samples and the dot false positive `i_087`. Report the feature values, selected and rejected examples and remaining ambiguous cases. Existing small N examples are independent controls.
- Record peak live active spans and regions in the row-wise experiment. Keep thresholds provisional until the reference and held-out comparisons are complete.

## Steps

Meta-plan anchor: **«Ф2 — признак содержания»**.

- [ ] Implement a host row-wise connected component probe and compare it with the original full-image measurement. Include odd edges, very dense rows and disconnected islands.
- [ ] Measure local alignment and size diversity on the owner's examples, faint drawings, dot patterns and prior photo controls. Record actual sample labels and uncertainty.
- [ ] Prepare same-size comparison inputs for clear and mixed images. Keep viewing evidence private and record the next decision in the [research note](../researches/2026-12-06_idea14_streaming_upscale.md).

**Risk:** density and regular spacing alone can mistake halftone or stipple for text. The owner's line-art background preference and the N-mode decision are independent.
