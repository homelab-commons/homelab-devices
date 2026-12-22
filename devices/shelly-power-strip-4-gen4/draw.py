"""Shelly Power Strip 4 Gen4, 237 x 56 mm.

Size from Shelly's data sheet, layout after its product photo (seen at an
angle, so the distances are estimates). Outputs count from 0 at the cable.
"""

from shapes import *


def top(dev, black=False):
    w, h = 948, 224
    body, edge, ink = (("#2b2d31", "#17181a"), "#0b0c0e", "#6b7076") if black else (("#ffffff", "#e6e8eb"), "#aeb3b9", "#b4b8bd")
    well, floor, brand = ("#141518", "#0b0c0e", "#e8eaed") if black else ("#d5d8dc", "#f4f5f7", "#2f6fd6")
    defs = [gradient(f"{dev}-body", *body)]
    cord = "#17181a" if black else "#e6e8eb"
    out = [rect(-70, h / 2 - 15, 40, 30, fill=cord, stroke=edge), rect(-34, h / 2 - 20, 40, 40, rx=5, fill=cord, stroke=edge),
           path("".join(f"M{x} {h / 2 - 19} V{h / 2 + 19} " for x in (-26, -17, -8)), stroke=edge, stroke_width=2.5),
           rect(0, 0, w, h, rx=104, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=edge, stroke_width=1.5),
           circle(78, h / 2, 27, fill="none", stroke=ink, stroke_width=3) + text(78, h / 2 + 13, "S", 38, ink, font_style="italic", font_weight="bold")]
    for i in range(4):
        cx, cy = 230 + i * 196, h / 2 - 10
        clip = rect(cx - 9, cy - 80, 18, 24, rx=2, fill="#8d9298", stroke="#5a5e64") + rect(cx - 9, cy + 56, 18, 24, rx=2, fill="#8d9298", stroke="#5a5e64")
        out.append(port(dev, f"output{i}", "230 V AC, 12 A", (cx - 92, cy - 92, 184, 184),
                        [circle(cx, cy, 92, fill="#f4f8fb" if not black else "#3a3d41", stroke=edge, stroke_width=1.5),
                         circle(cx, cy, 80, fill=well, stroke=edge), circle(cx, cy, 68, fill=floor), clip,
                         circle(cx - 38, cy, 10, fill="#17181a", stroke=ink), circle(cx + 38, cy, 10, fill="#17181a", stroke=ink),
                         text(cx, cy + 34, "Shelly", 15, brand, font_style="italic", font_weight="bold")]))
        out.append(el("g", circle(cx - 84, h - 30, 13, fill="#5dd46a", opacity="0.35") + circle(cx - 84, h - 30, 11, fill=body[1], stroke=ink, stroke_width=2),
                      id=f"{dev}-button{i + 1}"))
    return View((-74, -4, w + 78, h + 8), defs, out)


VIEWS = {"top": top, "top-black": lambda dev: top(dev, black=True)}
