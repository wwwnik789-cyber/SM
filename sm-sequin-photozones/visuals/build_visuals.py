#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Сборка чистых фотореалистичных концептов и рекламных макетов SM-Production.

Запуск из корня репозитория:
    python3 sm-sequin-photozones/visuals/build_visuals.py

Исходники — AI-концепты, а не фотографии реализованных проектов.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source"
OUT_REAL = ROOT / "realistic"
OUT_ADS = ROOT / "ads"
FONTS = ROOT / "fonts"
OUT_REAL.mkdir(exist_ok=True)
OUT_ADS.mkdir(exist_ok=True)

OBSIDIAN = (9, 7, 15)
OBSIDIAN_SOFT = (20, 15, 32)
WHITE = (246, 244, 239)
GOLD = (245, 194, 73)
PURPLE = (173, 114, 255)
MUTED = (211, 205, 222)

F_UNBOUNDED = {
    500: FONTS / "unbounded-cyrillic-500-normal.woff2",
    600: FONTS / "unbounded-cyrillic-600-normal.woff2",
    700: FONTS / "unbounded-cyrillic-700-normal.woff2",
}
F_MANROPE = {
    400: FONTS / "manrope-cyrillic-400-normal.woff2",
    500: FONTS / "manrope-cyrillic-500-normal.woff2",
    600: FONTS / "manrope-cyrillic-600-normal.woff2",
    700: FONTS / "manrope-cyrillic-700-normal.woff2",
}
_font_cache = {}

def font(kind, size, weight=600):
    key = (kind, size, weight)
    if key not in _font_cache:
        path = (F_UNBOUNDED if kind == "display" else F_MANROPE)[weight]
        _font_cache[key] = ImageFont.truetype(str(path), size=size)
    return _font_cache[key]

def text_bbox(draw, text, f):
    return draw.textbbox((0, 0), text, font=f)

def text_size(draw, text, f):
    b = text_bbox(draw, text, f)
    return b[2] - b[0], b[3] - b[1]

def fit_font(draw, text, kind, max_width, start, min_size=18, weight=600):
    size = start
    while size > min_size:
        f = font(kind, size, weight)
        if text_size(draw, text, f)[0] <= max_width:
            return f
        size -= 2
    return font(kind, min_size, weight)

