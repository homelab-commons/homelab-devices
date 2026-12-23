"""Homematic IP HmIP-WTH-2 wall thermostat in its 86 mm frame.

After the maker's product pictures.
"""

from shapes import *

W = H = 86 * MM
K = W / 494  # picture pixels


def box(x1, y1, x2, y2, **kw):
    return rect((x1 - 7) * K, (y1 - 6) * K, (x2 - x1) * K, (y2 - y1) * K, **kw)


def at(x, y):
    return (x - 7) * K, (y - 6) * K


def front(dev):
    out = [rect(0, 0, W, H, rx=4, id=f"{dev}-case", fill="#f4f4f2", stroke="#b9bbbd", stroke_width=1.2),
           box(91, 90, 418, 417, rx=4, fill="#fcfcfb", stroke="#55585c", stroke_width=1.2),
           path(f"M{n(at(91, 291)[0])} {n(at(91, 291)[1])} Q{n(at(254, 303)[0])} {n(at(254, 303)[1])} {n(at(418, 291)[0])} {n(at(418, 291)[1])}",
                fill="none", stroke="#c3c5c7", stroke_width=1.2),
           text(*at(254, 115), "homematic IP", 12.5, "#6b6f73"),
           box(140, 121, 372, 242, id=f"{dev}-screen", fill="#b9c4bc", stroke="#7d847f"),
           text(*at(268, 210), "21.0", 51, "#1b1f1d", font_weight="bold"),
           text(*at(342, 164), "°C", 15, "#1b1f1d"),
           text(*at(183, 231), "AUTO", 7.5, "#1b1f1d"),
           box(234, 252, 275, 293, rx=5, fill="#fff", stroke="#8d9298"),
           box(244, 262, 265, 283, rx=3, fill="none", stroke="#2f5fa8", stroke_width=2.2),
           circle(*at(254, 366), 61 * K, id=f"{dev}-wheel", fill="#f7f7f5", stroke="#b4b7ba", stroke_width=2)]
    return View((-4, -4, W + 8, H + 8), [], out)


def left(dev):
    d = 25 * MM
    kx, ky = d / 139, H / 501

    def b(x1, y1, x2, y2, **kw):
        return rect((x1 - 693) * kx, (y1 - 2) * ky, (x2 - x1) * kx, (y2 - y1) * ky, **kw)

    pts = [(693, 29), (744, 2), (760, 2), (760, 503), (711, 503), (693, 497)]
    out = [poly([((x - 693) * kx, (y - 2) * ky) for x, y in pts], id=f"{dev}-frame", fill="#f1f1ef", stroke="#b9bbbd"),
           b(760, 87, 813, 405, rx=3, fill="#fafaf9", stroke="#a9acaf"),
           b(806, 92, 813, 287, fill="#9da1a4"),
           b(810, 287, 832, 393, rx=8, id=f"{dev}-wheel", fill="#ececea", stroke="#a9acaf")]
    out += [b(778, y, 800, y + 4, fill="#3a3d40") for y in (372, 384)]
    return View((-4, -4, d + 8, H + 8), [], out)


VIEWS = {"front": front, "left": left}
