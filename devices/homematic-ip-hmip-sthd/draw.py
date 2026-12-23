"""Homematic IP HmIP-STHD temperature and humidity sensor in its 86 mm frame.

After the maker's product pictures.
"""

from shapes import *

W = H = 86 * MM
K = W / 496  # picture pixels


def box(x1, y1, x2, y2, **kw):
    return rect((x1 - 7) * K, (y1 - 7) * K, (x2 - x1) * K, (y2 - y1) * K, **kw)


def at(x, y):
    return (x - 7) * K, (y - 7) * K


def front(dev):
    seam = "M{} {} Q{} {} {} {}".format(*map(n, (*at(90, 291), *at(253, 301), *at(416, 291))))
    out = [rect(0, 0, W, H, rx=4, id=f"{dev}-case", fill="#f4f4f2", stroke="#b9bbbd", stroke_width=1.2),
           box(90, 91, 416, 416, rx=4, fill="#fcfcfb", stroke="#55585c", stroke_width=1.2),
           path(seam, fill="none", stroke="#c3c5c7", stroke_width=1.2),
           text(*at(253, 116), "homematic IP", 12.5, "#6b6f73"),
           box(138, 123, 369, 241, id=f"{dev}-screen", fill="#b9c4bc", stroke="#7d847f"),
           text(*at(246, 214), "21.0", 59, "#1b1f1d", font_weight="bold"),
           text(*at(340, 156), "°C", 15, "#1b1f1d"),
           box(233, 252, 274, 293, rx=5, fill="#fff", stroke="#8d9298"),
           box(243, 262, 264, 283, rx=3, fill="none", stroke="#2f86a8", stroke_width=2.2)]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    d = 25 * MM
    kx, ky = d / 131, H / 497

    def b(x1, y1, x2, y2, **kw):
        return rect((x1 - 697) * kx, (y1 - 533) * ky, (x2 - x1) * kx, (y2 - y1) * ky, **kw)

    pts = [(750, 533), (762, 533), (828, 560), (828, 1000), (784, 1030), (750, 1030)]
    out = [poly([((x - 697) * kx, (y - 533) * ky) for x, y in pts], id=f"{dev}-frame", fill="#f1f1ef", stroke="#b9bbbd"),
           b(697, 613, 750, 930, rx=3, fill="#fafaf9", stroke="#a9acaf"),
           b(697, 618, 704, 815, fill="#9da1a4")]
    return View((-4, -4, d + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right}
