"""Homematic IP HmIP-SRH window handle sensor, 32 x 16 x 143 mm.

After the maker's product pictures.
"""

from shapes import *

W, H, D = 32 * MM, 143 * MM, 16 * MM
BODY, EDGE = "#f3f3f1", "#a9acaf"


def front(dev):
    kx, ky = W / 132, H / 593

    def box(x1, y1, x2, y2, **kw):
        return rect((x1 - 238) * kx, (y1 - 8) * ky, (x2 - x1) * kx, (y2 - y1) * ky, **kw)

    def at(x, y):
        return (x - 238) * kx, (y - 8) * ky

    out = [box(238, 8, 370, 314, rx=3, id=f"{dev}-plate", fill=BODY, stroke=EDGE),
           box(238, 318, 369, 601, rx=10, id=f"{dev}-case", fill=BODY, stroke=EDGE),
           box(240, 338, 296, 577, rx=8, id=f"{dev}-battery-lid", fill="#ededeb", stroke=EDGE)]
    out += [circle(*at(303, y), 21 * kx, fill="#fff", stroke=EDGE) for y in (61, 242)]
    out += [circle(*at(303, 151), 28 * kx, fill=BODY, stroke=EDGE),
            box(288, 136, 319, 167, fill="#fff", stroke=EDGE),
            text(*at(303, 115), "R", 10, "#9a9da0"), text(*at(303, 196), "L", 10, "#9a9da0"),
            box(262, 440, 266, 485, rx=1, fill="#d0d2d3"), box(279, 448, 283, 478, rx=1, fill="#d0d2d3"),
            box(311, 520, 336, 545, rx=5, fill="#fff", stroke="#55585c", stroke_width=1.5),
            box(317, 526, 330, 539, rx=2, fill="none", stroke="#2f5f88", stroke_width=1.5)]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    kx, ky = D / 63, H / 593

    def p(x, y):
        return f"{n((x - 1490) * kx)} {n((y - 5) * ky)}"

    out = [path(f"M{p(1540, 5)} L{p(1553, 7)} V{n(595 * ky)} L{p(1500, 598)} Q{p(1490, 592)} {p(1490, 575)} V{n(310 * ky)} "
                f"Q{p(1492, 303)} {p(1504, 302)} L{p(1540, 302)} Z", id=f"{dev}-case", fill=BODY, stroke=EDGE),
           rect(0, 506 * ky, 3 * kx, 26 * ky, rx=1, fill="#55585c")]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right}
