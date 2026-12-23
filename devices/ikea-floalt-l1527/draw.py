"""IKEA FLOALT light panel 30 x 30 cm (L1527), 300 x 300 x 40 mm.

After IKEA's straight product picture.
"""

from shapes import *

W, H, F = 300 * MM, 300 * MM, 25 * MM


def front(dev):
    out = [rect(0, 0, W, H, rx=3, id=f"{dev}-case", fill="#e4e5e4", stroke="#b4b8bd", stroke_width=2),
           rect(F - 5, F - 5, W - 2 * F + 10, H - 2 * F + 10, fill="#d3d5d6"),
           rect(F, F, W - 2 * F, H - 2 * F, id=f"{dev}-diffuser", fill="#fbfbfa", stroke="#c4c7ca")]
    out += [path(f"M{x} {y} L{u} {v}", stroke="#b4b8bd", stroke_width=1.2)
            for x, y, u, v in ((1, 1, F - 5, F - 5), (W - 1, 1, W - F + 5, F - 5),
                               (1, H - 1, F - 5, H - F + 5), (W - 1, H - 1, W - F + 5, H - F + 5))]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
