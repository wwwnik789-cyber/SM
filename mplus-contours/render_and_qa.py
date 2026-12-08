"""Render SVG previews and compare the traced vector geometry with the source."""
from pathlib import Path
import json

import cv2
import numpy as np
import resvg_py

ROOT = Path(__file__).resolve().parent

for name in ("preview-contours", "preview-fill", "preview-overlay"):
    png = resvg_py.svg_to_bytes(
        svg_path=str(ROOT / f"{name}.svg"),
        resources_dir=str(ROOT),
        background="#ffffff",
    )
    (ROOT / f"{name}.png").write_bytes(png)

source = cv2.imread(str(ROOT / "source" / "layout.png"), cv2.IMREAD_GRAYSCALE)
fill = cv2.imread(str(ROOT / "preview-fill.png"), cv2.IMREAD_GRAYSCALE)
mask = (source < 245).astype(np.uint8)
count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
ids = np.argsort(stats[1:, cv2.CC_STAT_AREA])[::-1][:2] + 1
reference = np.isin(labels, ids).astype(np.uint8)
vector = (fill < 128).astype(np.uint8)
intersection = np.logical_and(reference, vector).sum()
union = np.logical_or(reference, vector).sum()
iou = float(intersection / union)

reference_edges = cv2.Canny(reference * 255, 50, 150) > 0
vector_edges = cv2.Canny(vector * 255, 50, 150) > 0
distance_to_reference = cv2.distanceTransform((~reference_edges).astype(np.uint8), cv2.DIST_L2, 3)
distance_to_vector = cv2.distanceTransform((~vector_edges).astype(np.uint8), cv2.DIST_L2, 3)
d1 = distance_to_vector[reference_edges]
d2 = distance_to_reference[vector_edges]
all_distances = np.concatenate([d1, d2])
comparison = {
    "referenceMaskPixels": int(reference.sum()),
    "vectorMaskPixels": int(vector.sum()),
    "intersectionOverUnion": round(iou, 5),
    "meanSymmetricEdgeDistancePx": round(float((d1.mean() + d2.mean()) / 2), 4),
    "p95SymmetricEdgeDistancePx": round(float(np.percentile(all_distances, 95)), 4),
    "maxSymmetricEdgeDistancePx": round(float(all_distances.max()), 4),
}
comparison["status"] = "PASS" if iou >= 0.88 and comparison["p95SymmetricEdgeDistancePx"] <= 2.0 else "REVIEW"

qa_path = ROOT / "qa-report.json"
qa = json.loads(qa_path.read_text(encoding="utf-8"))
qa["rasterComparison"] = comparison
qa_path.write_text(json.dumps(qa, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(comparison, ensure_ascii=False, indent=2))
