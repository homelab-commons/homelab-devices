"""Homematic IP HmIP-SLO outdoor light sensor, 52 x 65 x 34 mm.

After the maker's product pictures.
"""

from shapes import *

W, H, D = 52 * MM, 65 * MM, 34 * MM
BODY, EDGE = "#f6f6f4", "#b4b7ba"


def mapper(x0, x1, y0, y1, w, h):
    """Picture pixels to drawing units."""
    def p(px, py):
        return f"{n((px - x0) * w / (x1 - x0))} {n((py - y0) * h / (y1 - y0))}"
    return p


def front(dev):
    p = mapper(103, 495, 17, 603, W, H)
    dy = 0
    out = [path(f"M{p(118, 45 + dy)} Q{p(306, -8 + dy)} {p(492, 45 + dy)} L{p(495, 553 + dy)} L{p(420, 602 + dy)} "
                f"H{p(183, 0).split()[0]} L{p(103, 553 + dy)} Z", id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           path(f"M{p(118, 45 + dy)} Q{p(306, 72 + dy)} {p(492, 45 + dy)} M{p(190, 57 + dy)} L{p(183, 601 + dy)} "
                f"M{p(420, 57 + dy)} L{p(422, 601 + dy)}", fill="none", stroke="#d3d5d7", stroke_width=1.2),
           text(*map(float, p(308, 450).split()), "homematic IP", 17, "#55595d"),
           path(f"M{p(247, 600)} V{p(0, 515).split()[1]} Q{p(303, 447)} {p(362, 515)} V{p(0, 600).split()[1]} Z",
                id=f"{dev}-sensor-window", fill="#d7dcdf", stroke="#8d9298"),
           rect(*map(float, p(268, 515).split()), 68 * W / 392, 60 * H / 586, rx=2, fill="#aab1b4"),
           rect(*map(float, p(296, 530).split()), 16 * W / 392, 16 * H / 586, fill="#6f6488")]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    p = mapper(1375, 1665, 5, 603, D, H)
    out = [path(f"M{p(1397, 30)} L{p(1442, 13)} L{p(1605, 5)} L{p(1624, 18)} L{p(1642, 600)} L{p(1375, 600)} Z",
                id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           path(f"M{p(1545, 45)} L{p(1530, 600)}", fill="none", stroke="#d3d5d7", stroke_width=1.2),
           path(f"M{p(1580, 452)} H{p(1665, 0).split()[0]} V{p(0, 603 - 3).split()[1]} H{p(1580, 0).split()[0]} Z",
                id=f"{dev}-mount", fill="#ececea", stroke=EDGE)]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right}
