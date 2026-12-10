`[OWNER] 2026-11-20 17:33 +03:00 · chat:` «я открыл рисунок 15, он весь грязный...» · «почему не сработало?»

`[OWNER] 2026-11-20 17:34 +03:00 · chat:` «от рисунка 17 отобрава подпись....» · «пиздец» · «нахуй» · «чиним две недели это»

`[OWNER] 2026-11-20 17:35 +03:00 · chat:` «и хуй починили»

`[OWNER] 2026-11-20 17:36 +03:00 · chat:` «отвратительная работа. Клод» · «рисунка 18 тоде подпись оторвана отрисунка.... если
подпись длянная, нужно хотя бы две строки её помещать на страницу с картинкой, а осальное переносить на следующие
страницы»

# Bug 18 — on the owner's reader (1.1.4-debug3) the captions of figures 17 and 18 are torn from their pictures, and figure 15 is dirty

**Status:** 🔴 OPEN · **Severity:** S1 (the owner's trust: «чиним две недели это» · «отвратительная работа») ·
**Version/build:** `cp-2.0.0-kccp-1.1.4-debug3` (firmware `fc97043d`) on his X4 Pro, his GEB copy, his settings ·
**When/context:** 2026-11-20 17:33–17:36 +03:00, minutes after debug3 reached his card · **Fixing:** next firmware session following the 2026-12-06 handoff

## Goal vector

**Achieve.** In GEB on the owner's reader every figure stands on the same page as at least the first two lines of its
caption, and a black-and-white figure (15, 17) opens in the viewer clean.

**Acceptance.**
- C1. The owner's rule: WHEN a caption does not fit on the picture's page whole, the reader SHALL put at least its first
  two lines on that page and carry the rest to the next page(s). Source: the owner 17:36 above. Check: the simulator on
  his settings and his book, the pages of figures 17 and 18 (`CROSSPOINT_SIM_SCREEN_TEXT=1`): «Рис. 17» on the same
  page as the picture.
- C2. Figure 15 (`i_019`) and figure 17 (`i_021`) open in the viewer with `Line art` in the log.

## Forensics (2026-11-20 17:33–17:38 +03:00)

1. **Figure 15 dirty — the detector refused it.** `i_019.jpg` 220×40: middle grays 8.9 %, white 47.1 %, black 44.0 %; the
   line-art rule needs white ≥ 50 % (`lineart::kMinWhitePercent`) → «not line art» → no filter, no N; ×2.2 bilinear
   enlargement shows the JPEG noise. Figure 17 (`i_021.jpg`, 194×320): middle 8.6 %, white 42.1 %, black 49.2 % — the same
   miss. Over the 174 GEB pictures within the area: a rule «white ≥ black» flips only `i_019` and `i_144` (figure 117, a
   halftone townscape — not line art) and still misses `i_021` → rejected.
2. **The captions — the book on his card has no binding.** His GEB marks a figure as `<div class="image"><img/></div>`
   followed by a plain `<p><em>Рис. 17. …</em></p>`: nothing ties the two. The Krinik EPUB Linter output of 2026-11-18
   (`.tmp/kel_out3/…epub`, 153 captions bound) wraps them in `<div class="krinik-figure" style="break-inside:avoid">` —
   figures 15 and 17 included — but that book was NEVER copied to his card (STATUS: «not copied yet» since 2026-11-18).
3. **The run, 2026-11-20 17:35–17:40 +03:00** — firmware `fc97043d` (debug3) on the simulator, his settings, chapter III
   (spine 11) pages 0–59, `CARD=.tmp/b18_geb_<orig|kel> CROSSPOINT_SIM_SCREEN_TEXT=1 SIM_TIMEOUT=140 sh tools/sim_pages.sh
   b18_<orig|kel> 11 60`, runs parked in `.tmp/b18_runs/`:
   - his book (`orig`): figure 17 at the bottom of page 29, «Рис. 17. …» at the top of page 30 — **reproduced**;
   - the linter's book (`kel`): page 29 ends after the text, figure 17 and its caption together on page 30; figure 18 on page
     35 shrunk, its caption's first four lines under it, the rest carried to page 36 — the keep-together group works on the
     bound book; how small the picture gets is his eye's.

   **H1 confirmed by the run; H2 partly:** the bound book keeps the captions; a long caption shrinks the picture and carries
   the rest — close to C1, the shrink not yet shown to him.

## Root cause / Hypotheses

- H1 (confirmed by reading): the fixed book was not delivered — the process leak (a «to the card» item left in STATUS).
- H2 (to verify by the run): with the bound book the firmware's keep-together group (epic 07 Ф1) keeps the picture and the
  caption; a LONG caption that cannot fit with its picture is handled by shrinking the picture (floor viewport/4) — not by
  the owner's rule C1 (two lines with the picture, the rest carried).
- H3 (measured): the detector's white ≥ 50 % misses dark-heavy black-and-white drawings.

**Detector candidate, 2026-12-06.** The current rule accepts fewer than 20% middle grays and at least 50% white.
Also accepting fewer than 10% middle grays with at least 40% white changed only `i_019.jpg` and `i_021.jpg` among
the 174 source images within 480 × 800 pixels of area. `i_144.jpg` kept its previous verdict. This counts full-size
Pillow grayscale pixels with the firmware's threshold boundaries; the simulator decoder still needs verification.
Review found crafted low-bit PNG and high-contrast histogram cases that this first candidate would whiten. The
narrower candidate is JPEG-only and also requires at least 35% near-white pixels (248–255). Its full-size census
again changes only the two targets. The classifier still uses the histogram as an estimate of image content.

**INTENT:** Debug3 rejects the two dark drawings when white covers less than 50%. C2 requires the viewer to clean
figures 15 and 17. Idea 14 keeps photos out of the filter. Add the measured narrow rule and bump the image cache version.

## Fix plan

The 2026-12-05 cleanup moved the workspace `.tmp` to the Windows Recycle Bin. On 2026-12-06 both simulator cards
(`.tmp/b18_geb_orig`, `.tmp/b18_geb_kel`) and `.tmp/kel_out3/` were copied back from that entry. All 21 file hashes
matched the source before the replay. The two settings files have the same hash. The original book's SHA-256 begins
`1fa7c1ca`, as on the owner's card, and the bound book's begins `af8ec1f5`.

1. The run on both books: reproduce the torn caption on the original book; observe the bound book.
2. C1 in the firmware's figure group: a caption longer than what fits keeps ≥ 2 lines with the picture (independent
   review before the build).
