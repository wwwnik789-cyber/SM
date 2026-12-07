# W-ПРОЕКТ — бренд-кит

Полная векторная айдентика на основе приложенного JPEG: знак **W** (латиница), цветовая система, логотипы, паттерны, иконки, печатные и digital-носители.

**Состав:** 39 нумерованных SVG-носителей `01–39` + обзор `00` (всего 40 SVG), 24 PNG и 1 многослойный ICO для соцсетей/сайта, 40 PNG-превью, исходный JPEG, аудит векторизации, QA-отчёт, README и 5 ZIP-архивов.

## Быстрое скачивание

Прямые ссылки на архивы (GitHub Raw, скачивание без открытия SVG в браузере):

- [Полный бренд-кит W-ПРОЕКТ](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-brand-all.zip)
- [Мастер-логотипы, SVG 00–09 и 39](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-logos-vector.zip)
- [Бесшовные паттерны и 16 иконок, SVG 10–13](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-patterns-icons.zip)
- [Печать и производство, SVG 14–24](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-print-production.zip)
- [Social / Web, SVG 25–38 + PNG/ICO](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-social-web-brand.zip)

## Исходный знак и точность

- Исходник: `source-logo-original.jpeg`.
- Точный контурный референс: `39-original-jpeg-vector-reference.svg`.
- Мастер-знак: `03-logo-symbol-color.svg`.
- Цвета определены по исходнику: **W NAVY `#061581`**, **W CYAN `#4DC6F7`**.
- Пиксельное совпадение векторизации с JPEG на области исходной надписи: **99,60 %**.
- IoU по цветовым маскам: NAVY **99,04 %**, CYAN **94,27 %**, белый фон **99,62 %**.
- Подробные метрики: `vectorization-audit.json`; контрольный crop: `source-logo-crop-reference.png`.

В проекте используется латинская **W**. Все надписи в SVG переведены в кривые: внешние шрифты, изображения и сетевые ресурсы не требуются.

## Базовая система

| Назначение | Значение |
|---|---|
| Основной цвет | W NAVY `#061581` / RGB 6 21 129 |
| Акцентный цвет | W CYAN `#4DC6F7` / RGB 77 198 247 |
| Тёмный фон | DEEP `#070C22` |
| Светлый фон | ICE `#F5FAFF` |
| Дополнительный голубой | SKY `#EAF6FE` |
| Текст на светлом | INK `#080E2A` |
| Заголовки | Unbounded, Bold / SemiBold |
| Основной текст | Manrope, Regular / Medium / SemiBold |
| Охранное поле | X = 1/4 ширины знака W с каждой стороны |
| Минимальный знак | 24 px по высоте |
| Минимальный горизонтальный логотип | 240 px по ширине |

Логотип масштабируется только пропорционально. Нельзя менять местами NAVY/CYAN, растягивать знак, добавлять обводку, тень, свечение или помещать элементы внутрь охранного поля.

## Состав SVG

