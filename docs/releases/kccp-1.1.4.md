# KCCP 1.1.4 · Xteink X4 Pro

## English

Highlights since KCCP 1.1.3

- **Updates.** Settings → System lets you select the KCCP or CrossPoint channel. KCCP selects the image for your edition and offers it when it is newer. The CrossPoint channel offers the official firmware and identifies the switch before installation.
- **Pictures.** The full-screen viewer opens BMP as well as JPEG and PNG. When enlarging a drawing, it can preserve fine labels and sparse outlines. Picture calibration selects the grayscale drawing path for the detected UC8179 or UC8279 controller.
- **Reading.** A heading at the bottom of a page moves with the start of the next paragraph. The reader skips the first-line indent on headings and on blocks the book marks to stay with the next paragraph. More settings fit on the touch toolbar. The orientation button in the shade previews the selected rotation relative to the open page. Closing the shade applies it.
- **Russian interface.** Settings, About and the font browser include the missing Russian translations.
- **Mama edition.** The Home screen includes «Для любимой Мамы». Display → Precise temperature now provides the same low-brightness mixing as the ordinary edition.

| X4 Pro edition | SD or OTA application image |
|---|---|
| Ordinary | `cp-2.0.0-kccp-1.1.4.bin` |
| Mama | `cp-2.0.0-kccpm-1.1.4.bin` |

To upgrade from KCCP 1.1.3, copy the file to `/.firmware/` on the SD card and open the SD firmware update in Settings → System. Both images carry the CrossPoint base version `2.0.0` from the 2.1.0rc source configuration. The package includes both source archives and `SHA256SUMS.txt`.

## Русский

Основные изменения с KCCP 1.1.3

- **Обновления.** В разделе «Настройки → Система» можно выбрать канал KCCP или CrossPoint. Канал KCCP предлагает более новую прошивку для вашего варианта сборки. Канал CrossPoint предлагает официальную прошивку и предупреждает о переходе перед установкой.
- **Картинки.** Полноэкранный просмотр открывает BMP, JPEG и PNG. При увеличении чертежей лучше сохраняются мелкие подписи и тонкие контуры. Для калибровки картинок прошивка выбирает способ вывода оттенков серого по контроллеру экрана — UC8179 или UC8279.
- **Чтение.** Читалка переносит заголовок внизу страницы вместе с началом следующего абзаца. Она пропускает отступ первой строки у заголовков и у блоков, которые по разметке книги должны остаться со следующим абзацем. В списках панели чтения помещается больше настроек. Значок в шторке показывает выбранный поворот относительно открытой страницы. Страница поворачивается при закрытии шторки.
- **Русский интерфейс.** Добавлены пропущенные переводы в настройках, на экране «Об устройстве» и в каталоге шрифтов.
- **Сборка для мамы.** На домашнем экране есть пункт «Для любимой Мамы». В разделе «Настройки → Экран» доступна «Точная температура». На малой яркости тёплый и холодный свет смешиваются так же, как в обычной сборке.

| Сборка для X4 Pro | Файл для SD-карты или обновления по воздуху |
|---|---|
| Обычная | `cp-2.0.0-kccp-1.1.4.bin` |
| Для мамы | `cp-2.0.0-kccpm-1.1.4.bin` |

Для перехода с KCCP 1.1.3 скопируйте выбранный файл в `/.firmware/` на карте и откройте «Настройки → Система → Прошивка с SD карты». Обе сборки носят базовую версию CrossPoint `2.0.0` из конфигурации исходников 2.1.0rc. В комплект входят два архива с исходниками и файл контрольных сумм `SHA256SUMS.txt`.
