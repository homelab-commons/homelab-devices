"""Homematic IP HmIP-STH temperature and humidity sensor in its 86 mm frame.

After the maker's product picture.
"""

from shapes import *

W = H = 86 * MM
K = W / 496  # picture pixels


def box(x1, y1, x2, y2, **kw):
    return rect((x1 - 1022) * K, (y1 - 531) * K, (x2 - x1) * K, (y2 - y1) * K, **kw)


def front(dev):
    out = [rect(0, 0, W, H, rx=4, id=f"{dev}-case", fill="#f4f4f2", stroke="#b9bbbd", stroke_width=1.2),
           box(1108, 617, 1432, 941, rx=4, fill="#fcfcfb", stroke="#55585c", stroke_width=1.2),
           box(1248, 836, 1290, 878, rx=5, fill="#fff", stroke="#8d9298"),
           box(1258, 846, 1280, 868, rx=3, fill="none", stroke="#2f86a8", stroke_width=2.2),
           text((1270 - 1022) * K, (990 - 531) * K, "homematic IP", 12.5, "#6b6f73")]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
