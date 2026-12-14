#!/usr/bin/env python3
"""Генератор двух пресс-воллов 400×300 см (масштаб 1:10, торец 50 см) для проекта
«Базис» · «Вольное дело» · ИТМФ (МГУ). Синий и белый фон, три логотипа шагом.
Логотип «Базис» — вектор 1:1 из брендбука (basis_logo_guide.pdf): #00617F + #FE5000.
«Вольное дело» и ИТМФ — PNG-референсы (заменить на оригиналы от клиента).
"""
import re, os, base64

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

def basis_paths(file, letters, arrow):
    s = open(os.path.join(ASSETS, file), encoding="utf-8").read()
    m = re.search(r'<svg[^>]*viewBox="([^"]+)"', s)
    vb = [float(x) for x in m.group(1).split()]
    paths = re.findall(r'<path d="([^"]+)" fill="([^"]+)"/>', s)
    out = []
    for d, c in paths:
        out.append(f'<path d="{d}" fill="{arrow if c != "#00617F" else letters}"/>')
    return vb[2], vb[3], "".join(out)

def img_uri(fn):
    data = base64.b64encode(open(os.path.join(ASSETS, fn), "rb").read()).decode()
    return "data:image/png;base64," + data

BW, BH = None, None

def build(name, bg, colors, img_files, opacity=1.0, base_w=62):
    global BW, BH
    # логотип Базис — вектор
    BW, BH, basis_body = basis_paths("logo-basis.svg", colors["basis_letters"], colors["basis_arrow"])
    # реальные PNG для двух других
    v_uri = img_uri(img_files["volnoe"])
    i_uri = img_uri(img_files["itmp"])
    # размеры PNG (для пропорций)
    return (BW, BH, basis_body, v_uri, i_uri)

def write_svg(name, bg, colors, img_files, opacity=1.0, base_w=48, cell_w=104, cell_h=84):
    from PIL import Image
    BW, BH, basis_body = basis_paths("logo-basis.svg", colors["basis_letters"], colors["basis_arrow"])
    v_uri = img_uri(img_files["volnoe"]); i_uri = img_uri(img_files["itmp"])
    vw, vh = Image.open(os.path.join(ASSETS, img_files["volnoe"])).size
    iw, ih = Image.open(os.path.join(ASSETS, img_files["itmp"])).size
    # размеры логотипов на баннере (см: масштаб 1:10 → 1 ед = 1 см)
    bh = base_w * BH / BW           # Базис высота
    v_width = base_w * 0.95         # Вольное дело ширина
    i_width = base_w * 0.95         # ИТМФ ширина
    vh_s = v_width * vh / vw
    ih_s = i_width * ih / iw

    order = ["basis", "volnoe", "itmp"]
    items = []
    # Сетка step-and-repeat внутри безопасной зоны 15..385 × 15..285 см.
    # Чётные ряды: 5 логотипов (центры 38,118,198,278,358); нечётные: 4 со сдвигом на полшага (78,158,238,318).
    # Ряды: центры 42,114,186,258 (шаг 72 см). Логотипы не пересекают кромку и зону торца.
    centers_even = [38, 118, 198, 278, 358]
    centers_odd = [78, 158, 238, 318]
    row_centers = [42, 114, 186, 258]
    k = 0
    for r, cyc in enumerate(row_centers):
        for cxc in (centers_even if r % 2 == 0 else centers_odd):
            key = order[k % 3]; k += 1
            if key == "basis":
                x0 = cxc - base_w / 2; y0 = cyc - bh / 2
                items.append(f'<g transform="translate({x0:.1f} {y0:.1f}) scale({base_w/BW:.5f})">{basis_body}</g>')
            elif key == "volnoe":
                x0 = cxc - v_width / 2; y0 = cyc - vh_s / 2
                items.append(f'<image x="{x0:.1f}" y="{y0:.1f}" width="{v_width:.1f}" height="{vh_s:.1f}" href="{v_uri}"/>')
            else:
                x0 = cxc - i_width / 2; y0 = cyc - ih_s / 2
                items.append(f'<image x="{x0:.1f}" y="{y0:.1f}" width="{i_width:.1f}" height="{ih_s:.1f}" href="{i_uri}"/>')

    body = "\n    ".join(items)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 404 304" width="404mm" height="304mm">
  <!-- SM Production · пресс-волл 400×300 см, скрытый брус-каркас, торец 50 см, печать 1:10.
       Фон: {colors["label"]}. Логотипы «Базис» / «Вольное дело» / ИТМФ чередуются по всему полю.
       «Базис» — вектор 1:1 из брендбука; остальные — референсы до получения оригиналов. -->
  <defs><clipPath id="fp"><rect x="0" y="0" width="400" height="300"/></clipPath>
  </defs>
  <rect x="-2" y="-2" width="404" height="304" fill="{bg}"/>
  <g clip-path="url(#fp)" opacity="{opacity}">
    {body}
  </g>
  <!-- Направляющие: безопасная зона 15 см (не печатать) -->
  <g fill="none" stroke="#FF00AA" stroke-opacity="0.4" stroke-width="0.3" stroke-dasharray="3 2">
    <rect x="0" y="0" width="400" height="300"/>
    <line x1="15" y1="0" x2="15" y2="300"/><line x1="385" y1="0" x2="385" y2="300"/>
    <line x1="0" y1="15" x2="400" y2="15"/><line x1="0" y1="285" x2="400" y2="285"/>
  </g>
</svg>'''
    open(os.path.join(HERE, name), "w", encoding="utf-8").write(svg)
    print("written", name)

# --- СИНИЙ ФОН: фирменный синий «Базиса» Pantone 7707 C = #00617F ---
write_svg("presswall-blue-basis.svg", "#00617F", {
    "label": "фирменный синий «Базиса» Pantone 7707 C (#00617F)",
    "basis_letters": "#FFFFFF", "basis_arrow": "#FE5000",
    "volnoe_opacity": 1.0, "itmp_opacity": 1.0,
    "line": "#FFFFFF", "line_op": 0.05,
}, {"volnoe": "logo-volnoe-delo-light.png", "itmp": "logo-itmp-msu-white.png"})

# --- БЕЛЫЙ ФОН ---
write_svg("presswall-white-basis.svg", "#FFFFFF", {
    "label": "белый",
    "basis_letters": "#00617F", "basis_arrow": "#FE5000",
    "volnoe_opacity": 1.0, "itmp_opacity": 1.0,
    "line": "#00617F", "line_op": 0.05,
}, {"volnoe": "logo-volnoe-delo.png", "itmp": "logo-itmp-msu.png"})
