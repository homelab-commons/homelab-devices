"""Snapmaker U1, 584 x 499 x 730 mm; the case alone is 420 mm wide and 448 mm high.

The front after a picture in the quick start guide, the ports after a close-up taken at an angle.
"""

from shapes import *

W, H = 420 * MM, 448 * MM
SIDE, TUBES = 82 * MM, 282 * MM  # spool holders and filament tubes beyond the case
LIGHT, EDGE = "#e3e4e5", "#a9abad"


def X(px):
    return (px - 280) * W / 312


def Y(py):
    return (py - 674) * H / 324


def holders(dev):
    one = []
    for a, b, in ((228, 724), (224, 855)):
        one.append(poly([(-SIDE if a == 224 else -SIDE + 12, Y(b)), (0, Y(b - 8)), (0, Y(b + 28)), (-SIDE + 30, Y(b + 36))], fill="#d3d4d6", stroke=EDGE, stroke_width=2, stroke_linejoin="round"))
    one.append(rect(X(254), Y(813), X(280) - X(254) + 4, Y(853) - Y(813), rx=16, fill="#c4c6c8", stroke=EDGE, stroke_width=2))
    side = "".join(one)
    return el("g", side + el("g", side, transform=f"translate({W} 0) scale(-1 1)"), id=f"{dev}-spool-holders")


def tubes(dev):
    d = "".join(f"M{n(X(px) - 10)} 6 V{-TUBES + 40} q10 -34 20 0 V6" for px in (369, 416, 463, 505))
    return el("g", path(d, stroke="#b09a86", stroke_width=11, fill="none") + "".join(rect(X(px) - 22, -46, 44, 50, rx=6, fill="#17181a") for px in (369, 416, 463, 505)), id=f"{dev}-tubes")


def case(dev):
    return rect(0, 0, W, H, rx=30, id=f"{dev}-case", fill=LIGHT, stroke=EDGE, stroke_width=2)


BOX = (-SIDE - 8, -TUBES - 8, W + 2 * SIDE + 16, H + TUBES + 16)


def front(dev):
    a, b, c, d = X(320), Y(749), X(552), Y(985)
    out = [tubes(dev), holders(dev), case(dev),
           rect(a, b, c - a, d - b, rx=14, id=f"{dev}-door", fill="#26282b", stroke="#0b0c0e", stroke_width=3),
           rect(a + 60, b + 44, c - a - 120, d - b - 110, fill="#9da0a3"),
           rect(a + 80, Y(900), c - a - 160, Y(945) - Y(900), id=f"{dev}-bed", fill="#3a3c3f"),
           rect(X(540), Y(843), X(552) - X(540) + 6, Y(893) - Y(843), rx=10, id=f"{dev}-handle", fill="#0b0c0e", stroke="#4a4d52", stroke_width=2),
           rect(X(482), Y(688), X(553) - X(482), Y(735) - Y(688), rx=8, id=f"{dev}-screen", fill="#17181a", stroke="#000"),
           text(X(317), Y(698), "snapmaker", 56, "#3a3c3f", "start")]
    return View(BOX, [], out)


def rear(dev):
    out = [tubes(dev), holders(dev), case(dev)]
    x, y = 32 * MM, H - 72 * MM
    w = 28 * MM
    out.append(rect(x, y, w, 48 * MM, rx=8, id=f"{dev}-inlet-block", fill="#17181a", stroke="#4a4d52", stroke_width=2))
    out.append(el("g", rect(x + 18, y + 12, w - 36, 50, rx=3, fill="#b8322c", stroke="#0b0c0e", stroke_width=2) + path(f"M{n(x + 40)} {n(y + 37)} h12", stroke="#e8eaed", stroke_width=2) + circle(x + 74, y + 37, 6, fill="none", stroke="#e8eaed", stroke_width=2), id=f"{dev}-switch"))
    out.append(rect(x + 8, y + 70, w - 16, 28, rx=2, id=f"{dev}-fuse", fill="#26282b", stroke="#4a4d52"))
    cx, t = x + w / 2, y + 104
    usb = 41 * MM
    v = y - 19 * MM
    out.append(port(dev, "usb", (usb - 12, v - 26, 24, 52), [rect(usb - 12, v - 26, 24, 52, rx=1.5, fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2.5), rect(usb - 7, v - 22, 8, 44, fill="#e07a2c")]))
    add = 56 * MM
    out.append(port(dev, "add-on", (add - 20, v - 24, 48, 48), [rect(add - 20, v - 24, 40, 48, rx=2, fill="#0b0c0e", stroke="#6b7076", stroke_width=1.5), rect(add + 20, v - 9, 7, 18, fill="#0b0c0e"),
                                                              *(rect(add - 15 + a * 16, v - 20 + b * 14, 12, 11, fill="#26282b", stroke="#4a4d52") for a in (0, 1) for b in (0, 1, 2))]))
    out.append(text(add + 2, v + 42, "Add-on", 12, "#3a3c3f"))
    out.append(port(dev, "power", (cx - 50, t, 100, 80), [poly([(cx - 48, t + 2), (cx + 48, t + 2), (cx + 48, t + 54), (cx + 30, t + 78), (cx - 30, t + 78), (cx - 48, t + 54)], fill="#08090a", stroke="#6b7076", stroke_width=2),
                                                        *(rect(cx + p - 4, t + q, 8, 20, fill="#c4c6c8") for p, q in ((-26, 20), (26, 20), (0, 42)))]))
    return View(BOX, [], out)


VIEWS = {"front": front, "rear": rear}
