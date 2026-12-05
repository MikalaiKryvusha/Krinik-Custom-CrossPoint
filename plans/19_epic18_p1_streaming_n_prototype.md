# Plan 19 — epic 18, phase 1: a row-fed N prototype

> **Created:** 2026-12-06 · **Parent:** [epic 18](18_EPIC_viewer_content_upscaling.md) → Ф1 · **Status:** planned · **Outbound:** —

## Goal vector

Show that the viewer can process a stream of source grays with the exact existing bicubic and unsharp arithmetic before changing any firmware decoder. Record the row ranges and memory necessary for the host prototype.

## Acceptance

- Compare the raw grayscale output of the current pointer-based `Upscaler` with that of the prototype on the same fixtures, including odd dimensions, an input with fewer rows than the blur radius, near-1× scaling and the two large sample sizes. The count of differing bytes is zero.
- Count accepted source rows, emitted output rows and ring misses. A complete image consumes and emits exactly the declared dimensions with no misses. A missing, extra or non-contiguous source row fails the run.
- Report the number and width of all retained row buffers and keep the prototype under ignored scratch. No decoder or production source behavior changes in this phase.

## Steps

Meta-plan anchor: **«Ф1 — прототип подачи строк»**.

- [ ] Snapshot the current `SharpUpscale.h`; prepare a standalone host harness using deterministic gray patterns and the recovered examples.
- [ ] Factor stage entry points in a scratch copy. Publish each horizontally resampled row, then ready vertical rows, then each ready final row before a newer vertical row evicts data still needed by the blur.
- [ ] Compare both output modes and exercise input rejection. Log the first mismatch or missed row and debug ordering before changing math or buffer limits.
- [ ] Record the result in the [research note](../researches/2026-12-06_idea14_streaming_upscale.md). The next phase uses the resulting scheduler boundaries and the measured content cues.

**Risk:** baseline output revisits earlier source rows via its pointer. A matching image in one size does not prove stream correctness at another resize ratio. Use explicit coverage for the dependency boundaries and reference fixtures before choosing the decoder interface.
