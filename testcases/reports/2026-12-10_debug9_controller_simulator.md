# Test run report — debug9 controller profiles and native codecs

**Created:** 2026-12-10 · **Build:** firmware `97e0919c`, SDK `e0447a9e` · **Cases:** CP210-09, CP210-11 and CP210-12

## 1. Work

`[OWNER]` 2026-12-10 21:33 +03:00 · chat: «все это тестируй на симуляторе». Exercise the two X4 Pro controller paths, measure a large picture through each viewer codec, and examine the PNGdec discrepancy at the raw-decoder and viewer stages.

## 2. Contour

SDL software capture on Windows, with X4 Pro controller profiles UC8179 variant `0x01` and UC8279 variant `0x68`. The simulator links the same portable PNGdec 1.1.6 and JPEGDEC `8628297` sources as the firmware. The SDK's recording bus separately exercises the production display drivers. Contrast measurements describe rendered WebP frames. Resource measurements describe the Windows simulator process.

## 3. Runs

- 2026-12-10 21:37 +03:00. The existing pinned PNGdec host probe replayed the Gray8 sample and controls against Pillow. The original and the one-IDAT stream each differed at 74 samples, maximum delta 62. The recompressed stream matched all 159,873 samples. The SDK Pro recording-bus run passed plane bytes, clean refreshes, power state, and controller identity.
- 2026-12-10 21:49–21:53 +03:00. Built both simulator profiles and confirmed both native codec decoder symbols. In each profile, opened and reopened the picture calibration card with the curve disabled and enabled. Checked all 33 samples. Both reached luminance 0.0–255.0 in the software capture. The trace reached `viewer paint complete`; the UC8179 case used its dedicated monochrome base draw. The UC8279 trace used its own route with variant `0x68`.
- 2026-12-10 21:50–21:53 +03:00. Opened an image through Browse Files, opened and dismissed the shade, put the simulator to sleep, and pressed the simulated power button. Both profiles returned an identical grayscale frame after the shade and logged the sleep frame, deep sleep and the subsequent Home screen. The first sleep script scheduled a screenshot after the final sleep present. The completed run observes the displayed sleep text in the log and reads the post-wake frame.
- 2026-12-10 21:53–21:55 +03:00. Opened the same 2,048×1,536 synthetic source cold three times per format and controller, 18 openings total. Both cached-JPEG reopens retained an identical cache and skipped decoding. Collected first-draw latency from the simulator log and RSS from the Windows peak-working-set counter.
- 2026-12-10 21:55–21:56 +03:00. Opened the original, one-IDAT and recompressed PNG through Browse Files with native PNGdec in each profile. All six openings succeeded. Both controls had zero differences in 2-bit cache bytes and rendered WebP pixels relative to the original, in both profiles.

## 4. Checks

Functional run: used the firmware's Settings and Browse Files paths and read the framebuffer captures, activity logs, calibration trace and caches. Confirmed the selected controller in the trace and observed the shade return and sleep/power-wake sequence on each profile.

| Format | Cold openings | First draw from viewer start | Codec log, decode/render | Peak Windows RSS |
|---|---:|---:|---:|---:|
| JPEG | 6 | 40–54 ms | 26–32 ms | 21.41–21.43 MiB |
| PNG | 6 | 30–39 ms | 14–16 ms | 21.42–21.43 MiB |
| BMP | 6 | 72–85 ms | included in first-draw timing | 21.41–21.43 MiB |

Private process commit sampled every 10 ms was between 10.13 and 11.62 MiB across these runs. Independent strict review covered the diagnostic environments and verification harness. `nm` confirmed `PNG::decode` and `JPEGDEC::decode` in each program.

## 5. Found

- Bug 19 reproduces in raw native Gray8 output with the original compressed stream. The displayed frames and caches match on this sample. The cache and frame observations alone do not identify the stage that removes the difference.
- The first native Windows build exposed a conflict between a global `__LINUX__` define and AnimatedGIF, and the next exposed missing transitive decoder include paths. The verified build uses explicit paths to the pinned codec headers and the standard Windows platform macros.

## 6. Traces

`.tmp/cp210-rebase/` contains the two controller logs, `debug9-native-resource-measurements.log`, `debug9-native-png-viewer.log`, `debug9-native-png-probe.log` and the run directories named in those logs. The independent bus run logged to `debug9-display-pro.log`.

## 7. Verdict

**Pass for the requested simulator scope.** Controller routes, grayscale calibration, shade return and power wake passed for both profiles. Large images displayed and the benchmark completed. Bug 19 remains open with the raw-codec result and matching viewer output recorded.
