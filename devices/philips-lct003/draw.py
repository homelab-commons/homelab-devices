"""Philips Hue White and color ambiance GU10 (LCT003), about 50 mm across and 72 mm long.

First draft after a small picture; scale from the GU10 base.
"""

from shapes import *

W = 50 * MM
C = W / 2
CASE = dict(fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5)


def front(dev):
    pins = []
    for s in (-1, 1):
        x = C + s * 5 * MM
        pins += [rect(x - 6, 270, 12, 14, fill="#b4b8bd", stroke="#6b7076"),
                 rect(x - 10, 280, 20, 9, rx=2, fill="#b4b8bd", stroke="#6b7076")]
    out = pins + [rect(C - 46, 185, 92, 87, rx=6, id=f"{dev}-base", **CASE),
                  path(f"M6 40 H{W - 6} C{W - 8} 110 {C + 50} 140 {C + 46} 188 H{C - 46} C{C - 50} 140 8 110 6 40 Z",
                       id=f"{dev}-case", **CASE),
                  rect(0, 14, W, 28, rx=12, id=f"{dev}-rim", **CASE),
                  path(f"M50 14 Q{C} -8 {W - 50} 14 Z", fill="#e3e5e7", stroke="#b9bcbf"),
                  text(C, 80, "PHILIPS", 17, fill="#8d9298", font_weight="bold")]
    return View((-4, -4, W + 8, 297), [], out)


VIEWS = {"front": front}
