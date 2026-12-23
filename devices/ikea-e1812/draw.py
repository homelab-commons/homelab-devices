"""IKEA TRADFRI shortcut button (E1812), 45 x 45 x 13 mm, without a sticker.

After IKEA's product pictures.
"""

from shapes import *

W = 45 * MM


def front(dev):
    out = [rect(0, 0, W, W, rx=42, id=f"{dev}-case", fill="#eeefed", stroke="#b9bcbf", stroke_width=1.5),
           rect(8, 8, W - 16, W - 16, rx=34, id=f"{dev}-button", fill="#f7f8f6", stroke="#d3d5d6", stroke_width=1.5)]
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front}
