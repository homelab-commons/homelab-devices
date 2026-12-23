"""IKEA MYGGBETT door/window sensor, 82 x 17 mm per part.

First draft: the sensor on the left, the magnet on the right.
"""

from shapes import *

W, H = 17 * MM, 82 * MM


def front(dev):
    case = dict(fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5)
    x = W + 4 * MM
    out = [rect(0, 0, W, H, rx=W / 2, id=f"{dev}-sensor", **case),
           rect(x, 0, W, H, rx=W / 2, id=f"{dev}-magnet", **case)]
    out += [path(f"M{u} {0.77 * H} h{W}", stroke="#c4c7ca", stroke_width=2) for u in (0, x)]
    out += [circle(W / 2, 0.11 * H, 4, fill="#3a3d41"),
            circle(W / 2, 0.21 * H, 0.2 * W, fill="#f7f7f4", stroke="#aeb1b4", stroke_width=1.5)]
    return View((-4, -4, x + W + 8, H + 8), [], out)


VIEWS = {"front": front}
