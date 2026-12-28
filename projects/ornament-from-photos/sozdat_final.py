#!/usr/bin/env python3
"""
Чистовая автоматическая реконструкция орнамента по фото #3 (Otvzn7...).
Улучшения относительно черновика:
  - Сохраняется только одна связная компонента силуэта (4-связность).
  - Удаляются диагональные «перемычки» в один пиксель, чтобы сетка была строго
    замкнутой (watertight=True) и однокомпонентной (components=1).
  - Отсеиваются мелкие шумные «дыры»; оставляются только крупные замкнутые
    отверстия внутри силуэта.
  - Сглаживание поля высот (Gaussian) для более чистой печати без мелкого шума.
  - Оптимальная сетка W=220 (~50–70 тыс. треугольников вместо 500 тыс.).
"""
import json
from pathlib import Path
import numpy as np
import cv2
from scipy.ndimage import gaussian_filter, label
import trimesh
import collada

SRC = Path('/tmp/arena-coding-uploads/Otvzn7FpOVleIIXKMbSrIMl-U5y74RxgI1d4iGVnnct78Qs9U8OGOEISvdBeUfD0pgtTtCJEkFSuB1IgA-jrr_03.jpg')
OUT = Path('/home/user/SM/projects/ornament-from-photos/final')
OUT.mkdir(parents=True, exist_ok=True)

def segment(im, iters=5, open_k=7, close_k=13):
    h, w = im.shape[:2]
    r = (int(w * 0.06), int(h * 0.06), int(w * 0.88), int(h * 0.88))
    mask = np.zeros((h, w), np.uint8)
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(im, mask, r, bgd, fgd, iters, cv2.GC_INIT_WITH_RECT)
    m = ((mask & 1) != 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((open_k, open_k), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close_k, close_k), np.uint8))
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if cnts:
        c = max(cnts, key=cv2.contourArea)
        m = np.zeros_like(m)
        cv2.drawContours(m, [c], -1, 1, -1)
    return m

def keep_largest_4cc(binary):
    struct4 = np.array([[0,1,0],[1,1,1],[0,1,0]], dtype=int)
    lbl, n = label(binary, structure=struct4)
    if n <= 1:
        return binary.astype(bool)
    sizes = np.bincount(lbl.ravel())
    sizes[0] = 0
    return (lbl == sizes.argmax())

def remove_checkerboard_pinches(binary):
    """Убирает 2x2 шахматные касания, которые делают сетку неманифолдной."""
    b = binary.copy().astype(np.uint8)
    changed = True
    iters = 0
    while changed and iters < 20:
        changed = False
        iters += 1
        a = b[:-1, :-1]
        c = b[:-1, 1:]
        d = b[1:, :-1]
        e = b[1:, 1:]
        p1 = (a == 1) & (e == 1) & (c == 0) & (d == 0)
        p2 = (a == 0) & (e == 0) & (c == 1) & (d == 1)
        if p1.any():
            ys, xs = np.where(p1)
            b[ys, xs + 1] = 1
            changed = True
        if p2.any():
            ys, xs = np.where(p2)
            b[ys, xs] = 1
            changed = True
    return b.astype(bool)

def build_mesh(height, binary, dx, base_thk):
    H, W = binary.shape
    ids = {}
    verts = []
    def vertex(ix, iy, top):
        key = (ix, iy, top)
        if key not in ids:
            ys = slice(max(0, iy - 1), min(H, iy + 1))
            xs = slice(max(0, ix - 1), min(W, ix + 1))
            b = binary[ys, xs]
            a = height[ys, xs]
            z = float(a[b].mean()) if (top and b.any()) else (base_thk if top else 0.0)
            ids[key] = len(verts)
            verts.append((ix * dx, (H - iy) * dx, z))
        return ids[key]
    faces = []
    for (yy, xx) in np.argwhere(binary):
        a, b, c, d = vertex(xx, yy, 1), vertex(xx+1, yy, 1), vertex(xx+1, yy+1, 1), vertex(xx, yy+1, 1)
        A, B, C, D = vertex(xx, yy, 0), vertex(xx+1, yy, 0), vertex(xx+1, yy+1, 0), vertex(xx, yy+1, 0)
        faces += [(a, c, b), (a, d, c), (A, B, C), (A, C, D)]
        for edge, nb in [((a, b, A, B), (yy-1, xx)), ((b, c, B, C), (yy, xx+1)),
                         ((c, d, C, D), (yy+1, xx)), ((d, a, D, A), (yy, xx-1))]:
            ny, nx = nb
            if ny < 0 or ny >= H or nx < 0 or nx >= W or not binary[ny, nx]:
                u, v, U, V = edge
                faces += [(u, v, V), (u, V, U)]
    mesh = trimesh.Trimesh(vertices=np.array(verts, float), faces=np.array(faces, int), process=True)
    trimesh.repair.fix_normals(mesh)
    return mesh

