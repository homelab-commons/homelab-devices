"""MiBoxer FUT035Z+ LED strip controller, 74.5 x 36 x 17 mm.

Top after a straight picture, ends after the dimension drawing and the older FUT035Z.
"""

from shapes import *

W, D, H = 74.5 * MM, 36 * MM, 17 * MM
IN = (("v-plus-in", .23), ("v-minus-in", .37))
OUT = (("v-plus-1", .17, "V+"), ("v-plus-2", .32, "V+"), ("cw", .46, "CW"), ("ww", .61, "WW"),
       ("push", .75, "PUSH"), ("gnd", .89, "GND"))
CASE = dict(fill="#f4f4f1", stroke="#b9bcbf", stroke_width=1.5)


def screw_port(dev, name, x, y):
    return port(dev, name, (x - 9, y - 9, 18, 18),
                [circle(x, y, 8.5, fill="#4f9d5d"), screw(x, y, 6)])


def top(dev):
    out = [rect(0, 0, W, D, rx=8, id=f"{dev}-case", **CASE),
           text(W * .42, D * .2, "MiBOXER", 16, fill="#3a3d41", font_weight="bold"),
           text(W * .42, D * .34, "2 in 1 LED Controller", 10, fill="#3a3d41"),
           text(32, D * .66, "INPUT", 8, fill="#3a3d41"),
           circle(22, D * .88, 2.5, fill="#55595f"),
           circle(W * .68, D * .85, 6, fill="#e6e8ea", stroke="#8d9298"),
           text(W * .58, D * .87, "SET", 8, fill="#3a3d41")]
    for name, f in IN:
        out.append(screw_port(dev, name, 22, D * f))
    for name, f, label in OUT:
        out += [screw_port(dev, name, W - 14, D * f), text(W - 28, D * f + 3, label, 7.5, fill="#3a3d41", anchor="end")]
    return View((-4, -4, W + 8, D + 8), [], out)


def entry(dev, name, x, w=14, h=18):
    y = H / 2
    return port(dev, name, (x - w / 2, y - h / 2, w, h),
                [rect(x - w / 2, y - h / 2, w, h, fill="#0b0c0e"), rect(x - w / 2 + 2, y - 3, w - 4, h / 2, fill="#4f9d5d")])


def left(dev):
    out = [rect(0, 0, D, H, rx=3, id=f"{dev}-case", **CASE)]
    out += [entry(dev, name, D * f) for name, f in IN]
    out.append(barrel(dev, "dc", D * .68, H / 2, 13))
    return View((-4, -4, D + 8, H + 8), [], out)


def right(dev):
    out = [rect(0, 0, D, H, rx=3, id=f"{dev}-case", **CASE)]
    out += [entry(dev, name, D * (1 - f), w=12) for name, f, _ in reversed(OUT)]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"top": top, "left": left, "right": right}
