"""Philips Hue dimmer switch RWL021 in its wall plate, 70 x 14 x 115 mm.

After the straight picture at zigbee2mqtt.
"""

from shapes import *

W, H = 70 * MM, 115 * MM
K = W / 244
INK = "#8d9298"


def X(px):
    return (px - 133) * K


def Y(px):
    return (px - 58) * K


def sun(x, y, r):
    rays = "".join(f"M{n(x + r * a)} {n(y + r * b)} L{n(x + r * 2 * a)} {n(y + r * 2 * b)} "
                   for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
    return circle(x, y, r * 0.7, fill=INK) + path(rays, stroke=INK, stroke_width=1.3)


def front(dev):
    x, y, w = X(196), Y(80), 117 * K
    out = [rect(0, 0, W, H, rx=8, id=f"{dev}-plate", fill="#eeefee", stroke="#b9bcbf", stroke_width=1.5),
           rect(x, y, w, 330 * K, rx=9, id=f"{dev}-switch", fill="#f7f7f6", stroke="#b9bcbf", stroke_width=1.5)]
    out += [path(f"M{n(x)} {n(Y(v))} h{n(w)}", stroke="#c4c7ca", stroke_width=1.2) for v in (189, 249, 309)]
    cx = X(254.5)
    out += [rect(cx - 1, Y(135), 2, 18 * K, fill=INK), sun(cx, Y(219), 4.5), sun(cx, Y(279), 3),
            circle(cx, Y(353), 9 * K, fill="none", stroke=INK, stroke_width=2),
            text(cx, Y(435), "PHILIPS", 11, "#3a3d41", font_weight="bold")]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
