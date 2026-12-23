"""Lidl Livarno Home ceiling light HG08008, 260 mm across, 65 mm high.

After a small product picture.
"""

from shapes import *

D, H = 260 * MM, 65 * MM


def front(dev):
    c = D / 2
    out = [circle(c, c, c, id=f"{dev}-case", fill="#e8e9ea", stroke="#a9aaac", stroke_width=3),
           circle(c, c, c - 12, id=f"{dev}-diffuser", fill="#f8f8f7", stroke="#c9ccd1", stroke_width=2)]
    return View((-6, -6, D + 12, D + 12), [], out)


def right(dev):
    out = [rect(20, 0, D - 40, 100, id=f"{dev}-base", fill="#d5d6d7", stroke="#a9aaac", stroke_width=3),
           path(f"M0 100 H{D} V{H - 70} Q{D} {H} {D - 90} {H} H90 Q0 {H} 0 {H - 70} Z", id=f"{dev}-diffuser", fill="#f4f4f3", stroke="#a9aaac", stroke_width=3)]
    # Seen from the right: the face is at the left edge, the base at the right.
    turned = el("g", "".join(out), transform=f"translate({H} 0) rotate(90)")
    return View((-6, -6, H + 12, D + 12), [], [turned])


VIEWS = {"front": front, "right": right}
