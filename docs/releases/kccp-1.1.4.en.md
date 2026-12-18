<p align="center">
  <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint"><img src="https://raw.githubusercontent.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/6a595388f8cce9204b6034950868fcdcdf9d70c2/docs/releases/art/kccp-1.1.4.svg" width="960" alt="Krinik Custom CrossPoint 1.1.4"></a>
</p>

<h3 align="center"><em>Krinik Custom CrossPoint 1.1.4 · Xteink X4 Pro · CrossPoint 2.1.0rc</em></h3>

## English

<p align="center">
  <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccp-1.1.4.bin"><img src="https://raw.githubusercontent.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/6a595388f8cce9204b6034950868fcdcdf9d70c2/docs/releases/art/kccp-en.svg" width="274" alt="Download standard edition"></a>
  &nbsp;
  <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccpm-1.1.4.bin"><img src="https://raw.githubusercontent.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/6a595388f8cce9204b6034950868fcdcdf9d70c2/docs/releases/art/kccpm-en.svg" width="274" alt="Download Mama edition"></a>
</p>

<p align="center"><a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/raw/kccp-1.1.4/РУКОВОДСТВО.epub">Guide in Russian · EPUB</a> · <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/blob/kccp-1.1.4/README.md#english">README</a> · <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/SHA256SUMS.txt">SHA-256</a></p>

<p align="center"><i>❤️ Dedicated to my mother, Sofia Fadeevna Kryvusha — a great reader and lover of books, who gave me my love of reading.</i></p>

### ❤️ Which edition to choose

**Standard edition** keeps your chosen sleep mode. Choose it for the new features without the greeting.

**Mama edition** displays «Для любимой Мамы» on the Home screen. The first time the reader goes to sleep, even by timeout, it shows a greeting. Put BMP photos in `/sleep` on the SD card beforehand. After the greeting the reader uses that folder regardless of the selected sleep mode.

Both editions include Precise temperature for finer control of warm and cool light at low brightness.

### ✨ What’s new in KCCP 1.1.4

**Since RC1** the reader keeps a list of wallpapers and prepares the next one while idle. After an update check, Back returns to System and keeps the frontlight settings.

**If you’re upgrading from 1.1.3**

- **Reading.** An EPUB heading at the foot of a page moves with the start of the paragraph directly after it. Headings and blocks marked to stay with the next paragraph skip the reader's first-line indent. The touch toolbar fits more settings on screen. You can add Settings, File Transfer and Library to the Control Center. Its rotation icon previews the selected angle relative to the open page. Closing the Control Center applies it.
- **Pictures.** The full-screen viewer opens BMP, JPEG and PNG. When enlarging a drawing, it can preserve fine labels and sparse outlines. Picture calibration selects the grayscale drawing path for the detected UC8179 or UC8279 panel controller.
- **Russian interface.** Settings, About and the font browser include the missing Russian translations.

### 📶 Wi-Fi updates

Select KCCP in Settings → System → Update channel. The ordinary edition looks for an ordinary image, and Mama looks for a Mama image. If the matching image is missing, the reader stays on its current firmware. Selecting the CrossPoint channel lets you install the official firmware.

### 📦 Installation

**From 1.1.3 or debug4**, copy your edition's file to `/.firmware/` on the SD card and open Settings → System → SD Card Firmware Update. **From RC1 or debug9**, select the KCCP update channel and tap Check for Updates. In About, the version should match the filename without `.bin`.

| X4 Pro edition | Application image |
|---|---|
| Ordinary | [`cp-2.0.0-kccp-1.1.4.bin`](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccp-1.1.4.bin) |
| Mama | [`cp-2.0.0-kccpm-1.1.4.bin`](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccpm-1.1.4.bin) |

<details>
<summary>Source code and test results</summary>

The application names retain the CrossPoint base version `2.0.0` from the 2.1.0rc source configuration. Both source archives and `SHA256SUMS.txt` are attached. Unpack the SDK into `freeink-sdk/` inside the firmware source folder.

[CrossPoint Reader](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/crosspoint-reader-kccp-1.1.4-src.tar.gz) · [FreeInk SDK](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/freeink-sdk-kccp-1.1.4-src.tar.gz) · [Test report](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/blob/kccp-1.1.4/testcases/reports/2026-12-19_114.md)

**Testing.** 1,294 of 1,298 Windows tests passed. Three failed and one was unavailable, as in RC1. Booting these images, sleep timing and photo tones on the physical UC8179 panel remain unverified.

</details>
