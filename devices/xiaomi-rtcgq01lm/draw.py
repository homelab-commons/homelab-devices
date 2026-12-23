"""Xiaomi Mi motion sensor RTCGQ01LM, a cylinder 30 mm wide and 32.8 mm high.

After Xiaomi's product picture.
"""

from shapes import *


def front(dev):
    defs = [gradient(f"{dev}-lens", "#c4c7ca", "#e9ebec")]
    out = [rect(4, 123, 112, 8.2, rx=3, fill="#d9dbdd", stroke="#a9acb1", stroke_width=1),
           path("M0 9 Q60 -9 120 9 V118 Q120 125 112 126 H8 Q0 125 0 118 Z", id=f"{dev}-case", fill="#f6f7f8", stroke="#a9acb1", stroke_width=1.2),
           path("M0 108 H120 M0 14 Q60 6 120 14", fill="none", stroke="#c3c6c9", stroke_width=1),
           rect(1, 18, 118, 89, rx=8, fill="#eceeef", stroke="#c3c6c9", stroke_width=1),
           rect(7, 22, 107, 82, rx=5, id=f"{dev}-lens-window", fill=f"url(#{dev}-lens)", stroke="#a9acb1", stroke_width=1)]
    out += [path(f"M{x} 22 V104", stroke="#b9bcc0", stroke_width=0.8, fill="none") for x in (34, 74, 97)]
    return View((-4, -4, 128, 139), defs, out)


VIEWS = {"front": front}
