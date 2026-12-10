# CrossPoint 2.1.0rc and KCCP 1.1.4 integration

Basis: [approved epic 22](../plans/22_EPIC_crosspoint_210rc_rebase.md), [firmware replay](../plans/25_epic22_p3_firmware_replay.md), and [shade orientation decision](../interviews/interview_008_shade_orientation_preview.md).

| Case | Dimension | Walk and expected observation | Status |
|---|---|---|---|
| CP210-01 | smoke, Nikolai | Boot the X4 Pro simulator, open the book, inspect Home, reader, shade and image viewer. Existing KCCP entries are present and the script returns to the book. | pass on simulator |
| CP210-02 | smoke, Mama | Boot the Mama profile, open «Для любимой Мамы», return Home and open a book. Both the Mama screen and reader are usable. | pass on the Mama trial |
| CP210-03 | orientation state transition | In a book already set to landscape, open the shade. The orientation glyph is upright. Tap it once with the shade open and observe the glyph rotate relative to the unchanged reader. Close the shade and observe the reader reflow. | pass on simulator |
| CP210-04 | Home preference and routes | Configure an OPDS server with plugins off. Move the Home slot and confirm it follows the saved order and opens OPDS. Hide it and confirm OPDS remains reachable in File Transfer. Enable plugins and confirm the Home slot opens Plugins. | pass for menu and route selection on simulator |
| CP210-05 | prior data | Boot on a scratch copy of the owner's settings, book, prior progress and caches. Layout caches rebuild for v79 and CSS v22. The reader resumes at the stored content where the progress format records a content offset. | pass for the seeded four- and six-byte forms and the archived ten-byte simulator state |
| CP210-06 | caches, layout | Run the CSS and chapter harnesses against representative fonts, anchors, headings, and caption fixtures, including an explicit CSS auto override and both cached property types. | pass on host |
| CP210-07 | viewer | Replay grayscale calibration, 1-/2-/4-bit native palette controls and JPEG/PNG/BMP streams. The viewer opens and closes, and line-art and photo controls remain distinguishable. | pass for palettes and streams. Physical calibration pending |
| CP210-08 | controls, settings, battery | Run existing KCCP and RC host cases for Home and shade model, power input, frontlight, update release selection and persisted settings. | pass on host |
| CP210-09 | two simulated controller paths | Select UC8179 and UC8279 in the X4 Pro simulator. Open, close, and reopen Pictures Calibration. Capture the grayscale patches with the curve disabled and enabled. Open and dismiss the shade over a grayscale image, then enter sleep and wake. Compare the returned image and verify boot/activity transitions. Run the SDK recording-bus checks for the corresponding drivers. | pass on both simulator profiles and the SDK recording bus |
| CP210-10 | image source cache miss | Open a page with a valid pixel cache and remove only the extracted source from a scratch card copy. Tap the picture and observe extraction from EPUB and the full-size viewer. | pass on simulator |
| CP210-11 | native codec resource sample | Open the same large synthetic source cold in JPEG, PNG and BMP through Browse Files on the native-codec simulator. Capture the rendered frame, decode/conversion duration and host process memory with units and repeat counts. Reopen one image to observe cache reuse. | 18 cold openings and two warm JPEG reopens passed |
| CP210-12 | equivalent compressed streams | Open the original and the recompressed control of bug 19 in the same profile with native PNGdec. Compare their emitted grayscale rows and published viewer caches with the fixture oracle. | raw discrepancy reproduced, viewer output identical on both profiles |

[Run report](reports/2026-12-10_debug9_controller_simulator.md)

Use the native Windows build tools and headless SDL profiles from [HOUSE_RULES](../HOUSE_RULES.md). Keep copied SD data and screen evidence of the owner's book under `.tmp/`.
