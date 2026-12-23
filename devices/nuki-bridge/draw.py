"""Nuki Bridge, 60 x 60 x 50 mm without the plug.

After the pictures in the data sheet; the one of the side is slightly turned.
"""

from shapes import *

W, D = 60 * MM, 50 * MM
EDGE = "#b9bcbf"


def front(dev):
    out = [rect(0, 0, W, W, rx=19, id=f"{dev}-case", fill="#fafafa", stroke=EDGE, stroke_width=1.5),
           circle(W / 2, 8.3 * MM, 3.2, id=f"{dev}-led", fill="#17181a"),
           circle(W / 2, 30 * MM, 55.5, id=f"{dev}-button", fill="#fbfbfb", stroke="#aeb3b8", stroke_width=1.5),
           text(W / 2, 53 * MM, "NUKI", 21, "#8d9298", font_weight="bold")]
    return View((-4, -4, W + 8, W + 8), [], out)


def right(dev):
    cy, base, pin = W / 2, 16 * MM, 19 * MM
    x = D + base
    plug = [poly([(D, cy - 29), (x - 3, cy - 27), (x, cy - 22), (x, cy + 22), (x - 3, cy + 27), (D, cy + 29)], fill="#eceef0", stroke=EDGE, stroke_linejoin="round"),
            rect(x, cy - 8, pin, 16, rx=7, fill="#8d9298", stroke="#6b7076"), rect(x, cy - 8, pin * 0.55, 16, fill="#f4f5f7", stroke=EDGE)]
    out = [port(dev, "mains", (D, cy - 29, base + pin, 58), plug),
           rect(0, 0, D, W, rx=8, id=f"{dev}-case", fill="#f6f7f7", stroke=EDGE, stroke_width=1.5),
           path(f"M12 1 V{W - 1}", stroke="#dcdee0", stroke_width=1.2)]
    return View((-4, -4, D + base + pin + 8, W + 8), [], out)


VIEWS = {"front": front, "right": right}
