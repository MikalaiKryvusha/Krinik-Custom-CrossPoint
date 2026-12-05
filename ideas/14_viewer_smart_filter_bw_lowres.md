`[OWNER] 2026-11-20 14:16 +03:00 · chat:` «и есть баг - вьювер картинок при открытии маленьких картинок из книги - их
масштабирует - и очень много грязи на белом вокруг черных объектов. Я фото сфотографировал со своей читалки.

Нужно разобраться, или изначально картинка такая грязная, или вьювер так делает»

`[OWNER] 2026-11-20 14:18 +03:00 · chat:` «ну да, там есть мусор, она грязная в исходнике» · «для такиех картинок нужен
фильтр»

`[OWNER] 2026-11-20 14:19 +03:00 · chat:` «у которых только ЧБ палитра, и низкое разрешение - их нашим рендером нужно
повышать контрастрность, или как это правильно назвать, ну ты понял» · «это не баг, это импрувмент вьювера картинок» ·
«добавляется интеллектуальный фильтр»

`[OWNER] 2026-11-20 14:20 +03:00 · chat:` (on «всё темнее — чисто чёрным») «но так ты уничтожишь аньтиалиасинг, который
заложен в картинку изначально»

The photo from his reader: `ideas/14_owner_photo_dirty_upscale.jpg` (filed first as `bugs/17_…`, commit `3d2df81`; the
owner reclassified it as an improvement 14:19).

---

# Idea 14 — the picture viewer cleans black-and-white low-resolution pictures with a smart filter

