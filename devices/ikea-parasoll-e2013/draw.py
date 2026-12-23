"""IKEA PARASOLL door/window sensor (E2013), 88 x 18 mm per part.

First draft: the sensor on the left, the magnet on the right.
"""

from shapes import *

W, H = 18 * MM, 88 * MM


def front(dev):
    case = dict(fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5)
    x = W + 4 * MM
    out = [rect(0, 0, W, H, rx=7 * MM, id=f"{dev}-sensor", **case),
           rect(x, 0, W, H, rx=7 * MM, id=f"{dev}-magnet", **case)]
    out += [rect(u + 0.18 * W, 0.2 * H, 0.64 * W, 5, rx=2, fill=c)
            for u, c in ((0, "#8d9298"), (x, "#d9dbde"))]
    return View((-4, -4, x + W + 8, H + 8), [], out)


VIEWS = {"front": front}
