<p align="center">
  <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint"><img src="https://raw.githubusercontent.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/6a595388f8cce9204b6034950868fcdcdf9d70c2/docs/releases/art/kccp-1.1.4.svg" width="960" alt="Krinik Custom CrossPoint 1.1.4"></a>
</p>

<h3 align="center"><em>Krinik Custom CrossPoint 1.1.4 · Xteink X4 Pro · CrossPoint 2.1.0rc</em></h3>

## Русский

<p align="center">
  <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccp-1.1.4.bin"><img src="https://raw.githubusercontent.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/6a595388f8cce9204b6034950868fcdcdf9d70c2/docs/releases/art/kccp-ru.svg" width="274" alt="Скачать обычную сборку"></a>
  &nbsp;
  <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccpm-1.1.4.bin"><img src="https://raw.githubusercontent.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/6a595388f8cce9204b6034950868fcdcdf9d70c2/docs/releases/art/kccpm-ru.svg" width="274" alt="Скачать сборку для мамы"></a>
</p>

<p align="center"><a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/raw/kccp-1.1.4/РУКОВОДСТВО.epub">Руководство в EPUB</a> · <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/blob/kccp-1.1.4/README.md#russian">README</a> · <a href="https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/SHA256SUMS.txt">SHA-256</a></p>

<p align="center"><i>❤️ Проект посвящён моей маме — Кривуше Софии Фадеевне, очень большому читателю-книголюбу, которая привила мне любовь к чтению книг.</i></p>

### ❤️ Чем отличаются сборки

**Обычная сборка** сохраняет выбранный вами режим сна. Если вам нужна только прошивка с новыми функциями, скачайте её.

**Сборка для мамы** встречает надписью «Для любимой Мамы» на главном экране. При первом переходе в сон, в том числе по таймеру, читалка показывает поздравление. Заранее положите фотографии в формате BMP в папку `/sleep` на карте. После поздравления читалка берёт заставки из этой папки при любом выбранном режиме сна.

В обеих сборках есть «Точная температура». На малой яркости эта настройка помогает точнее подобрать сочетание тёплого и холодного света.

### ✨ Что нового в KCCP 1.1.4

**После RC1** читалка сохраняет список заставок и во время простоя готовит следующую картинку. После проверки обновлений кнопка «Назад» возвращает в раздел «Система» и сохраняет настройки подсветки.

**Если вы переходите с 1.1.3**

- **Чтение.** В EPUB читалка переносит заголовок внизу страницы вместе с началом абзаца, который идёт сразу за ним. Она пропускает отступ первой строки у заголовков и у блоков, которые по разметке книги должны остаться со следующим абзацем. В списках панели чтения помещается больше настроек. В шторку можно добавить кнопки «Настройки», «Передача файлов» и «Библиотека». Значок поворота показывает выбранный поворот относительно открытой страницы. Страница поворачивается при закрытии шторки.
- **Картинки.** Полноэкранный просмотр открывает BMP, JPEG и PNG. При увеличении чертежей лучше сохраняются мелкие подписи и тонкие контуры. Для калибровки картинок прошивка выбирает способ вывода оттенков серого по контроллеру экрана — UC8179 или UC8279.
- **Русский интерфейс.** Добавлены пропущенные переводы в настройках, на экране «Об устройстве» и в каталоге шрифтов.

### 📶 Обновление по Wi-Fi

В «Настройки → Система → Канал обновлений» можно выбрать KCCP. Обычная прошивка ищет обычную сборку, мамина — мамину. Если своего файла в выпуске нет, читалка остаётся на текущей прошивке. Через канал CrossPoint можно установить официальную прошивку.

### 📦 Как установить прошивку

Для перехода **с версии 1.1.3 или debug4** скопируйте файл своей сборки в `/.firmware/` на карте и откройте «Настройки → Система → Прошивка с SD карты». Для обновления **с RC1 или debug9** выберите канал KCCP и нажмите «Проверить обновление». После перезагрузки в разделе «Об устройстве» появится имя выбранного файла без `.bin`.

| Сборка для X4 Pro | Файл прошивки |
|---|---|
| Обычная | [`cp-2.0.0-kccp-1.1.4.bin`](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccp-1.1.4.bin) |
| Для мамы | [`cp-2.0.0-kccpm-1.1.4.bin`](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/cp-2.0.0-kccpm-1.1.4.bin) |

<details>
<summary>Исходники и результаты проверок</summary>

В именах образов указана базовая версия CrossPoint `2.0.0` из конфигурации исходников 2.1.0rc. К выпуску приложены два архива с исходниками и файл контрольных сумм `SHA256SUMS.txt`. Распакуйте SDK в каталог `freeink-sdk/` внутри папки с исходниками прошивки.

[CrossPoint Reader](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/crosspoint-reader-kccp-1.1.4-src.tar.gz) · [FreeInk SDK](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/releases/download/kccp-1.1.4/freeink-sdk-kccp-1.1.4-src.tar.gz) · [Отчёт о проверках](https://github.com/MikalaiKryvusha/Krinik-Custom-CrossPoint/blob/kccp-1.1.4/testcases/reports/2026-12-19_114.md)

**Проверки.** В Windows прошли 1294 из 1298 тестов. Как и в RC1, три завершились с ошибкой, один не собрался. Запуск этих образов на читалках, время перехода в сон и оттенки фотографий на экране UC8179 пока не проверены.

</details>
