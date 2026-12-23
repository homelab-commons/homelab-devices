"""Dreame Bot W10: self-wash base 375 x 400 x 430 mm, robot 334 x 314 mm.

After the drawings in the maker's manual.
"""

from shapes import *

W, H = 375 * MM, 430 * MM
LINE = "#8d9298"
S = {"stroke": LINE, "stroke_width": 3}


def shell(dev):
    return [rect(0, 0, W, H, rx=40, id=f"{dev}-station", fill="#eeeeed", **S), path(f"M0 {n(H * 0.07)} H{W}", **S)]


def front(dev):
    out = shell(dev)
    y = H * 0.72
    out.append(el("g", circle(W * 0.36, y, 22, fill="#dcdcda", **S) + rect(W * 0.43, y - 30, W * 0.14, 60, rx=10, fill="#26272a") + circle(W * 0.64, y, 22, fill="#dcdcda", **S), id=f"{dev}-panel"))
    out.append(rect(W * 0.04, H * 0.79, W * 0.92, H * 0.21, rx=36, id=f"{dev}-bay", fill="#c9cacb", **S))
    out.append(el("g", "".join(rect(W * x, H * 0.84, W * 0.14, H * 0.12, rx=20, fill="#8d9298") for x in (0.1, 0.76))
                  + rect(W * 0.3, H * 0.87, W * 0.4, H * 0.08, rx=16, fill="#e4e4e3", **S), id=f"{dev}-washboard"))
    return View((-6, -6, W + 12, H + 12), [], out)


def rear(dev):
    out = shell(dev)
    x, y = 45 * MM, H - 150 * MM
    out.append(rect(x, y, 34 * MM, 52 * MM, rx=10, id=f"{dev}-recess", fill="#e4e4e3", **S))
    px = x + 7 * MM
    out.append(port(dev, "power", (px, y + 12, 80, 44), [rect(px + 4, y + 16, 72, 36, rx=12, fill="#17181a", **S),
                                                       *(circle(px + a, y + 34, 6, fill="#c9ccd1") for a in (24, 56))]))
    out.append(rect(0, H - 50 * MM, W, 50 * MM, rx=30, id=f"{dev}-foot", fill="#dcdcda", **S))
    return View((-6, -6, W + 12, H + 12), [], out)


VIEWS = {"front": front, "rear": rear}
