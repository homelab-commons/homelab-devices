"""Philips Hue Play light bar, 44 x 36 x 253 mm.

After Philips' dimension drawing and product pictures.
"""

from shapes import *

W, H = 44 * MM, 253 * MM


def front(dev):
    out = [rect(0, 0, W, H, rx=W / 2, id=f"{dev}-case", fill="#232427", stroke="#0b0c0e", stroke_width=1.5),
           rect(7, 7, W - 14, H - 14, rx=W / 2 - 7, id=f"{dev}-diffuser", fill="#eceded", stroke="#b9bcbf")]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
