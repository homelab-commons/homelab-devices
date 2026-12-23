"""Philips Hue Lightstrip Plus (LST002): controller and a shortened piece of strip.

First draft, size of the controller about 80 x 35 x 20 mm, after pictures taken at an angle.
"""

from shapes import *

CW, CD, CH = 80 * MM, 35 * MM, 20 * MM
S = 15 * MM  # strip width
CASE = dict(fill="#f4f4f1", stroke="#b9bcbf", stroke_width=1.5)


def top(dev):
    y = CD + 10 * MM
    out = [rect(0, 0, CW, CD, rx=18, id=f"{dev}-controller", **CASE),
           text(CW / 2, CD / 2 + 5, "PHILIPS", 15, fill="#9aa0a6"),
           path(f"M0 {y} H{CW - 20} l12 {S / 3} l-12 {S / 3} l12 {S / 3} H0 Z", id=f"{dev}-strip",
                fill="#efe9e2", stroke="#b9a58f", stroke_width=1.5)]
    out += [rect(x + i * 9, y + S / 2 - 5, 7, 10, rx=1, fill="#f4e9b8", stroke="#b9a58f")
            for x in (30, 130, 230) for i in range(3)]
    return View((-4, -4, CW + 8, y + S + 8), [], out)


def left(dev):
    slot = [rect(CD / 2 - 32, CH / 2 - 10, 64, 20, rx=2, fill="#0b0c0e", stroke="#8d9298")]
    slot += [rect(CD / 2 - 24 + i * 9, CH / 2 - 2, 4, 6, fill=GOLD) for i in range(6)]
    out = [rect(0, 0, CD, CH, rx=10, id=f"{dev}-case", **CASE), port(dev, "strip", (CD / 2 - 32, CH / 2 - 10, 64, 20), slot)]
    return View((-4, -4, CD + 8, CH + 8), [], out)


VIEWS = {"top": top, "left": left}
