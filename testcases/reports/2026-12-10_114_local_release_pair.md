# KCCP 1.1.4 local release pair

## 1. Work

Firmware `c48027b5` includes the Russian localization. SDK `e0447a9e` supplies the X4 Pro panel and frontlight drivers. The firmware README promises every ordinary feature in the Mama profile plus its Home entry. House rules П2 and П5 require both profiles to be checked, each with its own embedded version and without diagnostic functions.

## 2. Contour

Windows X4 Pro simulator with release version and feature flags, the production frontlight HAL with host PWM/timer adapters, the production release-feed parser, and PlatformIO ESP32-S3 application builds. Simulator runs use separate SD copies and software-rendered captures.

| Case | Expected observation |
|---|---|
| Ordinary and Mama build configurations | The same release flags, with a different version string and the Mama feature flag. Both select the 11-bit, 39,062 Hz frontlight, logarithmic curve and low-brightness dithering. |
| Settings → Display in Russian | Both profiles show «Точная температура». The saved preference changes when the row is toggled. |
| Settings → System → About | Each profile displays its own `cp-2.0.0-kccp[m]-1.1.4` identity. |
| Home → «Для любимой Мамы» | The Mama profile opens the dedicated screen and returns Home. |
| ESP32-S3 application images | The board, embedded version, validation hash and size are correct for each OTA application. Neither image contains the debug9 diagnostic trace paths. |
| OTA release metadata | The running parser selects the correct image and size for each profile regardless of asset order. Debug9 can update to 1.1.4. Final 1.1.4 suppresses a repeat offer. |
| Source package | The firmware archive includes the exact build configuration and localized sources used. The SDK archive matches its pinned revision. All four assets match the supplied checksums. |

## 3. Runs

- The original Mama profile dropped four frontlight flags. Ordinary and Mama now share `kccp_x4pro_release.build_flags`. PlatformIO's expanded configurations differ only in `CROSSPOINT_VERSION` and `KRINIK_MAMA`. The two release configurations omit the OTA, calibration and battery logging flags.
- The production HAL/SDK harness passed low-brightness mixing, the 9/10% boundary, fades, reversal, shutdown, queued callbacks and timer failure. Its X4 Pro control without dithering and the X4 control without a frontlight also passed. Correctness, architecture, embedded and localization reviews covered the build change. The documentation review found stale 1.1.2 image names and OTA instructions in the firmware source README. The source package carries the corrected text.
- Both Windows simulator executables used version and frontlight definitions taken from the expanded device environments. In Russian, each opened Settings → System → About and displayed its corresponding version. Each opened Settings → Display, showed «Точная температура» and saved 0 after a toggle. A separate boot from the saved card followed the same route and saved 1. The source card was copied for each run. Captures and logs are under `.tmp/cp210-rebase/114-qualify-*`.
- Both device catalog generations reported 757 Russian entries and zero English fallbacks. The full existing native host suite recorded 1,291 passes out of 1,295. `TrustedTimeTimezone`, `CssParserTest.FailedPromotionRestoresTheOnlyBackupCache` and `PatchAnimatedGif` failed. `BookMetadataCacheTest_NOT_BUILT` had no executable. All four match the previous debug9 baseline.
- 2026-12-10 22:51–22:53 +03:00. `run-114-local-regression.py` walked seven user routes and captured 27 frames. The ordinary and Mama profiles read the archived EPUB and returned Home. The Mama entry opened «Для любимой Мамы» and returned Home. The shade, two legacy caches and the tap on a cached image also passed.
- Both source archives were compared file-by-file against Git blob IDs. The firmware archive contains 1,267 files from tree `f490f9ba59cac5ba246f97e8ccb7950e08f4f833`, based on `c48027b5` with changes in `platformio.ini` and `README.md`. The SDK archive contains 1,073 files at `e0447a9e`. Its optional Lucide source submodule for regenerating icons is pinned at `c81680e0` and omitted from the SDK archive, as in a standard Git archive. The X4 Pro build uses existing generated assets.

## 4. Checks

Hygiene: compared the fully resolved build flags with `c48027b5`. Ordinary, debug9, OTA-test and upstream release retained their flag sets. Mama gained exactly the four frontlight flags. The HAL harness, host suite and archive comparisons are recorded above.

Functional run: opened About and Display on both simulators, read the Russian labels, toggled precise temperature in each direction across boots, and opened the Mama screen through Home. Read the resulting settings JSON, simulator text and frame captures.

## 5. Found

- [Bug 26](../../bugs/26_DONE_mama_release_frontlight_flags.md) tracked the missing Mama features. The SDK archive needed LF on Windows to reproduce its Git blobs byte for byte.

## 6. Traces

`.tmp/cp210-rebase/` holds the build logs, `114-localized-ctest.log`, `114-local-simulator-qualify.log`, `114-local-reader-regression.log`, and `114-release-tree.txt`. Applying the [release patch](../../qa_runs/kccp-1.1.4-local-release/firmware-release.patch) to a clean index at `c48027b5` reproduced the archived firmware tree exactly.

The [controller and codec report](2026-12-10_debug9_controller_simulator.md) covers UC8179 and UC8279. The [reader OTA report](2026-12-10_ota_debug9.md) records the physical debug8 → debug9 update. The new production images have a local verification scope.

## 7. Verdict

**Pass for local release preparation.** At 2026-12-10 23:03 +03:00, `qualify-114-local-pair.py` verified the X4 Pro board marker, both image checksums and validation hashes, embedded versions, release settings and absence of the diagnostic trace paths. Each image fits both 6,553,600-byte slots in the built partition table. The production feed parser selected the correct URL and exact byte count in both asset orders. Both clients accepted an upgrade from debug9, test1 and rc2 and skipped a repeat offer on 1.1.4.

| Image | Bytes | SHA-256 |
|---|---:|---|
| `cp-2.0.0-kccp-1.1.4.bin` | 5,657,920 | `71a8a5c28efbd6e4603ec133d9c355ad83678569b22bde9b424eaec5556d8ffd` |
| `cp-2.0.0-kccpm-1.1.4.bin` | 5,661,504 | `fa8cbf42efc70e4e3eefd38aefc78d18e0c22baa1f0d5f6e14754e54d42be1ea` |

The [local package](../../.tmp/cp210-rebase/release-1.1.4/) holds both application images, firmware and SDK sources and the verified SHA-256 manifest. The [release notes](../../docs/releases/kccp-1.1.4.md) are a local draft. Publication and an on-device boot of these two images were outside this run.
