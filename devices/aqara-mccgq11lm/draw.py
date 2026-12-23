"""Aqara door and window sensor MCCGQ11LM, 22 x 41 mm, with its magnet.

After the line drawing in the manual and a product picture."""

from shapes import *

LINE = {"stroke": "#b9bcc0", "stroke_width": 1.2}


def front(dev):
    out = [rect(0, 0, 88, 164, rx=18, id=f"{dev}-case", fill="#f4f4f3", **LINE),
           circle(44, 134, 2, fill="#55585d"),
           rect(104, 38, 44, 90, rx=11, id=f"{dev}-magnet", fill="#f4f4f3", **LINE)]
    return View((-4, -4, 156, 172), [], out)


VIEWS = {"front": front}
