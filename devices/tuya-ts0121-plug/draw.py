"""Tuya TS0121 smart plug, EU version with 16 A, about 50 x 50 mm.

After pictures taken at an angle. Size and socket come from the sister model
TS011F.
"""

from shapes import *

W = 50 * MM
EDGE = "#b4b8bd"


def schuko(dev, name, cx, cy, turn=0):
    """A Schuko socket, 44 mm wide, earth clips at the top and bottom."""
    out = [circle(cx, cy, 88, fill="#dfe1e4", stroke="#aeb3b9", stroke_width=1.2), circle(cx, cy, 78, fill="#eef0f1", stroke="#c9ccd0")]
    out += [rect(cx + a, cy - 10, 16, 20, rx=1, fill="#d0d3d8", stroke="#b4b8bd", stroke_width=0.8) for a in (-86, 70)]
    out += [rect(cx - 8, cy + a, 16, 22, rx=2, fill="#a9adb2", stroke="#6b7076", stroke_width=0.8) for a in (-85, 63)]
    out += [circle(cx + a, cy, 11, fill="#2a2d31", stroke="#8d9298") for a in (-38, 38)]
    return port(dev, name, (cx - 88, cy - 88, 176, 176), [el("g", "".join(out), transform=f"rotate({turn} {n(cx)} {n(cy)})")])


def case(dev):
    return rect(0, 0, W, W, rx=34, id=f"{dev}-case", fill="#f4f5f6", stroke=EDGE, stroke_width=1.5)


def front(dev):
    return View((-4, -4, W + 8, W + 8), [], [case(dev), schuko(dev, "socket", W / 2, W / 2)])


def rear(dev):
    c = W / 2
    plug = [circle(c, c, 74, fill="#eceef0", stroke=EDGE, stroke_width=1.5), rect(c - 8, c - 74, 16, 148, fill="#a9adb2", stroke="#6b7076", stroke_width=0.8),
            rect(c - 12, c - 24, 24, 56, fill="#eceef0"), circle(c, c - 40, 8, fill="#2a2d31", stroke="#6b7076")]
    plug += [rect(c + a, c - 14, 14, 28, rx=2, fill="#d5d8dc", stroke=EDGE) for a in (-73, 59)]
    plug += [circle(c + a, c, 9.6, fill="#b9bdc2", stroke="#6b7076") + circle(c + a, c, 5.5, fill="#d5d8dc") for a in (-38, 38)]
    return View((-4, -4, W + 8, W + 8), [], [case(dev), port(dev, "plug", (c - 74, c - 74, 148, 148), plug)])


VIEWS = {"front": front, "rear": rear}
