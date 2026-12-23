"""IKEA GUNNARP light panel 40 x 40 cm (T1829), 400 x 400 x 50 mm.

First draft after IKEA's picture, taken at an angle.
"""

from shapes import *

W, F = 400 * MM, 30 * MM


def front(dev):
    out = [rect(0, 0, W, W, rx=4, id=f"{dev}-case", fill="#e8e9e8", stroke="#b4b8bd", stroke_width=2),
           rect(F - 8, F - 8, W - 2 * F + 16, W - 2 * F + 16, fill="#d5d7d8"),
           rect(F, F, W - 2 * F, W - 2 * F, id=f"{dev}-diffuser", fill="#fbfbfa", stroke="#c4c7ca")]
    out += [circle(x, y, 4, fill="#c4c7ca", stroke="#8d9298") for x, y in ((14, F - 14), (W - 14, F - 14))]
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front}
