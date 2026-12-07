# SM-Production — сайт 2026

Редизайн и полная пересборка сайта [sm-production.ru](https://sm-production.ru) (производство, изготовление и монтаж рекламных стендов, оформление мероприятий) на **React + Vite + Tailwind CSS v4 + Motion** в трендах 2026 года.

## Что внутри

**~45 страниц** (роуты): главная, каталог услуг (16) и страницы каждой услуги, производство (6 направлений), портфолио (12 кейсов) и страницы кейсов, процессы, калькулятор, аренда, SM-Media, B2B, о компании, команда, блог (10 статей) и статьи, отзывы, FAQ, материалы, вакансии, контакты, политика, карта сайта, 404.

### Тренды 2026
- **Bento-grid** раскладки и модульные карточки
- **Тёмная тема по умолчанию** + светлая (переключатель, сохраняется)
- **Glassmorphism 2.0** — только навигация и оверлеи
- **Кинетическая типографика** (Unbounded + Manrope, пословное появление заголовков)
- **Scroll-driven анимации**, sticky-элементы, scroll-progress, marquee-строки
- **«Перелистывание» страниц** — акцентная шторка при смене маршрута + spring-переходы
- **Таймлайн** процессов с прогресс-линией по скроллу
- Micro-interactions (sheen-кнопки, card-hover, cursor-glow), noise-оверлей
- Доступность: `prefers-reduced-motion`, aria-атрибуты, фокус-стили
- AI-readability: `llms.txt`, JSON-LD (LocalBusiness), `sitemap.xml`, `robots.txt`

### Фишки, которых не было на исходнике
- **Калькулятор-конструктор фотозоны** с живым SVG-предпросмотром в пропорциях и мгновенной сметой
- **Командная палитра** поиска по всему сайту (Ctrl/Cmd + K)
- **Мастер заявки** в 3 шага с валидацией
- Фильтры портфолио/услуг/отзывов/блога, поиск по статьям и FAQ
- Прелоадер, cookie-баннер, «наверх», тосты, карта сайта
- Энциклопедия материалов, таймлайн истории компании, вакансии

## Запуск

```bash
npm install
npm run dev      # http://localhost:5173
npm run build    # прод-сборка в dist/
npm run preview  # превью прод-сборки
node scripts/smoke.mjs  # SSR-смоук всех маршрутов
```

## Деплой на Vercel через GitHub

1. Запушьте репозиторий на GitHub (ветка `main`).
2. В Vercel: **Add New → Project** → импортируйте репозиторий.
3. Framework Preset: **Vite** (подхватывается из `vercel.json`: build `npm run build`, output `dist`).
4. SPA-роутинг уже настроен: `vercel.json` содержит rewrite `/(.*) → /index.html`.
5. Каждый пуш в `main` = продакшн-деплой, другие ветки = preview.

## Структура

```
src/
  components/  layout (шапка с мега-меню, футер, оверлеи) · ui · блоки
  data/        контент, перенесённый и адаптированный с исходного сайта
  lib/         pricing (формулы калькулятора), search, store (тема/модалки)
  pages/       25 компонентов страниц
public/media/  изображения проектов
```

Тексты и структура адаптированы с исходного сайта sm-production.ru. Изображения — сгенерированные визуальные заглушки в фирменной стилистике.

## Бренд-кит W-ПРОЕКТ

В каталоге [`w-proekt-brand/`](w-proekt-brand/) собрана отдельная айдентика **W-ПРОЕКТ** на основе приложенного логотипа: 40 SVG (включая обзор), 24 PNG + ICO, исходный JPEG, превью, QA и пять архивов.

- [Скачать полный бренд-кит W-ПРОЕКТ (ZIP)](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-brand-all.zip)
- [README и состав комплекта](w-proekt-brand/README.md)
- [Мастер-логотипы (ZIP)](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-logos-vector.zip)
- [Social / Web (ZIP)](https://raw.githubusercontent.com/wwwnik789-cyber/SM/arena/b5949c73-sm/w-proekt-brand/w-proekt-social-web-brand.zip)
