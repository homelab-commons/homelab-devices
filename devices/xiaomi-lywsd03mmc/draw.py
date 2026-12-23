"""Xiaomi Mi Temperature and Humidity Monitor 2 LYWSD03MMC, 43 x 43 mm.

After Xiaomi's product picture.
"""

from shapes import *


def front(dev):
    ink = "#1b1d1c"
    out = [rect(0, 0, 172, 172, rx=27, id=f"{dev}-case", fill="#f1f1f2", stroke="#b9bcc0", stroke_width=1.5),
           rect(28, 30, 115, 113, rx=6, fill="#a5aba7", stroke="#8b918d", stroke_width=1.5),
           el("g", text(76, 88, "21.5", 44, ink) + text(131, 88, "\u00b0C", 17, ink)
              + text(96, 126, "40", 31, ink) + text(123, 126, "%", 15, ink), id=f"{dev}-screen")]
    return View((-4, -4, 180, 180), [], out)


VIEWS = {"front": front}
