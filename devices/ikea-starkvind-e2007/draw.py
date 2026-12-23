"""IKEA STARKVIND air purifier E2007 on its stand, 510 x 190 x 530 mm.

After the drawings in IKEA's assembly instructions and a product picture.
"""

from shapes import *

W, H = 510 * MM, 530 * MM
R = 250 * MM
C = (W / 2, R + 8 * MM)
LINE = "#a9aaac"


def legs():
    return "".join(path(f"M{n(W / 2 + s * 520)} {n(C[1] + 660)} L{n(W / 2 + s * 800)} {n(H - 8)} H{n(W / 2 + s * 610)} L{n(W / 2 + s * 390)} {n(C[1] + 800)}",
                        fill="none", stroke="#d9dadb", stroke_width=30, stroke_linejoin="round") for s in (-1, 1))


def body(dev, fill):
    return [el("g", legs(), id=f"{dev}-stand"), circle(*C, R, id=f"{dev}-case", fill=fill, stroke=LINE, stroke_width=4),
            rect(W / 2 - 40, 0, 80, 40, rx=10, id=f"{dev}-knob", fill="#e8e8e6", stroke=LINE, stroke_width=3)]


def front(dev):
    out = body(dev, "#b9b5b2")
    clips = "".join(rect(C[0] + sx * 0.766 * R - 70, C[1] + sy * 0.643 * R - 28, 140, 56, rx=14, fill="#f1f1ef", stroke=LINE, stroke_width=3,
                         transform=f"rotate({-40 * sx * sy} {n(C[0] + sx * 0.766 * R)} {n(C[1] + sy * 0.643 * R)})") for sx in (-1, 1) for sy in (-1, 1))
    out.append(el("g", clips, id=f"{dev}-clips"))
    return View((-8, -8, W + 16, H + 16), [], out)


def rear(dev):
    out = body(dev, "#e8e8e6")
    x, y, w, h = C[0] - 620, C[1] - 620, 1240, 1160
    cells = "".join(rect(x + 20 + i * 304, y + 20 + j * 380, 288, 360, rx=12, fill="#f8f8f7", stroke=LINE, stroke_width=3) for i in range(4) for j in range(3))
    out.append(el("g", rect(x, y, w, h, rx=20, fill="#dcdcda", stroke=LINE, stroke_width=3) + cells, id=f"{dev}-filter"))
    top = C[1] + 600
    out.append(el("g", "".join(rect(C[0] - 330 + i * 60, top, 28, 200, rx=14, fill="#8d9298") for i in range(11)), id=f"{dev}-vents"))
    out.append(rect(C[0] - 90, top + 190, 180, 130, rx=30, id=f"{dev}-cover", fill="#dcdcda", stroke=LINE, stroke_width=3))
    out.append(barrel(dev, "power", C[0], top + 250, 26))
    return View((-8, -8, W + 16, H + 16), [], out)


VIEWS = {"front": front, "rear": rear}