def main():
    W = 220
    width_mm = 110.0
    base_thk = 3.5
    max_thk = 15.0

    im = cv2.imread(str(SRC))
    assert im is not None, f"Cannot read {SRC}"
    m = segment(im)
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    c = max(cnts, key=cv2.contourArea)
    x, y, bw, bh = cv2.boundingRect(c)
    roi = im[y:y+bh, x:x+bw]
    gray_full = cv2.medianBlur(cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY), 3).astype(float) / 255.0
    bm_full = m[y:y+bh, x:x+bw]

    H = max(2, round(bh / bw * W))
    gray = cv2.resize(gray_full, (W, H), interpolation=cv2.INTER_AREA)
    binary = (cv2.resize(bm_full.astype(np.uint8) * 255, (W, H), interpolation=cv2.INTER_AREA) > 127)
    # Симметризация силуэта
    binary = binary | binary[:, ::-1]
    binary = keep_largest_4cc(binary)

    # Поиск крупных сквозных отверстий (не касающихся края силуэта)
    # Делаем чуть мягче порог, чтобы не дробить сетку
    dark = (gray < (gray[binary].mean() - 0.75 * gray[binary].std())).astype(np.uint8) & binary.astype(np.uint8)
    dark = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    num, lbl, stats, _ = cv2.connectedComponentsWithStats(dark, 4)
    area_fg = binary.sum()
    amin, amax = 0.012 * area_fg, 0.12 * area_fg
    holes = np.zeros_like(binary, dtype=bool)
    hole_count = 0
    for i in range(1, num):
        a = stats[i, cv2.CC_STAT_AREA]
        if amin <= a <= amax:
            top = stats[i, cv2.CC_STAT_TOP]
            left = stats[i, cv2.CC_STAT_LEFT]
            bot = top + stats[i, cv2.CC_STAT_HEIGHT]
            right = left + stats[i, cv2.CC_STAT_WIDTH]
            if top > 2 and left > 2 and bot < H - 2 and right < W - 2:
                holes |= (lbl == i)
                hole_count += 1
    # Симметризуем отверстия
    holes = holes | holes[:, ::-1]
    binary_with_holes = binary & ~holes
    binary_with_holes = keep_largest_4cc(binary_with_holes)
    binary_with_holes = remove_checkerboard_pinches(binary_with_holes)
    binary_with_holes = keep_largest_4cc(binary_with_holes)

    # Карта высот
    low = gaussian_filter(gray, 8.0)
    local = gray - low
    dist = cv2.distanceTransform(binary_with_holes.astype(np.uint8), cv2.DIST_L2, 5)
    edge_px = max(5, int(0.08 * W))
    rim = np.minimum(dist / edge_px, 1.0)
    field = 0.60 * rim + 0.85 * local
    field = 0.5 * (field + field[:, ::-1])
    field = gaussian_filter(field, 1.0)
    fmin, fmax = field[binary_with_holes].min(), field[binary_with_holes].max()
    height = base_thk + (max_thk - base_thk) * (field - fmin) / max(fmax - fmin, 1e-6)
    height = np.where(binary_with_holes, height, 0.0)

    dx = width_mm / W
    mesh = build_mesh(height, binary_with_holes, dx, base_thk)

    # Экспорт STL
    stl_path = OUT / 'ornament-110mm.stl'
    mesh.export(str(stl_path))

    # Экспорт DAE (мм, Z_UP)
    dae_path = OUT / 'ornament-110mm.dae'
    coll = collada.Collada()
    coll.assetInfo.unitname = 'millimeter'
    coll.assetInfo.unitmeter = 0.001
    coll.assetInfo.upaxis = 'Z_UP'
    fl = np.asarray(mesh.vertices, np.float32).ravel()
    src = collada.source.FloatSource('verts', fl, ('X', 'Y', 'Z'))
    geo = collada.geometry.Geometry(coll, 'ornament', 'ornament', [src])
    il = collada.source.InputList()
    il.addInput(0, 'VERTEX', '#verts')
    tri = geo.createTriangleSet(np.asarray(mesh.faces, np.int32).ravel(), il, None)
    geo.primitives.append(tri)
    coll.geometries.append(geo)
    node = collada.scene.Node('ornament-node', children=[collada.scene.GeometryNode(geo, [])])
    scene = collada.scene.Scene('scene', [node])
    coll.scenes.append(scene)
    coll.scene = scene
    coll.write(str(dae_path))

    # Предпросмотры
    z = gaussian_filter(height, 0.9)
    gy, gx = np.gradient(z)
    shade = np.clip(190 - 10 * gx - 16 * gy, 40, 250).astype(np.uint8)
    shade[~binary_with_holes] = 255
    cv2.imwrite(str(OUT / 'preview_relief.png'),
                cv2.resize(shade, (1000, round(H * 1000 / W)), interpolation=cv2.INTER_CUBIC))
    cv2.imwrite(str(OUT / 'preview_silhouette.png'), (binary_with_holes.astype(np.uint8) * 255))

    info = dict(
        source=SRC.name,
        dims_mm=[round(float(mesh.extents[0]), 2), round(float(mesh.extents[1]), 2), round(float(mesh.extents[2]), 2)],
        grid=[W, H],
        vertices=int(len(mesh.vertices)),
        faces=int(len(mesh.faces)),
        watertight=bool(mesh.is_watertight),
        is_winding_consistent=bool(mesh.is_winding_consistent),
        components=int(len(mesh.split(only_watertight=False))),
        holes_detected_regions=int(hole_count),
    )
    (OUT / 'info.json').write_text(json.dumps(info, indent=2, ensure_ascii=False))
    print(json.dumps(info, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