3. The detector: a rule that accepts `i_019`, `i_021` and still refuses photos — measured over all GEB pictures, the
   flipped pictures shown to the owner.
4. The bound book + the new image to his card, both in one go. If replacing the EPUB under its existing path,
   verify that the book's section layout regenerates while preserving progress. The filter version changes cached
   pixels in the viewer and on book pages. The EPUB section layout cache uses a separate path-based key.

### Replay checklist

`[OWNER]` 2026-12-06 00:19 +03:00 · chat (keyboard layout decoded): «на рисунке 17 баг воспроизвелся».

- [x] Original book, chapter III, spine 11: figure 15 and its caption are on page 23. Figure 17 is on page 29 and its caption on page 30. Figure 18 is on page 35 and its caption starts on page 36.
- [x] Linter book, same firmware and settings: figure 17 and its two caption lines are on page 30. Figure 18 and its first five caption lines are on page 35, with the caption continuing on page 36. The parser shrank the image from 400 to 236 px in this run.
- [x] Opened figures 15 and 17 from the original EPUB in the full-screen viewer. Both JPEG histograms ran at 1/1 after the image tap. Neither log contains a `Line art` decision. The WebP shots show gray stippling around the ink.

See the [2026-12-06 replay](../testcases/reports/2026-12-06_bug18_replay.md). The caption minimum holds in the linter
copy for this case on the recovered settings. The original book still reproduces both separations.

