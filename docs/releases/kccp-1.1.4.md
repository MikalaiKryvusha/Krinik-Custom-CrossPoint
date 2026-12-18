[English](#english) · [Русский](#русский)

## English

**KCCP 1.1.4** is the stable release for **Xteink X4 Pro**. Choose the ordinary image unless you want the Mama greeting and sleep settings.

### Changes since RC1

The reader keeps a list of wallpapers and prepares the next image while idle. Pressing Back after an update check returns to System and keeps the frontlight settings.

**Mama** shows a greeting the first time the reader goes to sleep, including by timeout. Put BMP files in `/sleep` on the SD card beforehand. After the greeting, Mama uses that folder even if another sleep mode is selected. The ordinary edition keeps its usual sleep modes.

### Changes since 1.1.3

- **Updates over Wi-Fi.** Select KCCP in Settings → System → Update channel. The ordinary edition looks for an ordinary image, and Mama looks for a Mama image. If the matching image is missing, the reader stays on its current firmware. Selecting the CrossPoint channel lets you install the official firmware.
- **Reading.** An EPUB heading at the foot of a page moves with the start of the paragraph directly after it. Headings and blocks marked to stay with the next paragraph skip the reader's first-line indent. The touch toolbar fits more settings on screen. You can add Settings, File Transfer and Library to the Control Center. Its rotation icon previews the selected angle relative to the open page. Closing the Control Center applies it.
- **Pictures.** The full-screen viewer opens BMP, JPEG and PNG. When enlarging a drawing, it can preserve fine labels and sparse outlines. Picture calibration selects the grayscale drawing path for the detected UC8179 or UC8279 panel controller.
- **Russian interface.** Settings, About and the font browser include the missing Russian translations.
- **Mama edition.** Home displays «Для любимой Мамы». Display → Precise temperature provides the same low-brightness mixing as the ordinary edition.

### Install 1.1.4

| X4 Pro edition | Application image |
|---|---|
| Ordinary | `cp-2.0.0-kccp-1.1.4.bin` |
| Mama | `cp-2.0.0-kccpm-1.1.4.bin` |

**From 1.1.3 or debug4**, copy your edition's file to `/.firmware/` on the SD card and open Settings → System → SD Card Firmware Update. **From RC1 or debug9**, select the KCCP update channel and tap Check for Updates. In About, the version should match the filename without `.bin`.

The application names retain the CrossPoint base version `2.0.0` from the 2.1.0rc source configuration. Both source archives and `SHA256SUMS.txt` are attached. [Project README](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint#english) Unpack the SDK into `freeink-sdk/` inside the firmware source folder.

**Testing.** 1,294 of 1,298 Windows tests passed. Three failed and one was unavailable, as in RC1. Booting these images, sleep timing and photo tones on the physical UC8179 panel remain unverified.

## Русский

**KCCP 1.1.4** — стабильная версия для **Xteink X4 Pro**. Если вам не нужны поздравление и особый режим заставок, выбирайте обычную сборку.

### Что изменилось после RC1

Читалка сохраняет список заставок и во время простоя готовит следующую картинку. После проверки обновлений кнопка «Назад» возвращает в раздел «Система». Настройки подсветки сохраняются.

**Мамина сборка** показывает поздравление при первом переходе в сон, в том числе по таймеру. Заранее положите BMP-файлы в папку `/sleep` на карте. После поздравления читалка берёт заставки из этой папки, даже если в меню выбран другой режим сна. В обычной сборке режимы сна работают по-прежнему.

### Что изменилось с 1.1.3

- **Обновление по Wi-Fi.** В «Настройки → Система → Канал обновлений» можно выбрать KCCP. Обычная прошивка ищет обычную сборку, мамина — мамину. Если своего файла в выпуске нет, читалка остаётся на текущей прошивке. Через канал CrossPoint можно установить официальную прошивку.
- **Чтение.** В EPUB читалка переносит заголовок внизу страницы вместе с началом абзаца, который идёт сразу за ним. Она пропускает отступ первой строки у заголовков и у блоков, которые по разметке книги должны остаться со следующим абзацем. В списках панели чтения помещается больше настроек. В шторку можно добавить кнопки «Настройки», «Передача файлов» и «Библиотека». Значок поворота показывает выбранный поворот относительно открытой страницы. Страница поворачивается при закрытии шторки.
- **Картинки.** Полноэкранный просмотр открывает BMP, JPEG и PNG. При увеличении чертежей лучше сохраняются мелкие подписи и тонкие контуры. Для калибровки картинок прошивка выбирает способ вывода оттенков серого по контроллеру экрана — UC8179 или UC8279.
- **Русский интерфейс.** Добавлены пропущенные переводы в настройках, на экране «Об устройстве» и в каталоге шрифтов.
- **Сборка для мамы.** На главном экране появилась надпись «Для любимой Мамы». В разделе «Настройки → Экран» доступна «Точная температура». На малой яркости тёплый и холодный свет смешиваются так же, как в обычной сборке.

### Как установить 1.1.4

| Сборка для X4 Pro | Файл прошивки |
|---|---|
| Обычная | `cp-2.0.0-kccp-1.1.4.bin` |
| Для мамы | `cp-2.0.0-kccpm-1.1.4.bin` |

Для перехода **с версии 1.1.3 или debug4** скопируйте файл своей сборки в `/.firmware/` на карте и откройте «Настройки → Система → Прошивка с SD карты». Для обновления **с RC1 или debug9** выберите канал KCCP и нажмите «Проверить обновление». После перезагрузки в разделе «Об устройстве» появится имя выбранного файла без `.bin`.

В именах образов указана базовая версия CrossPoint `2.0.0` из конфигурации исходников 2.1.0rc. К выпуску приложены два архива с исходниками и файл контрольных сумм `SHA256SUMS.txt`. [README проекта](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint#russian) Распакуйте SDK в каталог `freeink-sdk/` внутри папки с исходниками прошивки.

**Проверки.** В Windows прошли 1294 из 1298 тестов. Как и в RC1, три завершились с ошибкой, один не собрался. Запуск этих образов на читалках, время перехода в сон и оттенки фотографий на экране UC8179 пока не проверены.
