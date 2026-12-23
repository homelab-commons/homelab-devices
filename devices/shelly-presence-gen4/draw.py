"""Shelly Presence Gen4, 41 x 73 x 37 mm on its stand, 41 x 64 mm without it.

After a shop picture and the drawings in the guide, both at an angle.
"""

from shapes import *

W, HEAD, H = 41 * MM, 64 * MM, 73 * MM
EDGE = "#aeb3b9"


def front(dev):
    defs = [gradient(f"{dev}-body", "#f4f5f7", "#e0e2e6")]
    out = [path(f"M6 {HEAD - 40} H{W - 6} V{H - 20} Q{W - 6} {H} {W - 26} {H} H26 Q6 {H} 6 {H - 20} Z", id=f"{dev}-stand", fill="#dcdee2", stroke=EDGE),
           rect(0, 0, W, HEAD, rx=40, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=EDGE, stroke_width=1.2),
           rect(14, 14, W - 28, HEAD - 28, rx=28, fill="none", stroke="#d0d3d8", stroke_width=0.8),
           circle(W / 2, HEAD / 2, 9, fill="none", stroke="#c4c7ca"),
           circle(W / 2, 53 * MM, 4.5, id=f"{dev}-light-sensor", fill="#2a2d31", stroke="#8d9298"),
           rect(W / 2 - 4.5, 58 * MM, 9, 14, rx=4.5, id=f"{dev}-led", fill="#8d9298")]
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    x, y, w, h = W / 2 - 58, HEAD / 2 - 106, 116, 212
    out = [rect(0, 0, W, HEAD, rx=40, id=f"{dev}-case", fill="#eceef0", stroke=EDGE, stroke_width=1.2),
           rect(x, y, w, h, rx=8, fill="#d5d8dc", stroke=EDGE),
           rect(W / 2 - 9, y + 16, 18, 14, rx=2, id=f"{dev}-button", fill="#f4f5f7", stroke="#8d9298")]
    out += [circle(cx, cy, 5, fill="#c4c7ca", stroke=EDGE) for cx in (12, W - 12) for cy in (52, HEAD - 52)]
    out.append(usb_c(dev, "usb-c", W / 2, y + 150))
    return View((-4, -4, W + 8, HEAD + 8), [], out)


VIEWS = {"front": front, "rear": rear}