def wrap_lines(draw, text, f, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        candidate = word if not line else line + " " + word
        if text_size(draw, candidate, f)[0] <= max_width:
            line = candidate
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

def draw_lines(draw, xy, lines, f, fill, line_gap=12, anchor_top=True):
    x, y = xy
    for line in lines:
        draw.text((x, y), line, font=f, fill=fill)
        b = text_bbox(draw, line, f)
        y += (b[3] - b[1]) + line_gap
    return y

def cover_crop(im, w, h, focus_x=0.5, focus_y=0.5):
    """Кадрирование без искажений; focus 0..1."""
    src_ratio = im.width / im.height
    dst_ratio = w / h
    if src_ratio > dst_ratio:
        new_w = round(im.height * dst_ratio)
        max_left = im.width - new_w
        left = round(max_left * focus_x)
        box = (left, 0, left + new_w, im.height)
    else:
        new_h = round(im.width / dst_ratio)
        max_top = im.height - new_h
        top = round(max_top * focus_y)
        box = (0, top, im.width, top + new_h)
    return im.crop(box).resize((w, h), Image.Resampling.LANCZOS)

def gradient(size, direction="bottom", strength=230, power=1.5):
    w, h = size
    if direction in ("bottom", "top"):
        a = Image.linear_gradient("L").resize((1, h)).resize(size)
        if direction == "top":
            a = a.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    else:
        a = Image.linear_gradient("L").resize((w, 1)).resize(size)
        if direction == "left":
            a = a.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    a = a.point(lambda p: round(strength * ((p / 255) ** power)))
    layer = Image.new("RGBA", size, OBSIDIAN + (0,))
    layer.putalpha(a)
    return layer

def darken(im, opacity=70):
    layer = Image.new("RGBA", im.size, OBSIDIAN + (opacity,))
    return Image.alpha_composite(im.convert("RGBA"), layer)

def label(draw, text, x, y, f=None, fill=WHITE, bg=(9, 7, 15, 190), pad=16, stroke=None):
    f = f or font("body", 22, 600)
    b = text_bbox(draw, text, f)
    tw, th = b[2] - b[0], b[3] - b[1]
    rect = (x, y, x + tw + pad * 2, y + th + pad * 2)
    draw.rounded_rectangle(rect, radius=12, fill=bg, outline=stroke, width=1 if stroke else 0)
    draw.text((x + pad, y + pad - b[1]), text, font=f, fill=fill)
    return rect[3]

def cta(draw, text, x, y, max_width, f=None, accent=GOLD):
    f = f or font("body", 27, 600)
    b = text_bbox(draw, text, f)
    tw, th = b[2] - b[0], b[3] - b[1]
    h = th + 34
    draw.rounded_rectangle((x, y, x + max_width, y + h), radius=14, fill=accent)
    draw.text((x + 22, y + 17 - b[1]), text, font=f, fill=OBSIDIAN)
    return y + h

def signature(im, x, y, scale=1.0, compact=False):
    """Локап: официальный куб SM + надпись в фирменной палитре."""
    logo = Image.open(ROOT / "sm-logo-white.png").convert("RGBA")
    # Верхняя кубическая часть официального мастер-логотипа, без нижнего вордмарка.
    mark = logo.crop((140, 96, 975, 530))
    alpha_box = mark.getchannel("A").getbbox()
    if alpha_box:
        mark = mark.crop(alpha_box)
    mh = round((54 if compact else 66) * scale)
    mw = round(mark.width * mh / mark.height)
    mark = mark.resize((mw, mh), Image.Resampling.LANCZOS)

    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    layer.alpha_composite(mark, (round(x), round(y)))
    d = ImageDraw.Draw(layer)
    tx = x + mw + round(16 * scale)
    f1 = font("display", round(29 * scale), 700)
    f2 = font("body", round(23 * scale), 600)
    d.text((tx, y - 1), "SM", font=f1, fill=GOLD)
    smw = text_size(d, "SM", f1)[0]
    d.text((tx + smw + round(8 * scale), y + round(4 * scale)), "PRODUCTION", font=f2, fill=WHITE)
    if not compact:
        f3 = font("body", round(12 * scale), 500)
        d.text((tx + 2, y + mh - round(15 * scale)), "EVENT  ·  BRANDING  ·  DECOR", font=f3, fill=MUTED)
    return Image.alpha_composite(im.convert("RGBA"), layer)

def save_jpg(im, path, quality=92):
    im.convert("RGB").save(path, "JPEG", quality=quality, subsampling=0, optimize=True, progressive=True)

def save_clean():
    specs = [
        ("01-hero-wide.jpg", "01-hero-wide-1920x1080.jpg", 1920, 1080, 0.56, 0.50),
        ("02-classic-gold.jpg", "02-classic-gold-1200x1500.jpg", 1200, 1500, 0.52, 0.48),
        ("03-reversible-wave.jpg", "03-reversible-wave-1400x1400.jpg", 1400, 1400, 0.52, 0.50),
        ("04-pixel-brand.jpg", "04-pixel-brand-1600x1200.jpg", 1600, 1200, 0.53, 0.48),
        ("05-arch-rose.jpg", "05-arch-rose-1200x1500.jpg", 1200, 1500, 0.52, 0.48),
        ("06-light-detail.jpg", "06-light-detail-1800x1200.jpg", 1800, 1200, 0.50, 0.52),
        ("07-video-360.jpg", "07-video-360-1400x1400.jpg", 1400, 1400, 0.50, 0.50),
    ]
    manifest = []
    for src, dst, w, h, fx, fy in specs:
        im = Image.open(SRC / src).convert("RGB")
        out = cover_crop(im, w, h, fx, fy)
        save_jpg(out, OUT_REAL / dst, 93)
        manifest.append({"file": f"realistic/{dst}", "size": [w, h], "source": f"source/{src}", "type": "photorealistic AI concept"})
    return manifest

def base_ad(src, w, h, focus_x=0.5, focus_y=0.5):
    im = Image.open(SRC / src).convert("RGB")
    return cover_crop(im, w, h, focus_x, focus_y).convert("RGBA")

def make_telegram():
    im = base_ad("01-hero-wide.jpg", 1600, 900, 0.57, 0.48)
    im = Image.alpha_composite(im, gradient(im.size, "left", 245, 1.25))
    im = Image.alpha_composite(im, gradient(im.size, "bottom", 125, 1.8))
    im = signature(im, 66, 48, 0.90)
    d = ImageDraw.Draw(im)
    label(d, "8 ФОРМАТОВ · ПРОИЗВОДСТВО И МОНТАЖ", 68, 166, font("body", 21, 600), GOLD, (9, 7, 15, 165), 14)
    f = font("display", 67, 700)
    y = draw_lines(d, (68, 262), ["ФОТОЗОНЫ", "С ПАЙЕТКАМИ"], f, WHITE, 14)
    f2 = font("body", 30, 500)
    draw_lines(d, (72, y + 24), ["Свет, движение и фактура —", "в каждом кадре вашего события."], f2, MUTED, 12)
    cta(d, "ОБСУДИТЬ ПРОЕКТ  ·  +7 (495) 799-00-19", 70, 742, 690, font("body", 24, 700))
    d.text((70, 846), "sm-production.ru  ·  Москва и Санкт-Петербург", font=font("body", 21, 500), fill=MUTED)
    save_jpg(im, OUT_ADS / "01-telegram-1600x900.jpg")

def make_vk_post():
    im = base_ad("03-reversible-wave.jpg", 1080, 1080, 0.55, 0.48)
    im = Image.alpha_composite(im, gradient(im.size, "top", 175, 1.6))
    im = Image.alpha_composite(im, gradient(im.size, "bottom", 248, 1.25))
    im = signature(im, 52, 42, 0.74, compact=True)
    d = ImageDraw.Draw(im)
    label(d, "ИНТЕРАКТИВНАЯ ФОТОЗОНА", 54, 150, font("body", 20, 600), WHITE, (9, 7, 15, 170), 13)
    f = font("display", 62, 700)
    y = draw_lines(d, (54, 656), ["ПАЙЕТКИ,", "КОТОРЫЕ", "ОЖИВАЮТ"], f, WHITE, 10)
    f2 = font("body", 28, 500)
    draw_lines(d, (58, y + 14), ["Проведите рукой — и рисунок изменится.", "Гости получают эмоцию, вы — контент."], f2, MUTED, 9)
    cta(d, "РАССЧИТАТЬ ФОТОЗОНУ", 56, 966, 470, font("body", 23, 700))
    d.text((566, 990), "+7 (495) 799-00-19", font=font("body", 22, 600), fill=WHITE)
    save_jpg(im, OUT_ADS / "02-vk-post-1080x1080.jpg")

def make_story():
    im = base_ad("05-arch-rose.jpg", 1080, 1920, 0.52, 0.48)
    im = Image.alpha_composite(im, gradient(im.size, "top", 238, 1.35))
    im = Image.alpha_composite(im, gradient(im.size, "bottom", 245, 1.3))
    im = signature(im, 56, 58, 0.86, compact=True)
    d = ImageDraw.Draw(im)
    label(d, "ИДЕЯ ДЛЯ ВАШЕГО СОБЫТИЯ", 58, 176, font("body", 20, 600), GOLD, (9, 7, 15, 160), 13)
    f = font("display", 65, 700)
    draw_lines(d, (58, 280), ["НЕ ПРОСТО", "ФОН."], f, WHITE, 14)
    f2 = font("body", 32, 500)
    draw_lines(d, (62, 500), ["Пайетки ловят свет", "и оживают от движения."], f2, MUTED, 12)
    # Нижний информационный блок.
    panel = Image.new("RGBA", im.size, (0, 0, 0, 0))
    pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle((48, 1470, 1032, 1798), radius=30, fill=(9, 7, 15, 220), outline=(173, 114, 255, 130), width=2)
    im = Image.alpha_composite(im, panel)
    d = ImageDraw.Draw(im)
    items = [("01", "подберём фактуру и цвет"), ("02", "соберём конструкцию и свет"), ("03", "привезём и установим")]
    yy = 1510
    for num, txt in items:
        d.text((82, yy), num, font=font("display", 25, 600), fill=GOLD)
        d.text((152, yy + 2), txt, font=font("body", 28, 500), fill=WHITE)
        yy += 78
    cta(d, "ОСТАВИТЬ ЗАЯВКУ", 80, 1740, 440, font("body", 24, 700))
    d.text((548, 1762), "sm-production.ru", font=font("body", 24, 600), fill=WHITE)
    d.text((82, 1850), "Визуализация — концепт, а не фото реализованного проекта", font=font("body", 17, 400), fill=MUTED)
    save_jpg(im, OUT_ADS / "03-vk-story-1080x1920.jpg")

def make_pinterest():
    im = base_ad("02-classic-gold.jpg", 1000, 1500, 0.52, 0.48)
    im = Image.alpha_composite(im, gradient(im.size, "top", 238, 1.35))
    im = Image.alpha_composite(im, gradient(im.size, "bottom", 245, 1.3))
    im = signature(im, 50, 44, 0.76, compact=True)
    d = ImageDraw.Draw(im)
    label(d, "ГИД ПО ВЫБОРУ", 52, 150, font("body", 19, 600), GOLD, (9, 7, 15, 160), 12)
    f = font("display", 54, 700)
    draw_lines(d, (50, 242), ["ФОТОЗОНА", "ИЗ ПАЙЕТОК"], f, WHITE, 12)
    f2 = font("body", 27, 500)
    draw_lines(d, (54, 434), ["8 вариаций: от классической", "стены до кинетической инсталляции."], f2, MUTED, 10)
    # Пилюли-рубрики.
    tags = ["классика", "реверсив", "пиксель", "арка", "3D", "свет"]
    xx, yy = 54, 1160
    for t in tags:
        f3 = font("body", 22, 600)
        b = text_bbox(d, t, f3)
        tw = b[2] - b[0]
        if xx + tw + 40 > 946:
            xx = 54
            yy += 62
        d.rounded_rectangle((xx, yy, xx + tw + 38, yy + 46), radius=23, fill=(9, 7, 15, 190), outline=(173, 114, 255, 150), width=1)
        d.text((xx + 19, yy + 9 - b[1]), t, font=f3, fill=WHITE)
        xx += tw + 50
    cta(d, "СМОТРЕТЬ ВАРИАЦИИ", 54, 1342, 466, font("body", 22, 700))
    d.text((548, 1364), "sm-production.ru", font=font("body", 23, 600), fill=WHITE)
    save_jpg(im, OUT_ADS / "04-pinterest-1000x1500.jpg")

def make_og():
    im = base_ad("01-hero-wide.jpg", 1200, 630, 0.60, 0.50)
    im = Image.alpha_composite(im, gradient(im.size, "left", 248, 1.28))
    im = signature(im, 48, 38, 0.70, compact=True)
    d = ImageDraw.Draw(im)
    label(d, "SM-PRODUCTION · ФОТОЗОНЫ", 50, 134, font("body", 17, 600), GOLD, (9, 7, 15, 155), 11)
    f = font("display", 49, 700)
    y = draw_lines(d, (48, 214), ["ПАЙЕТКИ:", "8 ВАРИАЦИЙ", "ДЛЯ СОБЫТИЯ"], f, WHITE, 8)
    f2 = font("body", 22, 500)
    draw_lines(d, (50, y + 16), ["От классической стены", "до кинетической инсталляции."], f2, MUTED, 7)
    cta(d, "ОБСУДИТЬ ПРОЕКТ", 50, 534, 342, font("body", 19, 700))
    d.text((424, 556), "+7 (495) 799-00-19", font=font("body", 19, 600), fill=WHITE)
    save_jpg(im, OUT_ADS / "05-web-og-1200x630.jpg")

def make_carousel():
    cards = [
        ("02-classic-gold.jpg", "06-card-01-classic-1080x1350.jpg", "01 / КЛАССИКА", "Ровный блеск", "Однотонная стена, акцент на цвете, свете и силуэте."),
        ("03-reversible-wave.jpg", "06-card-02-reversible-1080x1350.jpg", "02 / РЕВЕРСИВ", "Меняется рукой", "Двухцветные пайетки превращают прикосновение в часть шоу."),
        ("04-pixel-brand.jpg", "06-card-03-pixel-1080x1350.jpg", "03 / ПИКСЕЛЬ", "Бренд внутри фактуры", "Логотип, паттерн или крупная графика на модульной стене."),
        ("05-arch-rose.jpg", "06-card-04-arch-1080x1350.jpg", "04 / АРКА", "Глубина вокруг гостя", "Пайетки на арке, кубах и рельефе — не только на плоскости."),
        ("06-light-detail.jpg", "06-card-05-light-1080x1350.jpg", "05 / СВЕТ", "Блик под контролем", "Свет на гостя — отдельно, скользящий свет на пайетки — отдельно."),
    ]
    for src, dst, kicker, title, desc in cards:
        im = base_ad(src, 1080, 1350, 0.52, 0.48)
        im = Image.alpha_composite(im, gradient(im.size, "top", 190, 1.45))
        im = Image.alpha_composite(im, gradient(im.size, "bottom", 245, 1.3))
        im = signature(im, 48, 40, 0.66, compact=True)
        d = ImageDraw.Draw(im)
        label(d, kicker, 48, 132, font("body", 19, 700), GOLD, (9, 7, 15, 160), 12)
        f = fit_font(d, title, "display", 930, 56, 38, 700)
        draw_lines(d, (50, 1010), [title], f, WHITE, 10)
        f2 = font("body", 29, 500)
        lines = wrap_lines(d, desc, f2, 910)
        draw_lines(d, (52, 1100), lines, f2, MUTED, 10)
        d.text((52, 1280), "Листайте — покажем варианты  →", font=font("body", 20, 600), fill=WHITE)
        save_jpg(im, OUT_ADS / dst)

def make_contact_sheet():
    files = sorted(OUT_REAL.glob("*.jpg"))
    thumbs = []
    for idx, p in enumerate(files, 1):
        im = Image.open(p).convert("RGB")
        thumb = cover_crop(im, 560, 400)
        canvas = Image.new("RGB", (560, 450), OBSIDIAN)
        canvas.paste(thumb, (0, 0))
        d = ImageDraw.Draw(canvas)
        d.text((18, 410), f"{idx:02d}  {p.stem}", font=font("body", 19, 600), fill=WHITE)
        thumbs.append(canvas)
    sheet = Image.new("RGB", (1120, 450 * 4), OBSIDIAN)
    for i, im in enumerate(thumbs):
        sheet.paste(im, ((i % 2) * 560, (i // 2) * 450))
    save_jpg(sheet, ROOT / "contact-sheet.jpg", 90)

if __name__ == "__main__":
    manifest = save_clean()
    make_telegram()
    make_vk_post()
    make_story()
    make_pinterest()
    make_og()
    make_carousel()
    make_contact_sheet()
    ads = sorted(p.name for p in OUT_ADS.glob("*.jpg"))
    (ROOT / "visual-manifest.json").write_text(json.dumps({
        "status": "photorealistic concepts; not photos of completed projects",
        "realistic": manifest,
        "ads": ads,
        "brand": {"obsidian": "#09070F", "gold": "#F5C249", "purple": "#AD72FF", "white": "#F6F4EF"},
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK: {len(manifest)} realistic images, {len(ads)} ad layouts")