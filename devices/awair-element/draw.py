"""Awair Element, 154 x 45 x 84.7 mm.

The front after the maker's straight render, the rear after the line drawing in the manual.
"""

from shapes import *

W, H = 154 * MM, 84.7 * MM


def front(dev):
    def X(px):
        return (px - 18) * W / 576

    def Y(py):
        return (py - 2) * H / 309

    defs = [gradient(f"{dev}-body", "#d3d1cb", "#b9b7b1")]
    out = [rect(0, 0, W, H, rx=52, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#9b9993", stroke_width=1.5),
           rect(X(40), Y(24), 535 * W / 576, 265 * H / 309, rx=22, id=f"{dev}-panel", fill="#ecebe8", stroke="#c4c2bc", stroke_width=1.5),
           circle(X(130), Y(147), 17.5, id=f"{dev}-air-intake", fill="#0f1011")]
    d = "".join(f"M{n(X(215 + (8.2 if i % 2 else 0)))} {n(Y(31 + i * 8.38))} H{n(X(568 if i % 2 == 0 else 562))}" for i in range(31))
    out.append(path(d, id=f"{dev}-grille", stroke="#2a2c2f", stroke_width=4.2, stroke_linecap="round", stroke_dasharray=f"0.1 {n(16.4 * W / 576 - 0.1)}", fill="none"))
    out.append(circle(X(528), Y(68), 5, id=f"{dev}-led", fill="#e8fff1", stroke="#1fd57a", stroke_width=3.5))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    out = [rect(0, 0, W, H, rx=52, id=f"{dev}-case", fill="#c6c4be", stroke="#9b9993", stroke_width=1.5),
           rect(12, 12, W - 24, H - 24, rx=42, id=f"{dev}-panel", fill="#dcdad5", stroke="#b4b2ac", stroke_width=1.5)]
    step = 6.4 * MM
    out.append(el("g", "".join(circle(15 * MM + c * step, 19.5 * MM + r * step, 6.5, fill="#a9a7a1") for r in range(7) for c in range(20) if not (c > 15 and r <= 4 and c < 19)), id=f"{dev}-vents"))
    out.append(el("g", "".join(circle(x * MM, y * MM, 11, fill="#d3d1cb", stroke="#a9a7a1") for x in (15, 139) for y in (10.5, 68)), id=f"{dev}-feet"))
    x, y = 125.6 * MM, 33 * MM
    out.append(el("g", rect(x - 26, y - 54, 52, 108, rx=25, fill="#d3d1cb", stroke="#77756f", stroke_width=1.5) + circle(x, y - 28, 4, fill="#77756f") + circle(x, y + 28, 4, fill="#77756f"), id=f"{dev}-button-display"))
    x, y = 78 * MM, 66.5 * MM
    out.append(rect(x - 30, y - 15, 60, 30, rx=15, id=f"{dev}-recess", fill="#a9a7a1", stroke="#77756f", stroke_width=1.5))
    out.append(usb_c(dev, "usb-c", x, y))
    out.append(circle(91 * MM, y, 3, id=f"{dev}-reset", fill="#3a3c3f"))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear}
