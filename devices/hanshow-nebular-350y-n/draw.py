"""Hanshow 3.5 inch electronic shelf label, black, white and yellow.

After a straight photo; scale from the 3.5 inch screen, about 104 x 54 mm."""

from shapes import *

S = MM / 19.16  # drawing units per pixel of the photo


def box(x0, y0, x1, y1, **kw):
    return rect((x0 - 55) * S, (y0 - 38) * S, (x1 - x0) * S, (y1 - y0) * S, **kw)


def front(dev):
    w, h = 2000 * S, 1037 * S
    out = [box(55, 38, 2055, 1075, rx=8, id=f"{dev}-case", fill="#f1f2ee", stroke="#b9bcc0", stroke_width=1.2),
           box(262, 140, 1845, 982, rx=5, fill="#c9cbc8"),
           box(295, 172, 1810, 950, id=f"{dev}-screen", fill="#d3ab14", stroke="#1b1d1c", stroke_width=1),
           circle((1920 - 55) * S, (195 - 38) * S, 6, id=f"{dev}-led", fill="#d9dbd2", stroke="#3a3d40", stroke_width=1.5),
           text(w / 2, h / 2 + 12, "21.5 \u00b0C", 34, "#1b1d1c")]
    return View((-4, -4, w + 8, h + 8), [], out)


VIEWS = {"front": front}
