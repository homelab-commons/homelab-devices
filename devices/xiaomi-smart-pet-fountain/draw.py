"""Xiaomi Smart Pet Fountain, 191 x 191 x 177 mm.

After a product picture taken from slightly above and the drawings in the manual.
"""

from shapes import *

W, H = 191 * MM, 177 * MM
LINE = "#a9adb2"


def front(dev):
    rim = 36 * MM
    cx, body = W / 2, H - rim
    defs = [gradient(f"{dev}-body", "#fbfbfb", "#ececec")]
    out = [rect(40, 10, W - 80, 60, rx=20, id=f"{dev}-lid", fill="#f6f6f6", stroke="#c9ccd1"),
           path(f"M0 24 Q0 0 24 0 H{W - 24} Q{W} 0 {W} 24 V{rim} H0 Z", id=f"{dev}-tank", fill="#dfe4e7", fill_opacity=0.75, stroke=LINE, stroke_width=2),
           path(f"M4 {rim} H{W - 4} L{W - 26} {H - 50} Q{W - 32} {H - 8} {W - 80} {H - 8} H80 Q32 {H - 8} 26 {H - 50} Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=LINE, stroke_width=1.5),
           "".join(rect(x, H - 8, 110, 8, rx=2, fill="#6b7076") for x in (90, W - 200)),
           rect(4, rim - 3, W - 8, 8, fill="#4a4547"),
           rect(cx - 28, rim + 0.13 * body, 56, 0.46 * body, rx=28, id=f"{dev}-window", fill="#5f5a5b", stroke="#3a3638")]
    y = rim + 0.85 * body
    out.append(circle(cx, y, 30, id=f"{dev}-button", fill="#f6f6f6", stroke="#d5d8dc", stroke_width=2))
    out.append(el("g", "".join(circle(cx + x, y, 5, fill=c) for x, c in ((-72, "#c9ccd1"), (-54, "#3a3d41"), (56, "#7fb4ea"), (74, "#c9ccd1"))), id=f"{dev}-leds"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def bottom(dev):
    k = W / 137
    out = [rect(0, 0, W, W, rx=42 * k, id=f"{dev}-case", fill="#f1f1f1", stroke=LINE, stroke_width=2),
           rect(21 * k, 21 * k, 95 * k, 95 * k, rx=26 * k, fill="none", stroke="#c9ccd1", stroke_width=2),
           rect(52 * k, 52 * k, 33 * k, 33 * k, rx=10 * k, fill="none", stroke="#c9ccd1", stroke_width=2)]
    arcs = "".join(path(f"M{n(9 * k)} {n(38 * k)} Q{n(12 * k)} {n(12 * k)} {n(38 * k)} {n(9 * k)}", fill="none", stroke="#8d9298", stroke_width=20, stroke_linecap="round",
                        transform=f"rotate({a} {n(W / 2)} {n(W / 2)})") for a in (0, 90, 180, 270))
    out.append(el("g", arcs, id=f"{dev}-feet"))
    # The recess is open to the rear edge; the socket looks out of its wall.
    x, y, w, h = W * 0.57 - 40, W - 13 * k, 80, 13 * k
    out.append(rect(x - 30, y, w + 60, h + 1, rx=8, id=f"{dev}-recess", fill="#c9ccd1", stroke="#8d9298", stroke_width=2))
    cx = x + w / 2
    out.append(port(dev, "power", (cx - 18, y + 4, 36, 36), [circle(cx, y + 22, 14, fill="#3a3d41", stroke="#17181a", stroke_width=2), circle(cx, y + 22, 3.5, fill=GOLD)]))
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front, "bottom": bottom}
