"""IKEA ASKVADER on/off switch (E1836), 67 x 53 x 31 mm.

First draft after IKEA's pictures, taken at an angle.
"""

from shapes import *

D, H = 53 * MM, 31 * MM
P = 12 * MM  # the plug stands out on the left


def top(dev):
    w = 67 * MM
    out = [rect(P, 0, w - P, D, rx=14, id=f"{dev}-case", fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5),
           rect(0, D / 2 - 36, P, 72, rx=8, id=f"{dev}-plug", fill="#e6e8ea", stroke="#aeb1b4", stroke_width=1.5),
           circle(P + 110, D / 2, 22, fill="#f7f7f4", stroke="#aeb1b4", stroke_width=1.5),
           path(f"M{P + 101} {D / 2 - 7} A11 11 0 1 0 {P + 119} {D / 2 - 7} M{P + 110} {D / 2 - 14} V{D / 2}",
                fill="none", stroke="#6b7076", stroke_width=3),
           rect(P + 162, D / 2 - 4, 8, 8, fill="#8d9298"),
           poly([(P + 185, D / 2 - 7), (P + 197, D / 2), (P + 185, D / 2 + 7)], fill="#b9bcbf")]
    return View((-4, -4, w + 8, D + 8), [], out)


def end(dev):
    return [rect(0, 0, D, H, rx=8, id=f"{dev}-case", fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5),
            rect(D / 2 - 46, H / 2 - 44, 92, 88, rx=28, fill="#e6e8ea", stroke="#aeb1b4", stroke_width=1.5)]


def left(dev):
    pins = [circle(D / 2 + x, H / 2 + y, 6, fill="#b4b8bd", stroke="#55595f") for x, y in ((0, -13), (-15, 13), (15, 13))]
    plug = [rect(D / 2 - 36, H / 2 - 34, 72, 68, rx=20, fill="#3a3d41", stroke="#8d9298", stroke_width=3), *pins]
    return View((-4, -4, D + 8, H + 8), [], end(dev) + [port(dev, "input", (D / 2 - 38, H / 2 - 38, 76, 76), plug)])


def right(dev):
    holes = [circle(D / 2 + x, H / 2 + y, 7, fill="#0b0c0e") for x, y in ((0, -13), (-15, 13), (15, 13))]
    socket = [rect(D / 2 - 36, H / 2 - 34, 72, 68, rx=20, fill="#d9dbde", stroke="#8d9298", stroke_width=3), *holes]
    return View((-4, -4, D + 8, H + 8), [], end(dev) + [port(dev, "output", (D / 2 - 38, H / 2 - 38, 76, 76), socket)])


VIEWS = {"top": top, "left": left, "right": right}
