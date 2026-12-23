"""Shelly Flood Gen4, 76 x 97 x 25 mm.

After the maker's straight picture. The sensor cable is left out.
"""

from shapes import *

W, H = 76 * MM, 97 * MM
EDGE = "#b9bcbf"


def front(dev):
    defs = [gradient(f"{dev}-body", "#f6f6f6", "#ebebec")]
    cx, cy = W / 2, 71.6 * MM
    out = [rect(8, 40, W - 16, H - 40, rx=34, fill="#dcdee0", stroke=EDGE),
           path(f"M{cx - 30} {H - 5} Q{cx} {H - 40} {cx + 30} {H - 5} V{H} H{cx - 30} Z", id=f"{dev}-cable-inlet", fill="#d5d8dc", stroke=EDGE),
           path(f"M34 0 H{W - 34} Q{W} 0 {W} 34 V{H - 38} Q{W} {H - 6} {W - 34} {H - 6} H{cx + 28} Q{cx + 12} {H - 7} {cx + 10} {H - 16} "
                f"H{cx - 10} Q{cx - 12} {H - 7} {cx - 28} {H - 6} H34 Q0 {H - 6} 0 {H - 38} V34 Q0 0 34 0 Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=EDGE, stroke_width=1.2),
           circle(cx, 47.2 * MM, 12, fill="none", stroke="#d0d3d8"),
           circle(cx, cy, 24, fill="#f6f6f6", stroke="#d0d3d8"), circle(cx, cy, 21.5, id=f"{dev}-button", fill="#dcdcd8", stroke="#c4c7ca")]
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front}