| Файл | Носитель |
|---|---|
| `00-brand-kit-overview.svg` | Общая обзорная карта комплекта |
| `01-logo-horizontal-dark.svg` | Горизонтальный логотип для светлых фонов |
| `02-logo-horizontal-white.svg` | Горизонтальный логотип для тёмных фонов |
| `03-logo-symbol-color.svg` | Основной цветной знак W |
| `04-logo-symbol-mono.svg` | NAVY, белый и CYAN монохромные знаки |
| `05-logo-vertical-lockups.svg` | Две вертикальные версии логотипа |
| `06-logo-construction-clearspace.svg` | Конструкция, охранное поле, минимальные размеры |
| `07-logo-variations-12.svg` | 12 вариантов логотипа |
| `08-colors-typography.svg` | Палитра, Unbounded/Manrope, UI-примеры |
| `09-graphic-elements-kit.svg` | Масштабные W, рамки, разделители, элементы паттерна |
| `10-pattern-w-dark-seamless.svg` | Тёмный бесшовный тайл 600×600 мм |
| `11-pattern-w-light-seamless.svg` | Светлый бесшовный тайл 600×600 мм |
| `12-pattern-w-ribbon-seamless.svg` | Ленточный бесшовный тайл 600×600 мм |
| `13-service-icons-16.svg` | 16 иконок проектного процесса |
| `14-stationery-business-cards.svg` | Визитки 90×50 мм, тёмная/светлая, лицо/оборот |
| `15-print-letterhead-envelope.svg` | Фирменный бланк A4 и конверт DL |
| `16-badges-stickers-lanyards.svg` | Бейджи, стикеры, ланьярд |
| `17-presentation-folder-notebook.svg` | Папка A4, блокнот A5, ручка |
| `18-brand-frames-dividers.svg` | Рамки 16:9, 1:1, 4:5, lower thirds, разделители |
| `19-signage-wayfinding.svg` | Вывеска ресепшн, направления, номера помещений |
| `20-stand-backdrop-5x3.svg` | Задник стенда 1500×900 мм |
| `21-rollup-banner-85x200.svg` | Ролл-ап 850×2000 мм |
| `22-presswall-step-repeat.svg` | Пресс-волл 1200×800 мм, повтор логотипов |
| `23-cnc-signage-contours.svg` | ЧПУ-контуры и гравировка, 1:1 мм |
| `24-brand-guidelines-summary.svg` | Краткий бренд-гайд |
| `25-social-web-overview.svg` | Обзор digital-носителей |
| `26-vk-avatar-1000.svg` | VK avatar, 1000×1000 |
| `27-vk-cover-1590x530.svg` | VK cover, 1590×530 + скрытая safe-zone |
| `28-vk-post-1080.svg` | VK post, 1080×1080 |
| `29-vk-story-1080x1920.svg` | VK story, 1080×1920 + скрытая safe-zone |
| `30-pinterest-avatar-1000.svg` | Pinterest avatar, 1000×1000 |
| `31-pinterest-cover-1600x900.svg` | Pinterest cover, 1600×900 + скрытая safe-zone |
| `32-pinterest-pin-1000x1500.svg` | Pinterest Pin, 1000×1500 |
| `33-pinterest-board-covers-600.svg` | 4 обложки Pinterest boards, по 600×600 |
| `34-website-home-desktop.svg` | Главная страница desktop, 1440×1760 |
| `35-website-home-mobile.svg` | Главная страница mobile, 390×844 |
| `36-website-og-1200x630.svg` | Open Graph, 1200×630 |
| `37-web-favicon-512.svg` | Favicon, 512×512 |
| `38-email-signature-template.svg` | Email-подпись, 1200×400 |
| `39-original-jpeg-vector-reference.svg` | Точная векторизация исходной надписи JPEG |

## PNG/ICO для соцсетей и сайта

Каталог `social-web-png/`:

- VK: аватар 1000/512, обложка 1590×530, отдельная safe-zone 1196×400, пост 1080×1080, story 1080×1920.
- Pinterest: аватар 1000/512, обложка 1600×900, Pin 1000×1500, Idea Pin 1080×1920, четыре обложки досок 600×600.
- Сайт: desktop 1440×1760, mobile 390×844 и 780×1688 @2x, Open Graph 1200×630.
- Иконки: PNG 512/192, Apple Touch Icon 180, `website-favicon.ico` с размерами 16/32/48/64/128/256.
- Email: подпись 1200×400 и 600×200.

Фактические размеры перечислены в `social-web-png/export-manifest.json`.

## Печать и производство

- SVG `20–23` имеют физические размеры в миллиметрах и viewBox 1:1 в миллиметровых единицах.
- SVG `10–12` — квадратные бесшовные тайлы 600×600 мм. При повторении 2×2 швы отсутствуют; метрики в `qa-report.json`.
- В `23-cnc-signage-contours.svg`: красный `#E3060F` — рез `0,35 мм`; синий `#0077CC` — гравировка; табличка 460×440 мм, 4 отверстия Ø10 мм.
- Скрытые направляющие `guides-*` (`display:none`) обозначают безопасные зоны digital/печати и не выводятся на печать.
- Перед типографской печатью выполните стандартную prepress-проверку: CMYK-профиль, вылеты, припуски под резку/фальцовку и требования конкретного подрядчика.

## Технический контроль

`qa-report.json` фиксирует:

- 40/40 SVG успешно разобраны как XML;
- нет дублирующихся ID, битых внутренних ссылок, live text и внешних ресурсов;
- все тексты переведены в кривые;
- 24 PNG и ICO открываются, размеры соответствуют манифесту;
- 40 превью созданы;
- физические размеры печатных носителей соответствуют заявленным;
- бесшовные паттерны проходят проверку границ.

Каталог `previews/` предназначен для быстрого просмотра и не заменяет исходные SVG.

## Прямые ссылки на основные SVG

Базовый URL: `https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/`

- [00 — обзор бренд-кита](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/00-brand-kit-overview.svg)
- [03 — цветной знак W](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/03-logo-symbol-color.svg)
- [07 — 12 вариаций](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/07-logo-variations-12.svg)
- [24 — краткий бренд-гайд](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/24-brand-guidelines-summary.svg)
- [25 — Social/Web overview](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/25-social-web-overview.svg)
- [34 — сайт desktop](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/34-website-home-desktop.svg)
- [35 — сайт mobile](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/35-website-home-mobile.svg)
- [39 — исходная надпись JPEG, векторный референс](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/39-original-jpeg-vector-reference.svg)
