# Test run report — row-fed N host prototype

**Created:** 2026-12-06 · **Run by:** Codex · **Version/build:** scratch prototype beside the current `SharpUpscale.h`

## 1. Work

Verify [epic 18 phase 1](../../plans/19_DONE_epic18_p1_streaming_n_prototype.md) with the same bicubic and unsharp arithmetic driven by ordered source rows. The comparison stops at the raw gray row interface.

## 2. Contour

UCRT64 g++ 16.2.0 on Windows. The oracle includes the primary firmware header. The experimental copy has a separate C++ namespace and consumes one source row per call. The five .gray fixtures each match a fresh Pillow grayscale decode of their matching member of the recovered EPUB, checked byte for byte and by SHA-256. The comparison harness holds reference and result arrays.

## 3. Runs

- 2026-12-06 01:30–01:34 +03:00: `g++ -std=c++20 -O2 -Wall -Wextra -pedantic .tmp/upscale_stream_proto/probe.cpp -o .tmp/upscale_stream_proto/probe.exe`, then `.tmp/upscale_stream_proto/probe.exe .tmp/upscale_stream_proto`. The final run exited 0.
- 2026-12-06 01:34 +03:00: independently unpacked the five source pictures and compared their full grayscale byte arrays with the test fixtures. Each matched.

## 4. Checks

- Hygiene: independent review verified that the two paths instantiate separate implementations. Added explicit row and reuse counters, exact fixture length verification and a sticky callback failure check based on the review.
- Functional run: fed gray rows in order and compared each resulting raw output row with the original pointer-based result. Read the mismatch count, row totals and refusal results.

| Case | Status | Observation |
|---|---|---|
| Five GEB pictures | pass | Exact output parity for all five. `i_056` and `i_078` produced 336,000 and 239,040 matching bytes. |
| Six edge sizes and 100 generated size pairs | pass | Exact output parity including 1 × 1, near-1× scale and a short input enlarged to 480 × 800. |
| Row boundaries | pass | 7015 input rows and 10616 output rows, zero missed H rows and zero repeated U computations. |
| Incorrect input and sink refusal | pass | Out-of-order and extra rows rejected, partial input incomplete, refusal on the first or second output row stays incomplete. |

## 5. Found

- The tested scheduler uses the existing 5 H rows, 10 U rows, three sets of 7 blur rows and two scratch rows. Coefficient and index arrays add 23 bytes per output column. The stream variant also has one caller-owned output row.
- Real pinned decoder callbacks, device heap and failure during file publication are different verification surfaces. The host prototype does not exercise them.

## 6. Traces

`.tmp/upscale_stream_proto/` holds both-source comparator logic, gray fixtures and `probe.log`. [Research](../../researches/2026-12-06_idea14_streaming_upscale.md) records the source IDs and measured dimensions.

## 7. Verdict

**pass** for phase 1 at the host gray-row interface.
