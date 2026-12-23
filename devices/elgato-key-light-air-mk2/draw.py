"""Elgato Key Light Air MK.2, 319 x 33 x 207 mm.

After Elgato's product pictures.
"""

from shapes import *

W, H = 319 * MM, 207 * MM
BODY, EDGE = "#232427", "#0f1011"


def front(dev):
    out = [rect(0, 0, W, H, rx=215, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=3),
           rect(32, 32, W - 64, H - 104, rx=180, id=f"{dev}-diffuser", fill="#f2f1ec", stroke="#4a4d52", stroke_width=3)]
    y = H - 36
    marks = "".join(text(W / 2 + d, y + 11, s, 34, "#e8eaed") for d, s in ((-150, "−"), (-75, "+"), (75, "•"), (150, "••")))
    out.append(el("g", rect(W / 2 - 200, y - 18, 400, 36, rx=6, fill="#0b0c0e") + marks, id=f"{dev}-buttons"))
    return View((-8, -8, W + 16, H + 16), [], out)


def rear(dev):
    cx, cy = W / 2, H / 2
    out = [rect(0, 0, W, H, rx=215, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=3),
           rect(W * 0.13, H * 0.14, W * 0.74, H * 0.7, rx=130, id=f"{dev}-plate", fill="#303134", stroke=EDGE, stroke_width=3)]
    vents = "".join(rect(W * 0.3 + i * 17, y, 6, 30, fill="#0b0c0e") for i in range(30) for y in (H * 0.09, H * 0.855))
    out.append(el("g", vents, id=f"{dev}-vents"))
    out += [text(cx, cy - 190, "KEY LIGHT AIR", 40, "#77797d", font_weight="bold"),
            circle(cx, cy, 116, id=f"{dev}-mount-ring", fill="#1c1d20", stroke="#4a4d52", stroke_width=3),
            circle(cx, cy, 44, id=f"{dev}-thread-rear", fill="#8d9298", stroke="#0b0c0e", stroke_width=8),
            circle(cx + 190, cy, 7, id=f"{dev}-button-reset", fill="#0b0c0e", stroke="#8d9298", stroke_width=2)]
    for name, x, y in (("left", 62, cy), ("right", W - 62, cy), ("bottom", cx, H - 36)):
        out.append(el("g", circle(x, y, 28, fill="#1c1d20", stroke="#4a4d52", stroke_width=2) + circle(x, y, 13, fill="#0b0c0e", stroke="#b8923d", stroke_width=3), id=f"{dev}-thread-{name}"))
    out.append(usb_c(dev, "usb-c", cx, cy + 190))
    return View((-8, -8, W + 16, H + 16), [], out)


VIEWS = {"front": front, "rear": rear}
