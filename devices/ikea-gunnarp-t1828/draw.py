"""IKEA GUNNARP light panel, round (T1828), 400 mm across, 50 mm deep.

First draft after IKEA's picture, taken at an angle.
"""

from shapes import *

R, F = 200 * MM, 30 * MM


def front(dev):
    out = [circle(R, R, R, id=f"{dev}-case", fill="#e8e9e8", stroke="#b4b8bd", stroke_width=2),
           circle(R, R, R - F + 8, fill="#d5d7d8"),
           circle(R, R, R - F, id=f"{dev}-diffuser", fill="#fbfbfa", stroke="#c4c7ca")]
    return View((-4, -4, 2 * R + 8, 2 * R + 8), [], out)


VIEWS = {"front": front}
