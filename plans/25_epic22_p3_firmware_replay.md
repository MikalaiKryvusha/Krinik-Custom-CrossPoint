# Plan 25 — Replay KCCP 1.1.4 firmware over CrossPoint 2.1.0rc

> **Created:** 2026-12-10 · **Parent:** [epic 22, phase 3](22_EPIC_crosspoint_210rc_rebase.md#фазы-и-условия-перехода) · **Status:** replay and local gates passed at `d37868bb` on 2026-12-10 17:15 +03:00 · **Outbound:** physical checks in phase 4

## Goal vector

- **Achieve.** Replay the KCCP series and the pending 1.1.4 checkpoint over CrossPoint `d2270389` in the isolated firmware trial. Pin the [verified SDK candidate](24_epic22_p2_freeink_sdk.md) at `e0447a9e`.
- **Maintain.** Keep KCCP reader preferences, book position, interface controls and image behavior under the [agreed resolutions](../researches/2026-12-10_crosspoint_210rc_rebase.md#карта-для-обсуждения). Keep the RC behavior in the supported build profiles.
- **Avoid.** Keep the original `wip/kccp-1.1.4` source and saved checkpoint intact.

## Acceptance criteria

1. The trial descends from `d2270389`. Its resolved tree includes the pending snapshot, has no unmerged paths, and its gitlink and checked-out SDK agree at `e0447a9e`.
2. The range diff identifies every absorbed or adjusted change and references the agreed behavior for each conflict that required a semantic choice.
3. Focused host cases exercise the conflicts. Both firmware targets and both Windows simulator targets compile from the candidate. Existing configs and reading position are exercised in the integration phase.

## Checklist

- [x] Resume trial `.tmp/cp210-rebase/firmware` at `aeee710b`. Keep both the RC text-shaping case and KCCP anchor placement cases. Compilation and host assertions passed after the native path fixes.
- [x] Give both CSS properties distinct wire locations and bump both cache formats under the agreed EPUB migration. The [case set](../testcases/TC_crosspoint210rc_rebase.md) covers old chapter cache reconstruction and saved-progress loading.
- [x] Resolve the viewer, BMP, sleep, input/power, Home, shade, settings and build conflicts by the approved map rows. The [shade orientation decision](../interviews/interview_008_shade_orientation_preview.md) entered the configurable tile.
- [x] Explain the series with `git range-diff d2270389..f3de415d d2270389..HEAD` and compare the SDK gitlink with the SDK checkout. The original source patch and untracked header matched their stored hashes.
- [x] Review the trial, build the existing KCCP targets and run focused host cases. [Verification report](../testcases/reports/2026-12-10_crosspoint_210rc_firmware.md)

## Verification basis

| Area | Observation |
|---|---|
| EPUB | The chapter splits without moving an anchor away from its first content. Embedded fonts continue working, captions carry with their images, and stale caches rebuild under the new versions. |
| Viewer and sleep | Existing line-art regression fixtures, native BMP controls, and streaming JPEG, PNG and BMP pass. UC8179 prepares the real monochrome base before image calibration. |
| Home, settings and power | Both KCCP profiles expose their agreed Home buttons and retain ordering, reader and shade controls. The new RC inputs coexist with KCCP gestures and saved settings. |
| Build and dependency | The build definitions retain RC and KCCP device profiles, and both KCCP images and simulator profiles compile with the same tested SDK revision. |

## Replay decisions

- `aeee710b`: keep the upstream Indic shaping memo test and all six KCCP anchor placement tests. Git applied the parser changes independently of these adjacent test insertions.
- `5fc4de51` and `5f70473f`: preserve the RC OnePage build profiles and apply the historical KCCP environment addition and rename independently.
- `9dd66761`: keep native palette recognition and the RC cache suffix alongside the KCCP curve hash and conversion. Retain the KCCP absolute-image clean branch and verify the full-screen and transparent entry points at the tip.
- `b734f3c8`: point the isolated firmware at SDK `e0447a9e`. Keep the checked scan, loading popup, and probed panel/UID rows, then add the KCCP FAT row and labels. Earlier unused storage wrappers stay removed with the RC.
- `fde0c50e`, `39acf93a`, `b01d9291`, `e8ea0c0e`: retain RC native-palette detection and cache hooks, use the curve for converted four-gray wallpapers, and keep KCCP dimensions based on reading orientation. Retain the full byte-count validation for truncated BMPs.
- `c286c219`, `5ebae179`: keep the RC single Cover Grid paint and its Plugins/OPDS slot. Apply KCCP's first-refresh setting to that paint and keep the Mama tab in the count.
- `e74e9022`, `cddbe33f`, `a4c9bced`: absorbed by RC `31e4bc57`, `5d731041`, and `1d3536f0` respectively. The old changes differ only in presentation of source text or formatting after the same function changes are present.
- **Shade orientation preview.** `[OWNER]` [interview 008, Q1](../interviews/interview_008_shade_orientation_preview.md), 2026-12-10 16:28 +03:00: «B) Показывать поворот от текущей страницы, как в CrossPoint». Replay `36d93b83` uses the RC relative calculation from `5c37b123` in the configurable KCCP tile. Check the upright preview when setting and viewport orientation coincide and the change after one tap with the shade still open.
- `62473b29`: retain RC's light restore after accepting a wake and cancel the KCCP timer redraw on a real wake. Review this path again with the final power and sleep changes.
- `4a318b3a`: preserve the RC cache invalidation hook along with KCCP sleep-folder parking. Return the native and cached draw results and retain KCCP's bounded cache rotation.
- `2980e80c`, `dedde2e1`, `78cfbf36`: cancel the sleep-linger gesture with the RC input state machine. Set the light ramp and temperature before the RC wake restore. Preserve the KCCP linger when active and use the RC early light shut-off in other cases.
- `f9ae704b`: show the RC Plugins/OPDS slot inside KCCP's stored button order. Preserve the RC action, icon and File Transfer return cursor. Cover Grid and menu themes use the same visible list.
- `869a5bd3` and `d727eeef`: CSS v22 separates `fontFamily` from the three-state `break-inside` byte and retains `break-after: avoid`. Section v79 invalidates both predecessor layouts. The cache round-trip fixture observes both properties.
- `0f136820`: retain RC's 4-bit native palette recognition and KCCP's explicit 1-/2-bit native viewer path, including the viewer's one-bit white threshold and pre-scale source filter. Keep both sets of BMP tests.
- File Transfer uses the same visible Home model when checking where OPDS can be opened. With a configured server and plugins off, hiding the Home button keeps OPDS reachable through File Transfer.
- The replay restored image hit-testing in the reader but omitted its cached-path getter. Restore the getter and carry the EPUB source path with the target so an image rendered from a pixel cache can be opened at full size even if the original needs extraction.
- Range comparison: 167 original commits, 157 in the replay `e8583c0e`, with both merge points preserved. Four original changes are present in RC before the replay. Six SDK-pointer-only commits collapse into the early verified SDK pin. Range diff reports some reshaped commits as drop/insert pairs with the same subject. Raw comparison at `.tmp/cp210-rebase/firmware-range-diff.txt`.
