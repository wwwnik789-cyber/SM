#!/usr/bin/env python3
"""Дополнительные варианты пресс-воллов «Базис» · «Вольное дело» · ИТМФ — только вектор (SVG).
Все макеты: 400×300 см, масштаб 1:10, вылет 5 см, торец 50 см, скрытый брус-каркас.
Логотип «Базис» — вектор 1:1 из брендбука (#00617F / #FE5000).
«Вольное дело» и ИТМФ — PNG от клиента/референсы (перед печатью заменить на векторы).
"""
import os, re, base64

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

def basis_paths(letters, arrow):
    s = open(os.path.join(ASSETS, "logo-basis.svg"), encoding="utf-8").read()
    m = re.search(r'<svg[^>]*viewBox="([^"]+)"', s)
    vb = [float(x) for x in m.group(1).split()]
    paths = re.findall(r'<path d="([^"]+)" fill="([^"]+)"/>', s)
    body = "".join(f'<path d="{d}" fill="{arrow if c != "#00617F" else letters}"/>' for d, c in paths)
    return vb[2], vb[3], body

BW, BH, _ = basis_paths("#00617F", "#FE5000")
BBODY = {"#00617F": basis_paths, }

def basis_g(cx, cy, width, letters, arrow, opacity=1.0):
    """Логотип «Базис» по центру (cx, cy), заданной ширины в см (1 ед = 1 см)."""
    _, _, body = basis_paths(letters, arrow)
    h = width * BH / BW
    return (f'<g transform="translate({cx - width/2:.2f} {cy - h/2:.2f}) scale({width/BW:.5f})" opacity="{opacity}">{body}</g>')

PNG = {
    "volnoe":       ("logo-volnoe-delo.png", 277, 142),
    "volnoe_light": ("logo-volnoe-delo-light.png", 277, 142),
    "itmp":         ("logo-itmp-msu.png", 295, 233),
    "itmp_white":   ("logo-itmp-msu-white.png", 295, 233),
}
_cache = {}
def _uri(fn):
    if fn not in _cache:
        _cache[fn] = "data:image/png;base64," + base64.b64encode(open(os.path.join(ASSETS, fn), "rb").read()).decode()
    return _cache[fn]

def png_g(key, cx, cy, width, opacity=1.0):
    fn, w0, h0 = PNG[key]
    h = width * h0 / w0
    return (f'<image x="{cx - width/2:.2f}" y="{cy - h/2:.2f}" width="{width:.2f}" height="{h:.2f}" '
            f'href="{_uri(fn)}" opacity="{opacity}"/>')

# единые размеры логотипов по ширине (см) — чтобы сетка не пересекалась
W_BASIS, W_VOLNOE, W_ITMP = 70, 64, 50

def draw_logo(key, cx, cy, scheme="dark"):
    """scheme: 'dark' — для синего фона, 'light' — для белого."""
    if key == "basis":
        return basis_g(cx, cy, W_BASIS, "#FFFFFF" if scheme == "dark" else "#00617F", "#FE5000")
    if key == "volnoe":
        return png_g("volnoe_light" if scheme == "dark" else "volnoe", cx, cy, W_VOLNOE)
    return png_g("itmp_white" if scheme == "dark" else "itmp", cx, cy, W_ITMP)

GUIDES = '''
  <g fill="none" stroke="#FF00AA" stroke-opacity="0.4" stroke-width="0.3" stroke-dasharray="3 2" id="guides-safe-zone">
    <rect x="0" y="0" width="400" height="300"/>
    <line x1="15" y1="0" x2="15" y2="300"/><line x1="385" y1="0" x2="385" y2="300"/>
    <line x1="0" y1="15" x2="400" y2="15"/><line x1="0" y1="285" x2="400" y2="285"/>
  </g>
</svg>'''

