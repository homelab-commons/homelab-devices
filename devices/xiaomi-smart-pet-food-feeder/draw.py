"""Xiaomi Smart Pet Food Feeder, 180 mm wide, 387 mm high.

After the drawings in the manual and the maker's picture.
"""

from shapes import *

W, H = 180 * MM, 387 * MM
LINE = "#a9aaac"


def front(dev):
    out = [rect(0, 0, W, H * 0.69, rx=36, id=f"{dev}-body", fill="#f1f1ef", stroke=LINE, stroke_width=3),
           path(f"M0 {n(0.068 * H)} H{W}", stroke=LINE, stroke_width=2),
           rect(14, H * 0.69, W - 28, H * 0.31, rx=16, id=f"{dev}-outlet", fill="#e2e2e0", stroke=LINE, stroke_width=3),
           el("g", "".join(circle(W - 66, H * r, 5, fill="#8d9298") for r in (0.14, 0.17, 0.2)), id=f"{dev}-leds"),
           rect(8, H * 0.79, W - 16, H * 0.1, rx=12, id=f"{dev}-tray", fill="#b9bdc1", stroke=LINE, stroke_width=3),
           rect(0, H * 0.87, W, H * 0.13, rx=30, id=f"{dev}-bowl", fill="#f1f1ef", stroke=LINE, stroke_width=3)]
    return View((-6, -6, W + 12, H + 12), [], out)


def rear(dev):
    out = [rect(0, 0, W, H, rx=36, id=f"{dev}-body", fill="#f1f1ef", stroke=LINE, stroke_width=3),
           path(f"M0 {n(0.068 * H)} H{W}", stroke=LINE, stroke_width=2),
           rect(W / 2 - 40, 0.068 * H, 80, 34, rx=8, id=f"{dev}-lock", fill="#dcdcda", stroke=LINE, stroke_width=2),
           rect(W * 0.2, H * 0.68, W * 0.6, H * 0.27, rx=14, id=f"{dev}-cord-compartment", fill="#e2e2e0", stroke=LINE, stroke_width=3)]
    cx, cy = W * 0.5, H * 0.9
    out.append(barrel(dev, "power", cx, cy, 16))
    return View((-6, -6, W + 12, H + 12), [], out)


VIEWS = {"front": front, "rear": rear}