> **Created:** 2026-11-20 (the owner's words and photo above) · **Parent:** — · **Status:** 🔬 cause measured
> 2026-11-20 14:20 +03:00 (the source is dirty, the viewer magnifies the dirt); the filter built `5a9e1624`; N built
> `353cb8b5`; 🔧 merged into 1.1.4 `fc97043d` (debug3, the owner 16:59 «1.1.4») 2026-11-20 17:18 +03:00, image
> `cp-2.0.0-kccp-1.1.4-debug3.bin` (run report `testcases/reports/2026-11-20_kccp114_debug3.md`), the reader not verified;
> next — BMP in the viewer, N by content, N streaming (section «N by content, not by scale») · **Outbound:** the filter's
> look → the owner (mock-ups, taste class)

## Goal vector

**Achieve.** A black-and-white book picture of low resolution (a formula, a diagram, a line drawing) opened in the
viewer shows black on clean white: the faint JPEG noise of the source is gone, the lines stay sharp, and the
anti-aliasing the picture carries on its edges stays (the owner 14:20 — no hard black/white threshold). Photos and
real grayscale pictures look as today.

## Acceptance criteria

1. **WHEN** the viewer opens GEB's `OPS/images/i_016.jpg` (36×91, «12 × 12 = 144»), the background around the digits
   shall carry no gray dots: Scale — share of light-gray (level 2) pixels outside the digits' ink in the viewer's cached
   BMP · Meter — a script over the simulator run's `/.crosspoint/view_*.bmp` · Target — ≤ 1 % (today: to be measured).
2. **WHEN** the viewer opens a photo of the same book (`i_140.jpg`, Turing, 198×247, L), its cached BMP shall equal
   today's (the filter does not fire): Meter — a byte compare of the two caches · Target — identical.
3. The filter's look on the owner's picture is his verdict (mock-ups first; the taste class).

## What was measured (2026-11-20 14:17–14:20 +03:00)

- **The picture.** GEB (the owner's copy `.tmp/geb_in.epub`, the same bytes in the linted copy) `OPS/images/i_016.jpg`:
  JPEG, RGB, 36×91, 3 920 B. Its gray bands (`.tmp/bug17/inspect_source.py`): white 251–255 — 58.4 %, near-white
  240–250 — 15.8 %, light 192–239 — 7.5 %, mid 128–191 — 5.3 %, dark 64–127 — 4.3 %, black 0–63 — 8.6 %. The near-white
  and light bands are JPEG ringing around the digits — invisible on a monitor, visible when the near-white band is
  stretched (`.tmp/bug17/source_x10_stretched.png`). **The source is dirty** (the owner agreed 14:18).
- **The viewer magnifies it** (firmware `wip/kccp-1.1.4`, read, not yet run): `BmpViewerActivity::prepareCache` →
  `fitImage(…, enlarge=true)` scales 36×91 to the screen (×8.8 on 480×800) → `JpegToFramebufferConverter` upscales
  bilinearly, passes every gray through the panel tone curve, then a 4×4 Bayer dither to 4 levels
  (`DitherUtils.h::applyBayerDither4Level`, levels 0/85/170/255). This repo's `panel_curve.txt` maps 240 → 176,
  244 → 181, 248 → 188, 252 → 198: the invisible near-white noise becomes a gray that the dither draws mostly as level 2
  (light gray) — the gray squares on the photo, each JPEG 8×8 block enlarged to ~70 screen px.
- **Open:** the same curve maps 255 → 217, which would dot even pure white at 3/16 of the pixels — yet the photo's
  background far from the digits looks clean. Either the curve on his card differs from this repo's file, or the
  absolute-gray level 2 is lighter on the panel than assumed. Settled by the stand run below and the card's
  `panel_curve.txt` when the reader is on the wire — not by reasoning.

## The owner's darkness-weight rule — the first mock-up (2026-11-20 14:22–14:23 +03:00)

`[OWNER] 2026-11-20 14:22 +03:00 · chat:` «наверное, нужен такой алгоритм, который считает "весс" темноты на картинке, и
диапазон ниже 80% от этого веса - рисуется белам» · «можешь набрасать такой алгоритм тут локально и эту картинку
прогдать?» · «открыть мне обработанный вариант в вс коде» · «я примерно тебе сказал» · «вероятно. я говорю некорректно»

Read as `[AI]`: every pixel weighs its darkness (255 − gray); walking the levels from black to white, the levels that hold
the first P % of the picture's darkness stay as they are, every lighter level becomes white. The mock-up
`.tmp/bug17/mock_viewer.py` copies the viewer's path of `wip/kccp-1.1.4` (fit + bilinear + `panel_curve.txt` + 4×4 Bayer to
4 levels) and renders «today» and P = 80 / 90 / 95 % for GEB `i_016.jpg` and the photo `i_140.jpg` (Turing):
`.tmp/bug17/idea14_darkness_weight_mock.webp` (lossless, opened in VS Code 14:23). The «today» column reproduces the gray
squares of the owner's photo.

| P | formula `i_016` (cut, look) | photo `i_140` (cut, look) |
|---|---|---|
| 80 % | lighter than 155 → white; background clean, digit edges ragged | lighter than 153 → white; posterized, ruined |
| 90 % | lighter than 203 → white; background clean, edges smooth — `[AI]` the best | lighter than 192 → white; face burnt out |
| 95 % | lighter than 239 → white; dirt halos stay near the digits | lighter than 225 → white; background torn |

So the rule cleans line art and needs a DETECTOR that keeps photos out (the «smart» part). Still seen in every column: the
white inside the picture's frame carries faint dots — this repo's curve maps 255 → 217 (the open question above).

## The smart filter — the second mock-up (2026-11-20 14:25–14:26 +03:00)

`[OWNER] 2026-11-20 14:23 +03:00 · chat:` «и такие алгоритмы уже формально существуют и описаны» →
`researches/2026-11-20_line_art_cleanup_algorithms.md` (white point / contrast stretch; background-only cleaning;
line-art vs photo by the histogram's two ends plus a second feature).
`[OWNER] 2026-11-20 14:25 +03:00 · chat:` «вес 90% вроде хорошо сработал, но, фото, конечно же, не нужно гонять таким
алгоритмом. Алгоритм сам должен понимать, фото нужно гонять алгоритмом, или нет»

- **The detector** `[AI]` (`.tmp/bug17/detector_scan.py` over all 180 GEB pictures, table `.tmp/bug17/detector_scan.txt`):
  line art = middle grays (96..223) < 20 % AND white (≥ 224) ≥ 50 %. 113 of 180 pass. The middle share alone let in dark
  pictures (the cover, Bach `i_003`, the painting `i_004`, the film stills `i_100`, dark Escher patterns) — the white
  background feature removes them all; conservative misses: the bold blob text `i_019`, the pattern `i_021`, PNG with
  alpha `i_091` (needs its own handling), notes `i_052`/`i_053` (middle 20–24 %).
- **The mock-up** `.tmp/bug17/idea14_smart_filter_mock.webp` (opened in VS Code 14:26): detector + darkness weight 90 % on
  `i_016` (cut 203), `i_078` (181), `i_088` (178) — cleaned; `i_177` Babbage engraving, `i_140` Turing, `i_003` Bach —
  detected as photos, untouched (identical frames).
- **Still in every frame:** faint dots on the white inside the picture's frame — this repo's curve maps 255 → 217. Option
  `[AI]`: what the filter turned white is drawn pure white past the curve. Open until the card's curve is read.

## The setting (2026-11-20 14:27 +03:00)

`[OWNER] 2026-11-20 14:27 +03:00 · chat:` «Будет опцией в настройках, чекбокс» · «Что-то типа
Чистить фон чертежей»

- The filter is a checkbox in Settings; its label — «Чистить фон чертежей» (the owner's words, «что-то типа»).
- The place: «Настройки → Чтение» — `[OWNER] 2026-11-20 14:28 +03:00 · chat:` «нет, это идет опцией по читалке» · «а не по
  экрану» (on the agent's proposal «Экран → Калибровка экрана», voice call 14:28).
- The default: on — `[OWNER] 2026-11-20 14:30 +03:00 · chat:` «включен» (on the proposal «включён по умолчанию и чистит
  картинки книги везде — и на странице, и в просмотрщике»).
- The scope: everywhere — `[OWNER] 2026-11-20 14:30 +03:00 · chat:` «везде» · 14:31 «и на странице, и во фулл скрин
  просмотрщике, и в просмотре картинок из обзора файлов». In the code that is two paths: the page — `ImageBlock`
  (pixel cache `.pxc`, key `_k<curve hash>`, curve «Калибровка книг», off by default); the viewer — `BmpViewerActivity`
  (book picture tap AND the file browser; cache `view_*.bmp`, curve «Калибровка картинок», on by default; JPEG/PNG through
  the decoders, BMP through `BmpToBmpConverter`).

- The size limit: pictures larger than the screen's area (480×800) are not cleaned — shown reduced, their noise averages
  away, and their histogram pass costs the most. `[OWNER] 2026-11-20 14:36 +03:00 · chat:` «можно картинки меньше
  определённого разрешения не чистить, как считаешь?» → the agent proposed the opposite limit (big ones not cleaned) →
  14:37 «480×800 пикселей · Да, согласен» · «но не строго такая длина такая высота» · «учитывай, что они могут быть
  вертикальный или пейзажные» → the limit is the AREA, 384 000 px, any shape (`lineart::sizeQualifies`: w × h).
- Speed (the owner 14:35 «фильтр написан оптимально? работать будет быстро?»): the filter adds no work per pixel (the
  same one tone-table lookup); its price is one extra gray-only decode before the first render, paid once — the page and
  the viewer cache the result; big JPEGs at the coarse DCT scale, 1-bit grayscale PNGs skipped. Not measured on the reader.

## Decisions made without the owner

`[OWNER] 2026-11-20 16:29 +03:00 · chat:` «1 не понимаю · ты давал мне отсматривать картинки, я утвердил вариант» — the
owner judges by the pictures he approved and does not want parameter questions; the details below are the agent's,
cheap to reverse (AGENT_GUIDE: «is it cheap to reverse? If yes — decide yourself»), each a constant:
- `[AI]` the floor `kMinCut = 160` — derived from his rule 14:20 «не уничтожить антиалиасинг»: without it the 90 % rule
  erases the edges of 2 of 37 GEB drawings (i_022, i_001); the other 35 are unchanged.
- ~~`[AI]` BMP files in the file browser are not filtered (they come prepared for the screen: sleep pictures, calibration
  cards).~~ → `[OWNER] 2026-11-20 16:30 +03:00 · chat:` «нет, чистим всё в полноэкранном вьювере. Это работа с рендером изображения во вьювере» — BMP gets the filter and N too.
- `[AI]` N only from an enlargement of ×2 (he saw N at ×2 and ×8.8 only) and a source ≤ 8192 px (the reader's heap).
- `[AI]` a line-art picture N could not draw (low heap) is shown bilinear and not cached; GIF pictures are not filtered.
- `[AI]` the detector thresholds (middle < 20 %, white ≥ 50 %) — from the scan of all 180 GEB pictures.

## Plan

Done before the firmware work: [x] recon (research 2026-11-20) · [x] mock-ups (the owner picked 90 %, 14:25) · [x] the
setting's label, place, default and scope (the owner, 14:27–14:31).

`FORK: options <white point by a fixed band | white point by the picture's darkness weight> · price of error <a photo
loses its tones; noise wider than the band stays> · consulted <research 2026-11-20 (white point / contrast stretch is the
established cure; the detector by the histogram's two ends + a second feature) · the owner 14:22–14:25: his darkness
weight at 90 %, photos left alone>` — decided: the darkness weight at 90 % behind the two-feature detector.

Branch `wip/kccp-line-art-filter` from `wip/kccp-1.1.4` `8a8b44bc` (mergeable into 1.1.4 or 1.1.5 — the owner decides
which release carries it).

Progress 2026-11-20 14:42 +03:00: F1–F5 written (not built — the independent review runs first, the owner's rule); F1 host
test 6/6, mutation-proven (the detector inverted → 4 of 5 red; 80 % instead of 90 % → the cut case red); the core lives in
`lib/Epub/Epub/converters/LineArtFilter.h` (beside the decoders, not `src/util/`); the size limit added (the owner
14:37); cases `testcases/TC_idea14_smart_filter.md`; the stand cards `.tmp/b17_i_016_{on,off}`, `.tmp/b17_i_140_{on,off}`.

**The independent review (2026-11-20 ≈ 14:50 +03:00, a fresh agent on the diff + the owner's words) and what was done:**
1. MAJOR — JPEG histogram counted at 1/2 for pictures over 64K px while drawn at full scale (i_088 and i_056 read as
   photos, cuts moved) → fixed: `grayHistogram(path, config, hist)` decodes at the DCT scale the render pass picks for the
   same config (`chooseJpegScale`, progressive 1/8).
2. MAJOR — the cut applied after the bilinear enlargement (a hard step at every edge's light end; the owner's mock-up cut
   the source) → fixed: `RenderConfig::sourceFilter`, applied to the source grays in the JPEG and PNG callbacks before
   scaling; the panel curve unchanged.
3. MAJOR, the owner's decision — the 90 % rule erases every edge gray of a dark-heavy drawing (i_022: cut 50; «3³³»
   i_001: cut 13; 2 of the 37 GEB line-art JPEGs within the area) → `kMinCut = 160` `[AI]`, mock-up
   `.tmp/bug17/idea14_floor_mock.webp` opened for the owner ≈ 14:51, asked in chat; host case `CutNeverBelowTheFloor`
   (red with the floor 0).
4. MINOR — a failed count is cached as filtered; the scratch held through the decode → the scratch is freed when nothing is
   cut; a failed count (low heap, read error) stays cached unfiltered until the cache is cleared — `[AI]` accepted, rare.
5. MINOR — the cache name not versioned → `_f1` / `|f1` (`lineart::kVersion`).
6. MINOR — GIF never filtered (default `grayHistogram` false, now free: no extra `getDimensions`); BMP in the file browser
   not filtered — told to the owner, his word awaited.
7. MINOR — an extra decoder open for the size check → the area check moved into `grayHistogram` (from the header).

**The scaling question** — `[OWNER] 2026-11-20 15:13 +03:00 · chat:` «и что за машстабирование в читалке? может не самый
лучший алгоритм масштабирования там?». Read in the code: JPEG — bilinear upscale (`JpegToFramebufferConverter`, «fineScale >
1.0»), nearest-neighbour downscale; PNG — nearest (rows repeated, Bresenham columns); then the 4×4 Bayer dither to 4 levels
turns the ~9 px soft ramps of a ×8.8 bilinear edge into dotted bands. Proposed to the owner: recon of upscalers for line art
(bicubic, Lanczos, pixel-art / edge-directed scalers) → mock-ups on the formula → his pick by eye.
`[OWNER] 2026-11-20 15:14–15:15 +03:00 · chat:` «Нужно их пробовать локально как прототип, без прошивки» · «потом на
симуляторе» · «и мне показывать» → the order: a PC prototype of the scalers through the viewer's own pipeline (the filter,
the curve, the Bayer dither) → shown to the owner → his pick → the simulator → shown.

**Scaler prototype 1 (2026-11-20 15:16 +03:00):** `.tmp/bug17/scaler_mock.py` — the viewer's path of firmware
`5a9e1624` (the filter on the source, the upscale to fit 480×800, the panel curve, the 4×4 Bayer to 4 levels) with six
upscalers: today's JPEG bilinear (the firmware's exact sampling), today's PNG nearest, bicubic, Lanczos, bicubic + unsharp
mask, Scale2x with a gray tolerance (×2 steps, then bilinear to fit); rows GEB `i_016` (×8.8), `i_001` (×8.9), `i_078`
(×2). Blind letters A–F, the key in `.tmp/bug17/idea14_scalers_mock.webp.key.txt` (revealed after the owner's pick). Sheet
`.tmp/bug17/idea14_scalers_mock.webp`; shown in VS Code 15:20. `[OWNER] 2026-11-20 15:22 +03:00 · chat:` «A и E достойны
внимания» → A = bicubic, E = bicubic + unsharp mask (radius 3, 160 %, threshold 2). The device cost differs: bicubic needs 4
source rows (the JPEG decoder streams 8–16-row bands — rows kept across bands), the unsharp mask one more pass; round 2
compares A, E, a milder E and the sharpening done on the SOURCE before the bicubic (cheaper on the reader).
Round 2 (15:24): `scaler_mock.py --round2`, blind K–N, key `.tmp/bug17/idea14_scalers_round2.webp.key.txt`, sheet
`.tmp/bug17/idea14_scalers_round2.webp`, opened in VS Code. `[OWNER] 2026-11-20 15:24 +03:00 · chat:` «N если дешевле
всех, то его и берём» → the key: K = source unsharp (1, 160 %, 2) then bicubic — the cheapest; L = bicubic (round 1 A);
M = bicubic + unsharp (2, 100 %, 2); N = bicubic + unsharp (3, 160 %, 2) on the output (round 1 E) — the most expensive.
The condition failed; asked in chat 15:25: N (his eye's pick, an extra output pass on the first opening, cached after) or K
(cheapest); `[AI]` recommends N. `[OWNER] 2026-11-20 15:26 +03:00 · chat:` «хочется N» → the viewer's upscale = bicubic
+ unsharp mask (3, 160 %, 2) on the output. Next: does N apply to photos too (a mock-up of today vs N on GEB photos), then
the firmware and the simulator. `[OWNER] 2026-11-20 15:28 +03:00 · chat:` «Y лучше для фото, X слишком перешарпленный»
(X = N, Y = today's bilinear; `.tmp/bug17/idea14_scaler_photos.webp`) → N for line art only; photos keep the bilinear.
`[AI]` design: in the viewer, an enlarged picture the detector calls line art (the setting on) is decoded once into a gray
buffer (the same pass counts the histogram), filtered, upscaled bicubic (Keys a = −0.5, centre-aligned as Pillow) and
sharpened (Gaussian σ 3, +160 %, threshold 2) through a 19-row window, written to the viewer's `.pxc`; a big source, a
progressive JPEG or no memory → today's path.

**The reader's N, how it was reached (2026-11-20 15:29–15:45 +03:00):** (1) blur on the small source, both enlarged
(`.tmp/bug17/sharp_device.py`) — mean gray diff 3.4/1.6 vs Pillow; shown, `[OWNER] 15:31 «пилоу чище, у "для читалки"
появился мусор»` → rejected; (2) a true Gaussian σ 3 on the enlarged rows — diff 0.4/0.5 but a visible halo (my float math
kept the bicubic overshoot Pillow clips between its passes) — not shown; (3) a byte-exact integer replica of Pillow's own
steps (`.tmp/bug17/pillow_exact.py`: bicubic horizontal then vertical with 8-bit clipping, Gaussian(3) = 3 box passes of
radius 2.4166667 each rounded, unsharp applied only where |U − B| > 2 — Pillow's threshold is strict, found by isolating the
stages) — 0 differing bytes on `i_016`, `i_001`, `i_078`. Firmware: `lib/Epub/Epub/converters/SharpUpscale.h` streams it
in row rings (H 5, U 10, three box passes × 7 rows; ~29 KB for a 480-wide output + the source ≤ 8192 px), host test
`test/sharp_upscale` 5/5 byte-exact against Pillow goldens on synthetic line art; the decoders' histogram pass stores the
source grays (JPEG at scale 1 only); the viewer draws an enlarged line-art picture through it when the heap allows
(16 KB margin), else the bilinear path; cache key `|f1n1`.

The filter itself: firmware `5a9e1624` on `wip/kccp-line-art-filter` (local, П3), run report
`testcases/reports/2026-11-20_idea14_smart_filter.md` (all cases pass on the simulator, the reader not verified).

- [ ] **F1 — the core**, `src/util/LineArtFilter.h` (pure, host-testable): `isLineArt(hist)` (middle 96..223 < 20 % AND
      white ≥ 224 ≥ 50 %), `whiteCut(hist, 90)` (the darkness-weight cut), `composeTone(curve, cut, out[256])` (filter
      then the panel curve — the decoders already take one 256-entry tone table, so no decoder pixel loop changes). Host
      test `test/line_art_filter/` on the histograms of GEB `i_016` (line art, cut 203), `i_140` (photo), `i_003` (dark),
      a bilevel picture (no-op), all-white, all-black, empty; mutation proof (detector inverted, cut at 80 %).
- [ ] **F2 — the histogram pass**: one gray histogram per picture before its render — JPEG (JPEGDEC at a reduced scale
      for big pictures), PNG, BMP; 1 KB of counters, no new heap beyond the decoder's own.
- [ ] **F3 — the viewer** (`BmpViewerActivity::prepareCache`, book picture and file browser): when the setting is on and
      the picture is line art, the composed tone table; the cache key carries the cut.
- [ ] **F4 — the page** (`ImageBlock`): the same; the `.pxc` name carries `_f<cut>`.
- [ ] **F5 — the setting**: `CrossPointSettings::cleanLineArt = 1`, key `cleanLineArt`, a Toggle in «Чтение»
      (`STR_CAT_READER`), `STR_CLEAN_LINE_ART` «Чистить фон чертежей» / «Clean drawing background».
- [ ] **F6 — verification**: the independent review BEFORE the build (the owner's rule); the full host suite; simulator
      runs — the file browser opens `i_016.jpg` (clean), `i_140.jpg` (identical to today), the setting off = today (the
      control case), a GEB page with `i_016` on the owner's settings (П4); the run report in `testcases/reports/`.

## N by content, not by scale (2026-11-20 16:30–16:52 +03:00)

`[OWNER] 2026-11-20 16:30 +03:00 · chat:` (on «Если чуть-чуть, например в 1,2 раза … растягивается как сейчас, мягко»)
«покажи сравнение» → `.tmp/bug17/idea14_slight_enlarge.webp` (blind X = N, Y = today's bilinear; the filter on in both):
`[OWNER] 2026-11-20 16:52 +03:00 · chat:` «1 справа луче, так как это рисунок, не чертеж · 2 слева лучше, так как это
текста · 3 слева лучше, так как мелкие текста» → the arches `i_088` (×1.34, an illustration with hatching) — the bilinear;
the text sheet `i_056` (×1.45) and the layers `i_078` (×2, small text) — N.

What it changes (the next phase, not built):
1. N follows the CONTENT: text and diagrams («чертёж», «текст») get N at any enlargement; drawings / illustrations
   («рисунок»: hatching, texture) keep the bilinear. The ×2 minimum (an `[AI]` constant) is not the owner's criterion —
   to be replaced. A third class is needed in the detector: text/diagram vs illustration (both are «line art» today:
   `i_088` middle 19.4 % / white 65 %, `i_056` 15.8 % / 70 %, `i_078` 10.4 % / 77 %) — recon first (how document-image
   tools tell text from halftone/hatching: stroke-width statistics, connected components, edge density), then a mock-up
   on GEB pictures, the owner's eye deciding.
2. N for big sources: `i_056` (160 K px) and `i_078` (56 K px) exceed the reader's 8192-px whole-source limit — N must
   stream the source rows straight from the decoder (the horizontal pass per decoded row) instead of holding the source.
3. BMP in the viewer gets the filter and N too (the owner 16:30), through `BmpToBmpConverter` / `Bitmap::readRowGray`.

### Plan — point 3: BMP in the viewer (started 2026-11-20 17:30 +03:00)

**Goal (Achieve).** A BMP picture opened in the full-screen viewer is cleaned and enlarged exactly as a JPEG or a PNG
of the same pixels: line art → the filter on its source grays; line art enlarged at least ×2 → N; a photo → as today.
Source: `[OWNER] 2026-11-20 16:30 +03:00 · chat: «нет, чистим всё в полноэкранном вьювере. Это работа с рендером
изображения во вьювере»`.

**Acceptance.**
- A1. `i_016` saved as an 8-bit BMP opens with `Line art 36x91: lighter than 203 -> white` and `Sharp upscale 36x91 ->
  316x800` in the log; its viewer cache equals the JPEG run's cache to within the JPEG decoders' source difference
  (Meter: `.tmp/bug17/compare_view_cache.py`-style level diff; Target: ≤ 0.1 % of pixels).
- A2. `i_140` (a photo) as a BMP: no `Line art`, no `Sharp upscale` line; the shot equals today's (`tools/shot_diff.py`, 0).
- A3. Control: `cleanLineArt: 0` → the BMP drawn by today's converter (no `Line art` line).
- A4. Host: `test/bmp_to_bmp` gains a case — a flat light-gray BMP through the converter with a source filter comes out
  all white, without it not (red when the filter is not applied).

**Steps.**
- [ ] B1. `BmpToBmpConverter::bmpFileToBmpStream(…, sourceFilter = nullptr)`: every source gray row read passes the
      table before scaling (the sleep cover passes none — unchanged).
- [ ] B2. The viewer: one line-art verdict for all three formats (`judgeLineArt`: the histogram + the source for N,
      the filter table, `sharpDue`), the JPEG/PNG branch moved onto it unchanged; the BMP row pass `bmpGrayPass`
      (`readRowGray`, the area limit `lineart::sizeQualifies`); BMP > 2 bits per pixel only; `VIEW_CACHE_VERSION` v3
      (debug3 cached BMPs under the N key unfiltered).
- [ ] B3. The independent review before the build (the owner's rule); fixes.
- [ ] B4. Host suite; simulator: A1–A3 on BMP cards made from GEB `i_016` / `i_140`; the JPEG cards again (no change);
      run report.

**State at the 2026-11-20 17:03 chat's close:** B1 done (host `BmpToBmpTest` 5/5, the new case red with the filter loop
disabled; the suite now builds on Windows, `BmpToBmpTest_NOT_BUILT` left the known list); B2 written, NOT built — firmware
`76eb0688` + comment fix `ee134d23` on the local branch `wip/kccp-idea14-bmp` (from `fc97043d`); B3 — the independent
review ran (2026-11-20 ≈ 17:40 +03:00): no BLOCKER/MAJOR; JPEG/PNG behaviour unchanged by reading; findings to apply
before the build:
1. MINOR — the 24-bit calibration card (480×800, `CalibrationCardStorage.cpp`) passes `sizeQualifies` and runs the
   detector (middle 22.95 % vs the 20 % limit — spared narrowly); add `&& !calibcard::isCalibrationPath(filePath)` to the
   BMP condition, fix the comment that says calibration cards are ≤ 2 bits.
2. MINOR, the owner's — `bmpBpp > 2` excludes ≤ 2-bit BMPs against «чистим всё»; the real effect: a 2-bit line-art BMP
   larger than the screen keeps its 170 level; small ≤ 2-bit BMPs are drawn as is (not enlarged, not cleaned) since
   before. Reviewer's advice: clean ≤ 2-bit BMPs that go through the converter; ask him about the rest (`interviews/`).
3. MINOR — `SourceFilterCleansBeforeScaling` cannot tell before-scaling from after (a flat picture): add a 0|255 edge
   case — the filtered source keeps its edge grays, a filter after the scaling would whiten them.
4. MINOR — `judgeLineArt`'s `[TESTED]` tag copied from the moved code → `[NOT-TESTED]` until cases 1, 3 re-run on the build.
5. NIT — the test comment blamed `adjustPixel` (a no-op) — fixed in `ee134d23`.
6. NIT — `bmpGrayPass` reads a bottom-up BMP backwards: loop in file order (`y = topDown ? i : height-1-i`).
7. NIT — `bmpGrayPass` re-reads the size: pass the expected width/height, refuse a mismatch.
8. NIT — the v3 bump rebuilds every viewer cache once (also JPEG/PNG and setting-off): say so in the comment.
9. NIT — for BMP the N look (Bayer) and the converter fallback (Atkinson) differ; record, no fix.
B4 — the simulator cases 10–13 (`testcases/TC_idea14_smart_filter.md`) after the fixes and the build.
**The detector misses dark-heavy line art** (bug 18): figure 15 `i_019` (white 47.1 %) and figure 17 `i_021` (white
42.1 %, black 49.2 %) fail `kMinWhitePercent` 50; «white ≥ black» rejected (still misses `i_021`, lets in the halftone
`i_144`). Next: a rule measured over all 174 GEB pictures, the flipped pictures shown to the owner.

**2026-12-06 BMP continuation (1.1.4).** Use the parked `ee134d23` implementation in the isolated
`.tmp/bmp_worktree_2026-12-06/` checkout and keep bug 18's narrower JPEG rule in the shared classifier. The main
firmware checkout remains on the detector candidate while the two device builds run.

`INTENT:` Debug3 bypasses the cleanup for BMP. The owner's full-screen rule applies the existing line-art
classifier and cleanup to BMP images. Calibration measurements use their own image path and existing conversion.
Use the native size for a fitting 1- or 2-bit BMP and keep the direct path when no cleanup is needed.

- [x] Apply the review findings in the existing BMP converter, viewer and BMP tests. Feed only the JPEG path into
  the bug 18 exception. For BMP, skip calibration cards. Let low-bit BMPs use the regular classifier, preserving
  the native size and direct drawing for screen-fitting images when the classifier supplies no filter.
- [x] Keep the existing flat-source test and add a black/gray edge case that distinguishes filtering before
  interpolation from filtering afterward. Start the Windows tests in a fresh CMake tree.
- [x] Verify drawing, off toggle, photograph, calibration and low-bit BMP on the simulator. The original size
  of a screen-fitting native BMP is an acceptance check. Repeat the two bug 18 JPEG taps after the shared classifier change.
- [ ] Keep the existing decision on the darkness-weight cut. Resampling choices for JPEG drawings with hatching and
  streaming very large images are subsequent idea 14 work.

The 2026-12-06 review found three BMP cases to guard: the native 1:1 path uses the direct palette levels after
cleanup, a failed sharp conversion frees its scratch output before using the ordinary converter, and a failed
histogram or filter allocation leaves the result uncached so the next open retries. Use the same integer output
geometry for both BMP converters. The unit fixtures cover noncanonical 1- and 2-bit palettes and compare pre- and
post-interpolation cleanup of an edge. On the simulator, match the photo, disabled and calibration controls against
`.tmp/bmp_before_2026-12-06/`, and verify source dimensions on the low-bit fixtures.

BMP passed on the isolated checkout: [functional and host run](../testcases/reports/2026-12-06_bmp_viewer.md).

The [next research](../researches/2026-12-06_idea14_streaming_upscale.md) records the large-source constraints, the
accepted image comparisons and a first measured content signal.
