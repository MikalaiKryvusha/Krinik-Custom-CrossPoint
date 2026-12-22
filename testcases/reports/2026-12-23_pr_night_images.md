# Test run report — EPUB pictures in Night Mode (upstream PR #4934)

**Created:** 2026-12-23 00:52 +03:00 · **Run by:** the agent · **Version/build:** upstream `develop` 8be00a4d, fix d078739a, SDK 564922d1

## 1. Work

Pictures in EPUB books must keep visible tones in Night Mode on panels that skip the gray pass after an inverted page. Basis: the SDK rule `FreeInkDisplay::grayAllowed` and `EpubReaderActivity::renderContents`.

## 2. Contour

X4 Pro simulator (crosspoint-simulator 841f1db) without a window, made to follow the SDK rule by `qa_runs/pr-4934-night-images/sim_night_rule.py`. Books: two public-domain portraits and upstream `test_jpeg_images.epub`. REAL WORLD: this branch was not run on a reader. KCCP has had the same night behaviour on X4 Pro since 1.1.2.

## 3. Runs

| # | Moment | Command | Exit / outcome |
|---|---|---|---|
| 1 | 2026-12-23 00:09 +03:00 | `python run.py <stand> before.exe night-portraits before-night-portraits 2` and eight more card and build pairs | 0 for all nine |
| 2 | 2026-12-23 00:12 +03:00 | `ctest -j 4 --timeout 120` | 8 · 1109 of 1126 passed |
| 3 | 2026-12-23 00:18 +03:00 | `pio run -e x4pro` | 0 |
| 4 | 2026-12-23 00:36 +03:00 | `pio run -e default` | 1 · `ModuleNotFoundError: SCons.Tool.FortranCommon` before compiling |

## 4. Checks

Hygiene: host tests 1109 of 1126, clang-format 21 clean, independent code review with no blocking defect
Functional run: opened both books from Home and turned the pages in the simulator, read the screenshots before and after

| Case | Status | Observation |
|---|---|---|
| Night, portraits | pass | before: Shakespeare almost gone; after: face, collar and background visible |
| Night, grayscale and gradient pages | pass | before: dark gray is black; after: four tones distinct |
| Day, 7 pages | pass | no changed pixels |
| Night, Images: Black & White, 2 pages | pass | no changed pixels |
| X3/X4 build | blocked | local PlatformIO fault; read the CI result in the PR |
| Real panel | skipped | not flashed |

## 5. Found

- 17 host tests do not build or fail under Windows. None of them compiles the changed file.
- Twins left as they are: dictionary, footnote and clipping selection over a picture page, XTC reader, BMP viewer (code review, not run).

## 6. Traces

Pictures: `pr-assets/16-night-mode-images` in the fork. Scripts and PR text: `qa_runs/pr-4934-night-images/`. Runs: `.tmp/pr11/runs/`.

## 7. Verdict

partial — the fix works in the simulator; X3/X4 was not built here and no reader was used.
