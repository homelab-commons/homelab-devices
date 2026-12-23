"""IKEA MYGGSPRAY motion sensor, 72 mm across, 39.5 mm deep.

After an almost straight picture at techtest.org.
"""

from shapes import *

W = 72 * MM


def front(dev):
    r = W / 2
    out = [circle(r, r, r, id=f"{dev}-case", fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5),
           circle(r, r, r * 0.565, id=f"{dev}-lens", fill="#d9dbde", stroke="#aeb1b4", stroke_width=1.5),
           circle(r - 8, r - 8, r * 0.4, fill="#e6e8ea"),
           circle(r, r * (1 - 0.69), r * 0.045, id=f"{dev}-led", fill="#55595f", stroke="#8d9298")]
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front}
