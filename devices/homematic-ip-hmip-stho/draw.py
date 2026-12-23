"""Homematic IP HmIP-STHO outdoor temperature and humidity sensor, 59 x 82 x 41 mm.

After the maker's product pictures.
"""

from shapes import *

W, H, D = 59 * MM, 82 * MM, 41 * MM
BODY, EDGE = "#f6f6f4", "#b4b7ba"


def mapper(x0, x1, y0, y1, w, h):
    """Picture pixels to drawing units."""
    def p(px, py):
        return f"{n((px - x0) * w / (x1 - x0))} {n((py - y0) * h / (y1 - y0))}"
    return p


def front(dev):
    p = mapper(103, 495, 640, 1230, W, H)
    dy = 628
    out = [path(f"M{p(118, 45 + dy)} Q{p(306, -8 + dy)} {p(492, 45 + dy)} L{p(495, 553 + dy)} L{p(420, 602 + dy)} "
                f"H{p(183, 0).split()[0]} L{p(103, 553 + dy)} Z", id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           path(f"M{p(118, 45 + dy)} Q{p(306, 72 + dy)} {p(492, 45 + dy)} M{p(190, 57 + dy)} L{p(183, 601 + dy)} "
                f"M{p(420, 57 + dy)} L{p(422, 601 + dy)}", fill="none", stroke="#d3d5d7", stroke_width=1.2),
           text(*map(float, p(308, 1116).split()), "homematic IP", 20, "#55595d")]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    p = mapper(1372, 1670, 630, 1230, D, H)
    out = [path(f"M{p(1402, 650)} L{p(1450, 633)} L{p(1610, 630)} L{p(1630, 648)} L{p(1648, 1228)} L{p(1374, 1228)} Z",
                id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           path(f"M{p(1548, 662)} L{p(1538, 1228)}", fill="none", stroke="#d3d5d7", stroke_width=1.2),
           path(f"M{p(1578, 1090)} H{p(1670, 0).split()[0]} V{p(0, 1230 - 3).split()[1]} H{p(1578, 0).split()[0]} Z",
                id=f"{dev}-mount", fill="#ececea", stroke=EDGE)]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right}
