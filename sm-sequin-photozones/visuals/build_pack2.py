"""Prepare the second no-people realistic sequin photo-zone image pack."""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps, ImageDraw, ImageFont
import json

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "source-pack-2"
OUT = ROOT / "realistic-pack-2"
OUT.mkdir(parents=True, exist_ok=True)

ITEMS = [
    ("01-silver-loft.jpg", "08-silver-loft-1920x1080.jpg", (1920, 1080), "Классическая серебряная стена в лофте", "VK / Telegram / обложка"),
    ("02-black-gold-premium.jpg", "09-black-gold-premium-1920x1080.jpg", (1920, 1080), "Чёрно-золотая премиальная стена", "B2B / вечернее событие"),
    ("03-immersive-corner.jpg", "10-immersive-corner-1920x1080.jpg", (1920, 1080), "Иммерсивная зона с мебелью", "VIP / лаунж"),
    ("04-content-studio.jpg", "11-content-studio-1920x1080.jpg", (1920, 1080), "Контентная зона с 360°-платформой", "Видео / бренд-активация"),
    ("05-rose-arch.jpg", "12-rose-arch-1200x1500.jpg", (1200, 1500), "Арка rose gold с цветами", "Свадьба / 4:5"),
    ("06-violet-reversible.jpg", "13-violet-reversible-1200x1500.jpg", (1200, 1500), "Реверсив: фиолетовый и серебро", "Интерактив / 4:5"),
    ("07-fringe-curtain.jpg", "14-fringe-curtain-1200x1500.jpg", (1200, 1500), "Занавес из серебряной бахромы", "Вечеринка / 4:5"),
    ("08-emerald-new-year.jpg", "15-emerald-new-year-1200x1500.jpg", (1200, 1500), "Изумрудная новогодняя фотозона", "Новый год / 4:5"),
    ("09-turquoise-wave.jpg", "16-turquoise-wave-1400x1400.jpg", (1400, 1400), "Реверсивная бирюзовая волна", "Квадратный пост"),
    ("10-geometric-cubes.jpg", "17-geometric-cubes-1400x1400.jpg", (1400, 1400), "Объёмные геометрические объекты", "Арт-объекты / квадрат"),
]

manifest = []
for src_name, out_name, size, title, use in ITEMS:
    src = SRC / src_name
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        # Remove an ambiguous edge area flagged by automated person/face detectors.
        if src_name == "10-geometric-cubes.jpg":
            im = im.crop((250, 0, 1254, 1004))
        # Sources already match the target ratios; fit also protects future replacements.
        result = ImageOps.fit(im, size, method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
        result = ImageEnhance.Contrast(result).enhance(1.025)
        result = ImageEnhance.Color(result).enhance(1.015)
        result = result.filter(ImageFilter.UnsharpMask(radius=1.1, percent=85, threshold=3))
        result.save(OUT / out_name, "JPEG", quality=94, subsampling=0, optimize=True)
    manifest.append({
        "file": f"realistic-pack-2/{out_name}",
        "source": f"source-pack-2/{src_name}",
        "width": size[0],
        "height": size[1],
        "title": title,
        "recommendedUse": use,
        "people": False,
        "textOverlay": False,
        "status": "AI photorealistic concept, not a documented SM-Production project"
    })

(ROOT / "visual-manifest-pack-2.json").write_text(
    json.dumps({"pack": "realistic-pack-2", "count": len(manifest), "items": manifest}, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

# Contact sheets use labels only; the publication images themselves stay clean.
font_path = ROOT / "fonts" / "manrope-cyrillic-600-normal.woff2"
try:
    font = ImageFont.truetype(str(font_path), 22)
    small = ImageFont.truetype(str(font_path), 17)
except Exception:
    font = small = ImageFont.load_default()

def make_sheet(entries, path, columns=3, cell_w=500, cell_h=540):
    rows = (len(entries) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * cell_w, rows * cell_h), (20, 22, 28))
    draw = ImageDraw.Draw(sheet)
    for idx, entry in enumerate(entries):
        x = (idx % columns) * cell_w
        y = (idx // columns) * cell_h
        with Image.open(ROOT / entry["file"]) as im:
            im = im.convert("RGB")
            im.thumbnail((cell_w - 36, 430), Image.Resampling.LANCZOS)
            px = x + (cell_w - im.width) // 2
            py = y + 18 + (430 - im.height) // 2
            sheet.paste(im, (px, py))
        draw.text((x + 18, y + 462), entry["title"], font=font, fill=(245, 245, 240))
        draw.text((x + 18, y + 496), entry["recommendedUse"], font=small, fill=(180, 187, 199))
    sheet.save(path, "JPEG", quality=92, subsampling=0, optimize=True)

make_sheet(manifest, ROOT / "contact-sheet-pack-2.jpg")

all_entries = []
for p in sorted((ROOT / "realistic").glob("*.jpg")):
    all_entries.append({"file": f"realistic/{p.name}", "title": p.stem, "recommendedUse": "Базовый набор"})
all_entries.extend(manifest)
make_sheet(all_entries, ROOT / "contact-sheet-realistic-all.jpg")

print(f"OK: {len(manifest)} new realistic no-people images; 2 contact sheets")
