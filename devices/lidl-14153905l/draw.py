"""Lidl Livarno Home floor lamp 14153905L, about 1430 mm high, base about 270 mm.

After product pictures; the maker gives no size.
"""

from shapes import *

K = 1.815 * MM  # units per pixel of the measured picture


def P(x, y):
    return f"{n((x - 130) * K)} {n((y - 62) * K)}"


def front(dev):
    arc = f"M{P(203, 68)} C{P(150, 210)} {P(128, 370)} {P(146, 520)} C{P(160, 660)} {P(200, 760)} {P(232, 812)} L{P(283, 834)}"
    out = [rect((178 - 130) * K, (830 - 62) * K, 147 * K, 12 * K, rx=20, id=f"{dev}-base", fill="#a8988a", stroke="#6f6258", stroke_width=4),
           path(arc, id=f"{dev}-arm", fill="none", stroke="#9c8b7c", stroke_width=72, stroke_linejoin="round"),
           path(f"M{P(206, 74)} C{P(156, 214)} {P(135, 370)} {P(153, 520)} C{P(165, 640)} {P(196, 730)} {P(224, 792)}", id=f"{dev}-light", fill="none", stroke="#f6f0df", stroke_width=36),
           path(f"M{P(222, 793)} C{P(200, 815)} {P(170, 802)} {P(117, 805)}", id=f"{dev}-cord", fill="none", stroke="#17181a", stroke_width=14),
           rect((84 - 130) * K, (799 - 62) * K, 34 * K, 12 * K, rx=30, id=f"{dev}-switch", fill="#17181a")]
    return View((-360, -30, 1800, 5800), [], out)


VIEWS = {"front": front}
