"""IKEA VALLHORN motion sensor (E2134), 70 x 70 x 39 mm.

First draft after IKEA's picture, taken at an angle.
"""

from shapes import *

W = 70 * MM


def front(dev):
    c = W / 2
    out = [rect(0, 0, W, W, rx=W * .24, id=f"{dev}-case", fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5),
           circle(c, c, W * .33, id=f"{dev}-lens", fill="#e3e5e7", stroke="#aeb1b4", stroke_width=1.5),
           circle(c - 14, c - 14, W * .22, fill="#eceef0")]
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front}
