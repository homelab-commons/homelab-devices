"""SONOFF ZBMicro, 31 x 33 x 26.5 mm without the plug.

After the line drawings on the maker's help page.
"""

from shapes import *

W, D, H = 31 * MM, 33 * MM, 26.5 * MM
PLUG = 12 * MM
EDGE = "#b4b8bd"


def front(dev):
    x, y, w, h = W - 9.4 * MM, 6.6 * MM, 6.1 * MM, 13.4 * MM
    socket = [rect(x, y, w, h, rx=1.5, fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2), rect(x + 4, y + 4, 7, h - 8, fill="#e8eaed")]
    out = [rect(0, 0, W, H, rx=19, id=f"{dev}-case", fill="#f4f5f6", stroke=EDGE, stroke_width=1.5),
           rect(6, 6, W - 12, H - 12, rx=14, fill="#fafafa", stroke="#d0d3d8"), port(dev, "usb-out", (x, y, w, h), socket)]
    return View((-4, -4, W + 8, H + 8), [], out)


def top(dev):
    cx, y, back = W / 2, PLUG, PLUG + D
    holes = "".join(rect(cx + a - 5, 22, 10, 9, rx=1, fill="#2a2d31", stroke="#7d8186", stroke_width=0.6) for a in (-12, 12))
    seam = back - 23.7 * MM
    out = [port(dev, "usb-in", (cx - 24, 0, 48, PLUG), [rect(cx - 24, 0, 48, PLUG + 2, rx=1, fill="#c9ccd0", stroke="#6b7076"), holes]),
           rect(1, y, W - 2, D * 0.32, rx=3, fill="#eceef0", stroke=EDGE, stroke_width=1.2),
           poly([(0, seam), (W, seam), (W - 2, back), (2, back)], id=f"{dev}-case", fill="#f4f5f6", stroke=EDGE, stroke_width=1.2, stroke_linejoin="round"),
           circle(cx, back - 9.5 * MM, 12, id=f"{dev}-button", fill="#fafafa", stroke="#8d9298", stroke_width=1.2)]
    out += [circle(cx, back - d * MM, 2.2, id=f"{dev}-led{i + 1}", fill="#8d9298") for i, d in enumerate((16.3, 19.9))]
    return View((-4, -4, W + 8, PLUG + D + 8), [], out)


VIEWS = {"front": front, "top": top}