### Detector candidate checklist

- [x] Exercised the two target histograms, a halftone and the review's low-bit PNG and high-contrast cases. All nine filter tests pass. Removing the new branch fails both drawing expectations.
- [x] Tapped figures 15 and 17 on copies of the debug3 cards with their old caches. The page and the viewer both applied cut 160 on the same images, and the new cache keys were exercised.
- [x] Repeated the viewer controls on Turing's photo and the halftone `i_144`. Viewer BMP bytes and WebP pixels were identical to debug3.

See the [detector run](../testcases/reports/2026-12-06_bug18_filter.md). The full Windows host run exposed an existing
BMP compile failure and a cached test executable from the parked BMP branch. Device delivery remains open.

2026-12-09 18:18 +03:00: the detector reached the owner's card in `cp-2.0.0-kccp-1.1.4-debug4.bin` (firmware `9cbf7708`); figures 15 and 17
matched the 2026-12-06 frames pixel for pixel on the simulator ([debug4 smoke](../testcases/reports/2026-12-09_kccp114_debug4_smoke.md)).
Not verified on the reader. The caption half still needs the repaired EPUB on the card; it was not copied.

## RC1 — figure 39 on December 10

`[OWNER]` 2026-12-10 23:56 +03:00 · «рис 39 - оторвана от рисунка подпись. Ты мне книжку не заменил на новую».

The earlier delivery manifest records the repaired EPUB on the reader under a separate name ending in ` (исправленная вёрстка).epub`. The original entry was never replaced. Its recorded sibling matches local SHA-256 `af8ec1f52f1ec7f9fbf8c53e48e272fbb821bddd81771f41c66f1259b3880f2e`. The original fixture hashes to `1fa7c1ca599946572c0c025a99c6d577f2ae79cc9e04345e37b87b3185594e23`. The report about the book not having been copied above describes the earlier debug4 date.

Functional run: opened each book on the ordinary RC1 simulator with the same recovered reader settings and paged through spine 19. In the original EPUB figure 39 (the Rosetta Stone, `i_055.jpg`) fills page 53 and its caption starts on page 54. In the repaired EPUB the picture and both caption lines share page 53. Screenshots: `.tmp/cp210-rebase/rc1-observed-orig-t54thrv2/shots/p052.webp`, `p053.webp`, and `rc1-observed-kel-ml0uyp__/shots/p052.webp`. Figure 40 received a positive owner observation in the full-screen viewer. The owner has not reported the outcome of the separate shade test.

## In-place delivery — 2026-12-11

At 00:02 +03:00 the owner connected the X4 Pro as a USB drive. Its saved book path selected the original filename. The copy at that path still matched the old EPUB. The current progress was spine 19, zero-based page 23, visible-text offset 8,774. The previously delivered sibling had older progress.

The original book, progress, state, recent list, settings and bookmark files were backed up privately. The repaired EPUB replaced the active file at the original path. All 123 derived cache entries moved to a recovery directory on the card, leaving the original progress in place. The progress, bookmarks, settings and active path matched their pre-write hashes. Reading the EPUB back from the final path produced `af8ec1f52f1ec7f9fbf8c53e48e272fbb821bddd81771f41c66f1259b3880f2e`. The card was safely ejected.

The RC1 simulator reopened the old EPUB and the actual replacement read back from the card using copies of the reader settings, its progress and the standard simulator book alias. Both opened at spine 19, page 23, offset 8,774, with identical displayed page text. This verifies the saved reading position on the stand; the next physical opening is not yet observed. Private backup and receipt: `.tmp/rc1-geb-swap-20261211/`.

## Links

- `plans/07_EPIC_figure_caption.md` (epic 07 — figure keep-together); `ideas/14_viewer_smart_filter_bw_lowres.md` (the
  detector); `epub-linter/` (the caption binder); STATUS «not copied yet» line of 2026-11-18.