def svg_open(comment, bg, defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 404 304" width="404mm" height="304mm">
  <!-- {comment}
       SM Production · пресс-волл 400×300 см, скрытый брус-каркас, торец 50 см, масштаб печати 1:10. -->
  <defs><clipPath id="fp"><rect x="0" y="0" width="400" height="300"/></clipPath>{defs}</defs>
  <rect x="-2" y="-2" width="404" height="304" fill="{bg}"/>
  <g clip-path="url(#fp)">'''

def save(fn, parts):
    open(os.path.join(HERE, fn), "w", encoding="utf-8").write("\n".join(parts) + "\n  </g>" + GUIDES)
    print("written", fn)

ORDER = ["basis", "volnoe", "itmp"]

# ============ V1 «Синяя волна»: глубокая синева + диагональная волна ============
def v1():
    p = [svg_open("Вариант V1 «Синяя волна»: фирменный синий #00617F, диагональная волна-градиент, оранжевая дуга-акцент, повтор логотипов.",
                  "#00617F")]
    p.append('    <polygon points="0,300 0,150 160,300" fill="#0B7FA1" fill-opacity="0.55"/>')
    p.append('    <polygon points="240,0 400,0 400,130" fill="#00465C" fill-opacity="0.7"/>')
    p.append('    <polygon points="140,300 400,40 400,120 220,300" fill="#FFFFFF" fill-opacity="0.04"/>')
    for i in range(6):
        p.append(f'    <line x1="{-20+i*40}" y1="320" x2="{260+i*40}" y2="20" stroke="#FFFFFF" stroke-opacity="0.035" stroke-width="0.5"/>')
    p.append('    <path d="M -10 285 C 85 240 150 135 300 132" fill="none" stroke="#FE5000" stroke-opacity="0.85" stroke-width="1.8"/>')
    p.append('    <path d="M -10 298 C 92 252 158 147 306 144" fill="none" stroke="#FE5000" stroke-opacity="0.35" stroke-width="0.8"/>')
    k = 0
    for r in range(4):
        cy = 52 + r * 68
        for c in range(4):
            cx = 64 + c * 90 if r % 2 == 0 else 108 + c * 90
            if cx > 374: continue
            p.append("    " + draw_logo(ORDER[k % 3], cx, cy, "dark")); k += 1
    save("presswall-v1-blue-wave.svg", p)

# ============ V2 «Две стихии»: половина синяя, половина белая ============
def v2():
    p = [svg_open("Вариант V2 «Две стихии»: левая половина синяя #00617F, правая белая, граница — оранжевая линия #FE5000.",
                  "#00617F")]
    p.append('    <rect x="200" y="0" width="200" height="300" fill="#FFFFFF"/>')
    p.append('    <rect x="197" y="0" width="3" height="300" fill="#FE5000"/>')
    k = 0
    for r in range(4):
        cy = 52 + r * 68
        for cx in (72, 152, 248, 328):
            scheme = "dark" if cx < 200 else "light"
            p.append("    " + draw_logo(ORDER[k % 3], cx, cy, scheme)); k += 1
    save("presswall-v2-two-tides.svg", p)

# ============ V3 «Синяя рамка»: белый фон, синие полосы сверху/снизу ============
def v3():
    p = [svg_open("Вариант V3 «Синяя рамка»: белый фон, фирменные синие полосы сверху и снизу, оранжевая линия-акцент, логотипы шагом.",
                  "#FFFFFF")]
    p.append('    <rect x="0" y="0" width="400" height="44" fill="#00617F"/>')
    p.append('    <rect x="0" y="44" width="400" height="2.4" fill="#FE5000"/>')
    p.append('    <rect x="0" y="284" width="400" height="16" fill="#00617F"/>')
    # логотипы в шапке (белые, мельче)
    for i, key in enumerate(ORDER * 2):
        cx = 52 + i * 59
        if key == "basis":
            p.append("    " + basis_g(cx, 22, 44, "#FFFFFF", "#FE5000"))
        elif key == "volnoe":
            p.append("    " + png_g("volnoe_light", cx, 22, 40))
        else:
            p.append("    " + png_g("itmp_white", cx, 22, 32))
    k = 0
    for r in range(4):
        cy = 78 + r * 58
        for c in range(5):
            cx = 56 + c * 88 if r % 2 == 0 else 100 + c * 88
            if cx > 380: continue
            p.append("    " + draw_logo(ORDER[k % 3], cx, cy, "light")); k += 1
    save("presswall-v3-blue-frame.svg", p)

# ============ V4 «Линии Базиса»: стилеобразующий элемент из брендбука ============
def v4():
    p = [svg_open("Вариант V4 «Линии Базиса»: стилеобразующий элемент брендбука — тонкие X и толстые 7X линии под углами, синий фон, оранжевый акцент.",
                  "#00617F")]
    X = 0.7
    for x1, y1, x2, y2, w, col, op in [
        (30, 95, 370, 250, 7 * X, "#FE5000", 0.55),
        (120, 285, 300, 25, 7 * X, "#FFFFFF", 0.45),
        (15, 200, 390, 130, X, "#FFFFFF", 0.5),
        (240, 285, 150, 20, X, "#FFFFFF", 0.5),
        (340, 270, 395, 35, X, "#FE5000", 0.55),
    ]:
        p.append(f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="square"/>')
    k = 0
    for r in range(4):
        cy = 52 + r * 68
        for c in range(4):
            cx = 66 + c * 89 if r % 2 == 0 else 110 + c * 89
            if cx > 372: continue
            p.append("    " + draw_logo(ORDER[k % 3], cx, cy, "dark")); k += 1
    save("presswall-v4-basis-lines.svg", p)

# ============ V5 «Оранжевая полоса»: белый + широкая оранжевая лента ============
def v5():
    p = [svg_open("Вариант V5 «Оранжевая полоса»: белый фон, широкая оранжевая лента #FE5000 с синей кромкой #00617F, логотипы шагом.",
                  "#FFFFFF")]
    p.append('    <rect x="0" y="128" width="400" height="6" fill="#00617F"/>')
    p.append('    <rect x="0" y="134" width="400" height="34" fill="#FE5000"/>')
    k = 0
    # ряды: над лентой (2), на ленте (1, белые), под лентой (2)
    rows = [(42, "light"), (96, "light"), (151, "band"), (210, "light"), (262, "light")]
    for r, (cy, mode) in enumerate(rows):
        for c in range(5):
            cx = 56 + c * 88 if r % 2 == 0 else 100 + c * 88
            if cx > 380: continue
            key = ORDER[k % 3]; k += 1
            if mode == "band":
                if key == "basis": p.append("    " + basis_g(cx, cy, 56, "#FFFFFF", "#FFFFFF"))
                elif key == "volnoe": p.append("    " + png_g("volnoe_light", cx, cy, 52))
                else: p.append("    " + png_g("itmp_white", cx, cy, 40))
            else:
                p.append("    " + draw_logo(key, cx, cy, "light"))
    save("presswall-v5-orange-band.svg", p)

if __name__ == "__main__":
    v1(); v2(); v3(); v4(); v5()
