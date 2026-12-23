"""IKEA FYRTUR roller blind (E1757), 120 cm fabric, 1243 x 1950 mm.

Widths and length after IKEA's dimension drawing, parts after the straight picture.
"""

from shapes import *

W, H = 1243 * MM, 1950 * MM


def front(dev):
    def r(x, y, w, h, **kw):
        return rect(x * MM, y * MM, w * MM, h * MM, **kw)

    metal = dict(fill="#d9dbdd", stroke="#8d9298", stroke_width=3)
    out = [r(37, 100, 1170, 1830, id=f"{dev}-fabric", fill="#85878a", stroke="#6b6d70", stroke_width=3)]
    out += [r(x, 0, 18, 107, rx=24, **metal) for x in (0, 1225)]
    out += [r(0, 0, 1243, 36, id=f"{dev}-cassette", **metal),
            r(11, 3, 106, 30, rx=6, id=f"{dev}-battery-cover", **metal),
            r(18, 43, 1207, 63, id=f"{dev}-roller", fill="#6f7174", stroke="#4c4e51", stroke_width=3),
            r(18, 1926, 1207, 24, rx=10, id=f"{dev}-bar", **metal)]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
