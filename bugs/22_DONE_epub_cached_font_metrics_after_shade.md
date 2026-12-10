# Bug 22 — Cached EPUB page measures a released font after closing the shade

**Status:** Fixed on the Windows X4 Pro simulator.
**Version/build:** CrossPoint 2.1.0rc replay · **When/context:** 2026-12-10 17:05 +03:00, epic 22 verification
**Severity:** S2

**Goal vector.** Measure a cached line with the font that will draw it after the reader resumes.

**Fix accepted when.** The same card and shade-close script return to the book without a missing-font message before the page render.

## Repro and forensics

Open the saved GEB page from `.tmp/b18_geb_kel` on the X4 Pro simulator. Open the shade, change the reading orientation, and close the shade. The pre-fix log in `.tmp/cp210-rebase/rc-shade-11p7nsw0/` emits two `Font 369607422 not found` messages before rendering the page. The ordinary shade close in the reader smoke showed the same result.

## Root cause and fix

KCCP's bottom-gap adjustment queries font metrics at cached-page load. Font variants can be released before that load. The page metrics passed the stored ID directly to the renderer. TextBlock's later draw path already resolves the variant or falls back to the section font. Reuse that resolution for both Page metrics, including the ink bound used by the gap adjustment.

TWINS: the same raw lookup occurred in `PageLine::glyphBottom`. It now resolves the variant. The parser's two direct metrics accesses are in fresh layout, where the font variant is registered. Word metrics already resolve each word's font.

## Decisions made without the owner

- Reused the existing TextBlock variant and section-font fallback for page metrics.

## ✅ STATUS: DONE (2026-12-10 17:10 +03:00)

Hygiene: 44 targeted EPUB, image-target, CSS and button cases passed after the final change.

Functional run: `.tmp/cp210-rebase/rc-shade-final-z9zv3uok/` used the same saved book and script. The simulator showed the shade preview, then reflowed the reader after close. The missing-font messages did not recur.
