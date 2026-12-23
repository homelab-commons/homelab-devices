"""IKEA GRILLPLATS smart plug, 60 x 50 mm, 90 mm deep with the plug.

Side after the manual's drawing, front after a picture taken at an angle.
"""

from shapes import *

W, D, H = 60 * MM, 90 * MM, 50 * MM
EDGE = "#b4b8bd"


def schuko(dev, name, cx, cy, turn=0):
    """A Schuko socket, 44 mm wide, earth clips at the top and bottom."""
    out = [circle(cx, cy, 88, fill="#dfe1e4", stroke="#aeb3b9", stroke_width=1.2), circle(cx, cy, 78, fill="#eef0f1", stroke="#c9ccd0")]
    out += [rect(cx + a, cy - 10, 16, 20, rx=1, fill="#d0d3d8", stroke="#b4b8bd", stroke_width=0.8) for a in (-86, 70)]
    out += [rect(cx - 8, cy + a, 16, 22, rx=2, fill="#a9adb2", stroke="#6b7076", stroke_width=0.8) for a in (-85, 63)]
    out += [circle(cx + a, cy, 11, fill="#2a2d31", stroke="#8d9298") for a in (-38, 38)]
    return port(dev, name, (cx - 88, cy - 88, 176, 176), [el("g", "".join(out), transform=f"rotate({turn} {n(cx)} {n(cy)})")])


def front(dev):
    a = 70  # half the flat part at the top and bottom
    out = [path(f"M{W / 2 - a} 0 H{W / 2 + a} C{W - 22} 10 {W} 55 {W} {H / 2} S{W - 22} {H - 10} {W / 2 + a} {H} H{W / 2 - a} C22 {H - 10} 0 {H - 55} 0 {H / 2} S22 10 {W / 2 - a} 0 Z",
                id=f"{dev}-case", fill="#f1f1f0", stroke=EDGE, stroke_width=1.5, stroke_linejoin="round"),
           schuko(dev, "socket", W / 2, H / 2)]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    k, cy = D / 218, H / 2
    x1, x2 = 123 * k, 170 * k
    plug = [rect(x2 - 4, cy - 10, D - x2 + 4, 20, rx=9, fill="#a9adb2", stroke="#6b7076"),
            rect(x1 - 4, cy - 76, x2 - x1 + 4, 152, rx=3, fill="#eceef0", stroke=EDGE, stroke_width=1.2)]
    out = [port(dev, "plug", (x1, cy - 76, D - x1, 152), plug),
           path(f"M0 0 L{n(x1 - 18)} 4 Q{n(x1)} 6 {n(x1)} 24 V{H - 24} Q{n(x1)} {H - 6} {n(x1 - 18)} {H - 4} L0 {H} Z",
                id=f"{dev}-case", fill="#f1f1f0", stroke=EDGE, stroke_width=1.5, stroke_linejoin="round"),
           path(f"M{n(110 * k)} 22 V{H - 22}", stroke="#d0d3d8"),
           circle(68 * k, 34 * k, 3, id=f"{dev}-led", fill="#8d9298"), circle(68 * k, cy, 27, id=f"{dev}-button", fill="#eceef0", stroke=EDGE)]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right}
