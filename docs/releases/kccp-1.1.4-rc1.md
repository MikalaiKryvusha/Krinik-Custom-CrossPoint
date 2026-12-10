[English](#english) · [Русский](#русский)

## English

**KCCP 1.1.4 RC1** is the first 1.1.4 release candidate for the **Xteink X4 Pro**, in ordinary and Mama editions. The stable release is [KCCP 1.1.3](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.3).

### Changes since 1.1.3

- **Updates over Wi-Fi.** Select KCCP in Settings → System → Update channel. The ordinary edition looks for an ordinary image, and Mama looks for a Mama image. If the matching image is missing, the reader stays on its current firmware. Selecting the CrossPoint channel lets you install the official firmware.
- **Reading.** An EPUB heading at the foot of a page moves with the start of the paragraph directly after it. Headings and blocks marked to stay with the next paragraph skip the reader's first-line indent. The touch toolbar fits more settings on screen. You can add Settings, File Transfer and Library to the Control Center. Its rotation icon previews the selected angle relative to the open page. Closing the Control Center applies it.
- **Pictures.** The full-screen viewer opens BMP, JPEG and PNG. When enlarging a drawing, it can preserve fine labels and sparse outlines. Picture calibration selects the grayscale drawing path for the detected UC8179 or UC8279 panel controller.
- **Russian interface.** Settings, About and the font browser include the missing Russian translations.
- **Mama edition.** Display → Precise temperature provides the same low-brightness mixing as the ordinary edition.

Both RC1 editions opened About with their own version in the simulator and retained the precise-temperature setting after restart. The UC8179 and UC8279 calibration, Control Center and sleep/wake checks passed in the simulator. The physical X4 Pro Wi-Fi test covered debug8 → debug9. A physical RC1 boot is still unverified. [Test results](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/blob/kccp-1.1.4-rc1/testcases/reports/2026-12-10_114_rc1.md)

### Install RC1

| X4 Pro edition | Application image |
|---|---|
| Ordinary | `cp-2.0.0-kccp-1.1.4-rc1.bin` |
| Mama | `cp-2.0.0-kccpm-1.1.4-rc1.bin` |

**From 1.1.3 or debug4**, copy your edition's file to `/.firmware/` on the SD card and open Settings → System → SD Card Firmware Update. **From debug9**, select the KCCP update channel and tap Check for Updates. In About, the version should match the filename without `.bin`.

The application names retain the CrossPoint base version `2.0.0` from the 2.1.0rc source configuration. Both source archives and `SHA256SUMS.txt` are attached. [Project README](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint#english)

## Русский

**KCCP 1.1.4 RC1** — первый кандидат в выпуск 1.1.4 для **Xteink X4 Pro**. В комплекте две сборки, обычная и для мамы. Стабильная версия — [KCCP 1.1.3](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/tag/kccp-1.1.3).

### Что изменилось с 1.1.3

- **Обновление по Wi-Fi.** В «Настройки → Система → Канал обновлений» можно выбрать KCCP. Обычная прошивка ищет обычную сборку, мамина — мамину. Если своего файла в выпуске нет, читалка остаётся на текущей прошивке. Через канал CrossPoint можно установить официальную прошивку.
- **Чтение.** В EPUB читалка переносит заголовок внизу страницы вместе с началом абзаца, который идёт сразу за ним. Она пропускает отступ первой строки у заголовков и у блоков, которые по разметке книги должны остаться со следующим абзацем. В списках панели чтения помещается больше настроек. В шторку можно добавить кнопки «Настройки», «Передача файлов» и «Библиотека». Значок поворота показывает выбранный поворот относительно открытой страницы. Страница поворачивается при закрытии шторки.
- **Картинки.** Полноэкранный просмотр открывает BMP, JPEG и PNG. При увеличении чертежей лучше сохраняются мелкие подписи и тонкие контуры. Для калибровки картинок прошивка выбирает способ вывода оттенков серого по контроллеру экрана — UC8179 или UC8279.
- **Русский интерфейс.** Добавлены пропущенные переводы в настройках, на экране «Об устройстве» и в каталоге шрифтов.
- **Сборка для мамы.** В разделе «Настройки → Экран» доступна «Точная температура». На малой яркости тёплый и холодный свет смешиваются так же, как в обычной сборке.

В симуляторе обе сборки RC1 показали свой номер в разделе «Об устройстве» и сохранили настройку «Точная температура» после перезапуска. Для UC8179 и UC8279 в симуляторе проверены калибровка, шторка и выход из сна. На физической читалке X4 Pro проверен переход по Wi-Fi с debug8 на debug9. Запуск RC1 на самой читалке пока не проверялся. [Результаты проверок](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/blob/kccp-1.1.4-rc1/testcases/reports/2026-12-10_114_rc1.md)

### Как установить RC1

| Сборка для X4 Pro | Файл прошивки |
|---|---|
| Обычная | `cp-2.0.0-kccp-1.1.4-rc1.bin` |
| Для мамы | `cp-2.0.0-kccpm-1.1.4-rc1.bin` |

Для перехода **с версии 1.1.3 или debug4** скопируйте файл своей сборки в `/.firmware/` на карте и откройте «Настройки → Система → Прошивка с SD карты». Для обновления **с debug9** выберите канал KCCP и нажмите «Проверить обновление». После перезагрузки в разделе «Об устройстве» появится имя выбранного файла без `.bin`.

В именах образов указана базовая версия CrossPoint `2.0.0` из конфигурации исходников 2.1.0rc. К выпуску приложены два архива с исходниками и файл контрольных сумм `SHA256SUMS.txt`. [README проекта](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint#russian)
