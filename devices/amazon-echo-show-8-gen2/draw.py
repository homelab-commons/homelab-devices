"""Amazon Echo Show 8 (2nd generation), 200 x 99 x 135 mm.

After review photos taken at an angle; most distances are estimated.
"""

from shapes import *

W, D, H = 200 * MM, 99 * MM, 135 * MM


def front(dev):
    out = [rect(0, 0, W, H, rx=52, id=f"{dev}-case", fill="#f1f1ef", stroke="#a9aaa8", stroke_width=1.5),
           rect(5, 5, W - 10, H - 10, rx=48, fill="#fafaf8", stroke="#dcdcd9"),
           rect(W * 0.07, H * 0.115, W * 0.86, H * 0.76, id=f"{dev}-screen", fill="#1b2f3f", stroke="#000"),
           text(W / 2, H / 2 + 34, "12:34", 110),
           el("g", rect(W * 0.853 - 18, H * 0.06 - 9, 36, 18, rx=3, fill="#26282b") + circle(W * 0.853, H * 0.06, 6, fill="#0b0c0e", stroke="#4a4d52"), id=f"{dev}-camera")]
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    defs = [gradient(f"{dev}-body", "#e3e2df", "#c9c8c5")]
    out = [rect(0, 0, W, H, rx=52, id=f"{dev}-case", fill="#f1f1ef", stroke="#a9aaa8", stroke_width=1.5),
           path(f"M3 60 Q5 32 56 32 H{W - 56} Q{W - 5} 32 {W - 3} 60 V{H - 80} Q{W - 8} {H - 1} {W - 90} {H - 1} H90 Q8 {H - 1} 3 {H - 80} Z", id=f"{dev}-fabric", fill=f"url(#{dev}-body)", stroke="#b4b3b0")]
    cx, y, w = W / 2, H * 0.88, 51 * MM
    out.append(rect(cx - w / 2, y - 32, w, 64, rx=32, id=f"{dev}-recess", fill="#f4f4f2", stroke="#a9aaa8", stroke_width=2))
    out.append(barrel(dev, "power", cx - 17.5 * MM, y, 12))
    out.append(port(dev, "micro-usb", (cx - 17, y - 7, 34, 14), [poly([(cx + a, y + b) for a, b in ((-15, -5), (15, -5), (15, 1), (11, 5), (-11, 5), (-15, 1))], fill="#08090a", stroke="#8d9298", stroke_width=1.5),
                                                                 rect(cx - 9, y - 1.5, 18, 2.5, fill="#8d9298")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


def left(dev):
    def P(px, py):
        return f"{n((px - 267) * D / 357)} {n((py - 2) * H / 365)}"

    out = [path(f"M{P(382, 26)} L{P(282, 171)} Q{P(255, 215)} {P(272, 270)} Q{P(290, 340)} {P(364, 360)} Q{P(390, 367)} {P(420, 367)} H{n((588 - 267) * D / 357)} Z",
                id=f"{dev}-fabric", fill="#d5d4d1", stroke="#a9aaa8", stroke_width=1.2),
           path(f"M{P(382, 26)} L{P(418, 2)} L{P(624, 343)} L{P(588, 367)} Z", id=f"{dev}-case", fill="#f4f4f2", stroke="#a9aaa8", stroke_width=1.2, stroke_linejoin="round")]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear, "left": left}
