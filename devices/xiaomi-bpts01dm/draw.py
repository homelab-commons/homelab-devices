"""Xiaomi tower fan BPTS01DM (dmaker.fan.p9), 310 x 310 x 1111 mm.

After the maker's pictures.
"""

from shapes import *

W, H = 310 * MM, 1111 * MM
T = 162 * MM  # tower diameter, measured in the front picture
LINE = "#b4b6b8"


def front(dev):
    x = (W - T) / 2
    out = [rect(0, H - 130, W, 130, rx=62, id=f"{dev}-base", fill="#ececeb", stroke=LINE, stroke_width=4),
           rect(x, 0, T, H - 110, rx=24, id=f"{dev}-tower", fill="#f4f4f3", stroke=LINE, stroke_width=4)]
    gx, gy, gw, gh = x + 0.14 * T, 0.188 * H, 0.72 * T, 0.632 * H
    slats = "".join(rect(gx + 18 + i * (gw - 36) / 11, gy + 16, 18, gh - 32, fill="#26272a") for i in range(11))
    rings = "".join(rect(gx + 8, gy + gh * i / 16, gw - 16, 9, fill="#d5d6d7") for i in range(1, 16))
    out.append(el("g", rect(gx, gy, gw, gh, rx=40, fill="#8d9298", stroke=LINE, stroke_width=4) + slats + rings, id=f"{dev}-outlet"))
    out.append(led(W / 2, H - 55, "#c9ccd1", f"{dev}-led", 8))
    return View((-10, -10, W + 20, H + 20), [], out)


def top(dev):
    c = W / 2
    out = [rect(c - 7, -20, 14, 60, id=f"{dev}-cord", fill="#c9ccd1"),
           circle(c, c, c, id=f"{dev}-base", fill="#e4e4e3", stroke=LINE, stroke_width=4),
           circle(c, c, T / 2, id=f"{dev}-tower", fill="#f4f4f3", stroke=LINE, stroke_width=4),
           path(f"M0 {c} H{c - T / 2} M{c + T / 2} {c} H{W}", stroke=LINE, stroke_width=3)]
    buttons = "".join(circle(c + a * T, c + b * T, 18, fill="#f8f8f7", stroke="#8d9298", stroke_width=4)
                      for a, b in ((-0.22, -0.11), (0.22, -0.11), (-0.22, 0.11), (0.22, 0.11), (0, 0.23)))
    out.append(el("g", buttons, id=f"{dev}-buttons"))
    return View((-10, -26, W + 20, W + 36), [], out)


VIEWS = {"front": front, "top": top}
