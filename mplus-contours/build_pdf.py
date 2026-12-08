"""Create a small vector PDF from the generated M+ SVG paths (no Cairo required)."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
SVG = ROOT / "m-plus-contours.svg"
PDF = ROOT / "m-plus-contours.pdf"
MM_TO_PT = 72 / 25.4


def pdf_path(data):
    tokens = re.findall(r"[MLCZ]|-?\d+(?:\.\d+)?", data)
    out = []
    i = 0
    while i < len(tokens):
        command = tokens[i]
        i += 1
        if command == "M":
            out.append(f"{tokens[i]} {tokens[i+1]} m")
            i += 2
        elif command == "L":
            out.append(f"{tokens[i]} {tokens[i+1]} l")
            i += 2
        elif command == "C":
            out.append(f"{tokens[i]} {tokens[i+1]} {tokens[i+2]} {tokens[i+3]} {tokens[i+4]} {tokens[i+5]} c")
            i += 6
        elif command == "Z":
            out.append("h")
        else:
            raise ValueError(f"Unsupported SVG command: {command}")
    return "\n".join(out)


root = ET.parse(SVG).getroot()
ns = {"s": "http://www.w3.org/2000/svg"}
width_mm = float(root.attrib["width"].replace("mm", ""))
height_mm = float(root.attrib["height"].replace("mm", ""))
paths = []
for path_id in ("letter-M", "symbol-plus"):
    node = root.find(f".//s:path[@id='{path_id}']", ns)
    if node is None:
        raise ValueError(f"Missing path {path_id}")
    paths.append(pdf_path(node.attrib["d"]))

width_pt = width_mm * MM_TO_PT
height_pt = height_mm * MM_TO_PT
content = f"""q
0.831 0.000 0.165 RG
0.35 w
1 J
1 j
{MM_TO_PT:.9f} 0 0 {-MM_TO_PT:.9f} 0 {height_pt:.6f} cm
{chr(10).join(paths)}
S
Q
""".encode("ascii")

objects = [
    b"<< /Type /Catalog /Pages 2 0 R >>",
    b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
    (
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width_pt:.4f} {height_pt:.4f}] "
        "/Resources << >> /Contents 4 0 R >>"
    ).encode("ascii"),
    b"<< /Length " + str(len(content)).encode("ascii") + b" >>\nstream\n" + content + b"endstream",
    b"<< /Title (M+ contours) /Producer (SM contour tracer) >>",
]

pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
offsets = [0]
for number, obj in enumerate(objects, 1):
    offsets.append(len(pdf))
    pdf.extend(f"{number} 0 obj\n".encode("ascii"))
    pdf.extend(obj)
    pdf.extend(b"\nendobj\n")
xref_at = len(pdf)
pdf.extend(f"xref\n0 {len(objects)+1}\n".encode("ascii"))
pdf.extend(b"0000000000 65535 f \n")
for offset in offsets[1:]:
    pdf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
pdf.extend(
    f"trailer\n<< /Size {len(objects)+1} /Root 1 0 R /Info 5 0 R >>\n"
    f"startxref\n{xref_at}\n%%EOF\n".encode("ascii")
)
PDF.write_bytes(pdf)
print(PDF, len(pdf), "bytes", f"{width_mm} x {height_mm} mm")
