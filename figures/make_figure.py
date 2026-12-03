"""Render the documented coordinates as a PNG. Requires Inkscape on PATH."""

from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree as ET

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify import MOVES, SOURCE_PIECES, TARGET_PIECES, point, move


NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
COLORS = ("#F3BE6D", "#A7D0D1", "#C1B0D5", "#AFCB91", "#E9A399")
LABELS = (point(".20", ".044"), point(".20", ".22"), point(".18", ".425"),
          point(".12", ".608"), point(".085", ".77"))
SCALE = 340


def element(parent, tag, **attributes):
    return ET.SubElement(parent, f"{{{NS}}}{tag}", {key.replace("_", "-"): str(value)
                                                    for key, value in attributes.items()})


def text(svg, x, y, label, size, anchor="start", weight="normal", color="#192e30"):
    element(svg, "text", x=x, y=y, fill=color, font_family="DejaVu Sans, sans-serif",
            text_anchor=anchor, font_size=size, font_weight=weight).text = label


def panel(svg, offset, baseline, pieces, labels):
    def screen(vertex):
        x, v = vertex
        return offset + SCALE * float(x), baseline - SCALE * float(v)

    for idx, (piece, label) in enumerate(zip(pieces, labels, strict=True)):
        points = " ".join(f"{x:.8f},{y:.8f}" for x, y in map(screen, piece))
        element(svg, "polygon", points=points, fill=COLORS[idx], stroke="#263d40",
                stroke_width=2.2, stroke_linejoin="round")
        x, y = screen(label)
        text(svg, x, y + 6.5, str(idx + 1), 19, "middle", "bold")


def main():
    svg = ET.Element(f"{{{NS}}}svg", width="1620", height="555", viewBox="0 0 1620 555")
    element(svg, "rect", width=1620, height=555, fill="#ffffff")
    text(svg, 72, 45, "Source triangle", 28, weight="bold")
    text(svg, 534, 45, "Reassembled triangle", 28, weight="bold")
    text(svg, 72, 80, "Physical coordinates shown. Both diagrams enlarge vertical distances 1,000×.", 19,
         color="#4c6263")

    baseline = 484
    panel(svg, 72, baseline, SOURCE_PIECES, LABELS)
    end_labels = tuple(move((label,), motion)[0] for label, motion in zip(LABELS, MOVES))
    panel(svg, 534, baseline, TARGET_PIECES, end_labels)

    text(svg, 72, 129, "(0, 1/1000)", 17, "middle")
    text(svg, 72, 515, "(0, 0)", 17, "middle")
    text(svg, 412, 515, "(1, 0)", 17, "middle")
    text(svg, 534, 354, "(0, 1/3000)", 17, "middle")
    text(svg, 534, 515, "(0, 0)", 17, "middle")
    text(svg, 1554, 515, "(3, 0)", 17, "middle")

    output = HERE / "dissection.png"
    subprocess.run(["inkscape", "--pipe", "--export-type=png", "--export-width=2430",
                    f"--export-filename={output}"], input=ET.tostring(svg), check=True)


if __name__ == "__main__":
    main()
