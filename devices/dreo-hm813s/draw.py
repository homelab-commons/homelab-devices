"""Dreo 813S humidifier (DR-HHM003S), 156 x 290 x 354 mm.

After shop and buyer pictures.
"""

from shapes import *

W, H = 156 * MM, 354 * MM
LINE = "#a9aaac"


def front(dev):
    x, w = W * 0.26, W * 0.48
    defs = [el("linearGradient", el("stop", offset="0.55", stop_color="#121315") + el("stop", offset="1", stop_color="#2f8fe8"), id=f"{dev}-glow", x1="0", y1="0", x2="0", y2="1")]
    out = [rect(W / 2 - 100, 0, 200, 40, rx=10, id=f"{dev}-mist-outlet", fill="#8d9298", stroke="#55595f", stroke_width=2),
           rect(0, 20, W, H - 20, rx=70, id=f"{dev}-case", fill="#f4f4f3", stroke=LINE, stroke_width=3),
           rect(x, 36, w, 66, fill="#b4b8bd"),
           path(f"M{n(x)} 102 H{n(x + w)} V{n(H * 0.77 - w / 2)} A{n(w / 2)} {n(w / 2)} 0 0 1 {n(x)} {n(H * 0.77 - w / 2)} Z", id=f"{dev}-panel", fill=f"url(#{dev}-glow)"),
           text(W / 2, 225, "65", 96, "#f4f4f3"), text(W / 2 + 68, 222, "%", 30, "#f4f4f3")]
    keys = "".join(circle(W / 2 + s * 45, 330 + i * 90, 16, fill="none", stroke="#c9ccd1", stroke_width=4) for s in (-1, 1) for i in range(3))
    out.append(el("g", keys, id=f"{dev}-buttons"))
    out.append(text(W / 2, H * 0.89, "DREO", 54, "#8d9298", font_weight="bold"))
    return View((-8, -8, W + 16, H + 16), defs, out)


VIEWS = {"front": front}
