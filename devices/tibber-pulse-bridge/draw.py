"""Tibber Pulse Bridge, 42 mm across, 70 mm deep with the plug.

After the line drawings in the manual.
"""

from shapes import *

W, L = 42 * MM, 70 * MM
EDGE = "#b4b8bd"


def front(dev):
    r = W / 2
    out = [circle(r, r, r, id=f"{dev}-case", fill="#eceef0", stroke=EDGE, stroke_width=1.5),
           circle(r, r, 72, id=f"{dev}-light-ring", fill="#8d9298"), circle(r, r, 69, id=f"{dev}-button", fill="#f4f5f6", stroke=EDGE),
           text(r, r + 8, "tibber", 27, "#c4c7ca")]
    return View((-4, -4, W + 8, W + 8), [], out)


def top(dev):
    k = L / 927

    def P(*points):
        return [((x - 42) * k + (W - 573 * k) / 2, (954 - y) * k) for x, y in points]

    pins = []
    for px in (200, 455):
        (x0, y1), (x1, y0), (_, ym) = P((px - 32, 680), (px + 32, 954), (0, 888))
        pins += [rect(x0, y0, x1 - x0, y1 - y0, rx=6, fill="#8d9298", stroke="#6b7076"), rect(x0, ym, x1 - x0, y1 - ym, fill="#f4f5f7", stroke=EDGE)]
    base = P((70, 440), (587, 440), (565, 687), (92, 687))
    (x0, y0), (x1, y1) = base[3], base[1]
    out = [port(dev, "mains", (x0, 0, base[2][0] - x0, y1), [*pins, poly(base, fill="#eceef0", stroke=EDGE, stroke_width=1.2, stroke_linejoin="round")]),
           poly(P((100, 27), (558, 27), (575, 60), (83, 60)), fill="#f4f5f6", stroke=EDGE, stroke_linejoin="round"),
           poly(P((58, 52), (598, 52), (614, 70), (603, 420), (590, 437), (65, 437), (54, 420), (42, 70)), id=f"{dev}-case", fill="#f4f5f6", stroke=EDGE, stroke_width=1.5, stroke_linejoin="round")]
    return View((-4, -4, W + 8, L + 8), [], out)


VIEWS = {"front": front, "top": top}
