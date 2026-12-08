"""Trace the supplied M+ raster layout into clean vector cut contours."""
from pathlib import Path
import json
import math
import sys

import cv2
import numpy as np

try:
    import potrace
except ModuleNotFoundError:
    sys.path.append("/usr/local/lib/python3.11/dist-packages")
    import potrace

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source" / "layout.png"
OUT_SVG = ROOT / "m-plus-contours.svg"
TRACE_SCALE = 0.5
THRESHOLD = 246


def point_text(point, scale, offset_x, offset_y):
    x = point.x / scale - offset_x
    y = point.y / scale - offset_y
    return f"{x:.3f}", f"{y:.3f}"


def is_canvas_curve(curve):
    return (
        len(curve.segments) == 4
        and abs(curve.start_point.x) < 0.001
        and all(seg.is_corner for seg in curve.segments)
    )


def curve_to_path(curve, scale, offset_x, offset_y):
    x, y = point_text(curve.start_point, scale, offset_x, offset_y)
    parts = [f"M {x} {y}"]
    for segment in curve.segments:
        if segment.is_corner:
            cx, cy = point_text(segment.c, scale, offset_x, offset_y)
            ex, ey = point_text(segment.end_point, scale, offset_x, offset_y)
            parts.append(f"L {cx} {cy} L {ex} {ey}")
        else:
            c1x, c1y = point_text(segment.c1, scale, offset_x, offset_y)
            c2x, c2y = point_text(segment.c2, scale, offset_x, offset_y)
            ex, ey = point_text(segment.end_point, scale, offset_x, offset_y)
            parts.append(f"C {c1x} {c1y} {c2x} {c2y} {ex} {ey}")
    parts.append("Z")
    return " ".join(parts)


image = cv2.imread(str(SOURCE), cv2.IMREAD_GRAYSCALE)
if image is None:
    raise FileNotFoundError(SOURCE)
height, width = image.shape

# Smooth the anti-aliased source before tracing. This removes pixel-level jitter
# while keeping the two original letter silhouettes and their inner contours.
small = cv2.resize(image, None, fx=TRACE_SCALE, fy=TRACE_SCALE, interpolation=cv2.INTER_AREA)
small = cv2.GaussianBlur(small, (0, 0), 0.2)
mask = (small < THRESHOLD).astype(np.uint8)
count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
component_ids = [int(i) for i in np.argsort(stats[1:, cv2.CC_STAT_AREA])[::-1][:2] + 1]

# Bounds from the unscaled source include the complete anti-aliased silhouette.
full_mask = (image < 250).astype(np.uint8)
full_count, full_labels, full_stats, _ = cv2.connectedComponentsWithStats(full_mask, 8)
full_ids = [int(i) for i in np.argsort(full_stats[1:, cv2.CC_STAT_AREA])[::-1][:2] + 1]
selected_boxes = [full_stats[i] for i in full_ids]
x0 = min(int(s[cv2.CC_STAT_LEFT]) for s in selected_boxes)
y0 = min(int(s[cv2.CC_STAT_TOP]) for s in selected_boxes)
x1 = max(int(s[cv2.CC_STAT_LEFT] + s[cv2.CC_STAT_WIDTH]) for s in selected_boxes)
y1 = max(int(s[cv2.CC_STAT_TOP] + s[cv2.CC_STAT_HEIGHT]) for s in selected_boxes)
out_w, out_h = x1 - x0, y1 - y0

paths = {}
qa_components = []
for key, label_id in zip(("letter-M", "symbol-plus"), component_ids):
    bitmap = potrace.Bitmap(labels == label_id)
    traced = bitmap.trace(
        turdsize=2,
        turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
        alphamax=1.0,
        opticurve=True,
        opttolerance=0.2,
    )
    curves = [c for c in traced.curves if not is_canvas_curve(c)]
    paths[key] = [curve_to_path(c, TRACE_SCALE, x0, y0) for c in curves]
    stat = stats[label_id]
    qa_components.append({
        "id": key,
        "sourceAreaPx": int(stat[cv2.CC_STAT_AREA]),
        "sourceBBox": [int(stat[cv2.CC_STAT_LEFT]), int(stat[cv2.CC_STAT_TOP]), int(stat[cv2.CC_STAT_WIDTH]), int(stat[cv2.CC_STAT_HEIGHT])],
        "closedContours": len(curves),
        "segments": [len(c.segments) for c in curves],
    })

svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<!--
  M+ vector contours traced from source/layout.png
  Source raster: {width} x {height} px
  Nominal working size: {out_w} x {out_h} mm (1 source px = 1 mm for convenience).
  Physical size was not supplied: scale proportionally before production.
  Geometry: two objects, {sum(len(v) for v in paths.values())} closed contours, Bezier curves.
-->
<svg xmlns="http://www.w3.org/2000/svg"
     width="{out_w}mm" height="{out_h}mm"
     viewBox="0 0 {out_w} {out_h}"
     version="1.1">
  <title>Буквы М+ — контуры по присланному макету</title>
  <desc>Только контуры, без заливки. Масштаб условный: 1 единица = 1 пиксель исходника.</desc>
  <g id="cut-contours" fill="none" stroke="#D4002A" stroke-width="0.35"
     stroke-linecap="round" stroke-linejoin="round">
    <path id="letter-M" data-name="Буква М"
          d="{' '.join(paths['letter-M'])}"/>
    <path id="symbol-plus" data-name="Знак +"
          d="{' '.join(paths['symbol-plus'])}"/>
  </g>
</svg>
'''
OUT_SVG.write_text(svg, encoding="utf-8")

# Full-canvas variants make visual QA against the source straightforward.
def full_svg(fill, stroke, background=None, overlay=False):
    bg = f'<rect width="{width}" height="{height}" fill="{background}"/>' if background else ""
    content = []
    if overlay:
        content.append(f'<image href="source/layout.png" x="0" y="0" width="{width}" height="{height}" opacity="0.42"/>')
    content.append(
        f'<g transform="translate({x0} {y0})" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" '
        f'stroke-width="{0.65 if overlay else 0.35}" stroke-linecap="round" stroke-linejoin="round">'
    )
    content.append(f'<path id="letter-M-preview" d="{" ".join(paths["letter-M"])}"/>')
    content.append(f'<path id="symbol-plus-preview" d="{" ".join(paths["symbol-plus"])}"/>')
    content.append('</g>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
        f'{bg}{"".join(content)}</svg>'
    )

(ROOT / "preview-contours.svg").write_text(full_svg("none", "#D4002A", "#FFFFFF"), encoding="utf-8")
(ROOT / "preview-fill.svg").write_text(full_svg("#111111", "none", "#FFFFFF"), encoding="utf-8")
(ROOT / "preview-overlay.svg").write_text(full_svg("none", "#D4002A", "#FFFFFF", overlay=True), encoding="utf-8")

qa = {
    "source": str(SOURCE.name),
    "sourceSizePx": [width, height],
    "outputNominalMm": [out_w, out_h],
    "scaleNote": "Physical dimensions were not supplied. Nominal 1 source px = 1 mm; resize proportionally.",
    "threshold": THRESHOLD,
    "traceScale": TRACE_SCALE,
    "objects": qa_components,
    "totalClosedContours": sum(len(v) for v in paths.values()),
}
(ROOT / "qa-report.json").write_text(json.dumps(qa, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(qa, ensure_ascii=False, indent=2))
