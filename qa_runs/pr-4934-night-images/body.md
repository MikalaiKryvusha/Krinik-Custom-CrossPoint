## Summary

* **Goal:** pictures in EPUB books stay visible in **Night Mode**.
* **Problem:** with **Images: Display**, both gray tones of a picture turn black at night. A dark picture almost disappears. Most panels skip the gray pass after an inverted page, so only the black-and-white base of the picture reaches the screen.
* **What changes:** on those panels, Night Mode now draws EPUB pictures with the dither that **Images: Black & White** already uses. No new setting. Day mode does not change, and neither do the Picco panels that show gray at night.

![Shakespeare portrait: Night Mode before, Night Mode after, and day](https://raw.githubusercontent.com/MikalaiKryvusha/crosspoint-reader/pr-assets/16-night-mode-images/shakespeare-night.webp)

![Schopenhauer photo: Night Mode before, Night Mode after, and day](https://raw.githubusercontent.com/MikalaiKryvusha/crosspoint-reader/pr-assets/16-night-mode-images/schopenhauer-night.webp)

<details>
<summary>Test pages from <code>test/epubs/test_jpeg_images.epub</code></summary>

![Grayscale and gradient test pages in Night Mode, before and after](https://raw.githubusercontent.com/MikalaiKryvusha/crosspoint-reader/pr-assets/16-night-mode-images/test-pages-night.webp)

</details>

```mermaid
flowchart TD
  P["EPUB page with a picture<br/>Images: Display"] --> N{Night Mode?}
  N -- no --> G["B/W base + gray pass"] --> OK1["4 tones"]
  N -- yes --> C{"Panel shows gray<br/>after an inverted page?"}
  C -- "yes (some Picco panels)" --> G
  C -- "no, before" --> S["gray pass skipped"] --> BAD["both grays are black"]
  C -- "no, after" --> D["picture dithered in the B/W pass"] --> OK2["tones visible"]
```

## Scope Check

- [x] I have read SCOPE.md and ROADMAP.md.
- [x] This PR is **not** a new built-in theme.
- [x] This PR is **not** a new external network connector.
- [x] This PR is **not** an interactive app, writing tool, RSS/news/browser, media playback, or PDF feature.
- [x] The stock firmware does not already handle this well, **and** no other popular CrossPoint fork already does.
- [x] This PR does not touch `freeink-sdk/`, `lib/hal/`, the bootloader, OTA, or recovery code.

## Additional Context

* One condition in `EpubReaderActivity::renderContents`. It asks `grayscaleCapabilities()`, so it follows the SDK if more panels get gray at night.
* The pictures are X4 Pro simulator screenshots. The simulator always draws gray at night, so I made it follow the SDK rule for this test.
* Simulator, before and after: 7 day pages and 2 **Black & White** night pages are identical.
* Small gray text inside a picture becomes lighter, as with **Images: Black & White**.
* Night pages with pictures no longer force a half refresh on the next page. They follow **Refresh Frequency**.
* `x4pro` builds. I could not build `default` (X3/X4) here because of a local PlatformIO problem, so please rely on CI for it. Host tests on my Windows PC: 1109 of 1126 pass. The other 17 do not build or do not run there, and none of them compiles the changed file.
* My X4 Pro runs the same night behavior in my own build. This branch has not been flashed.

---

### AI Usage

Did you use AI tools to help write this code? _**YES**_
