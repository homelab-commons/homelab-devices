"""Bambu Lab AMS (2022), 368 x 283 x 224 mm, lid closed.

After photos; the height of the box without the lid follows Bambu Lab's dimension drawing.
"""

from shapes import *

W, H, BOX = 368 * MM, 224 * MM, 117 * MM


def body(dev):
    top = H - BOX
    lid = path(f"M26 {top} V30 Q26 0 56 0 H{W - 56} Q{W - 26} 0 {W - 26} 30 V{top} Z", id=f"{dev}-lid", fill="#8d9296", stroke="#3a3d41", stroke_width=3)
    box = path(f"M0 {top + 24} Q0 {top} 24 {top} H{W - 24} Q{W} {top} {W} {top + 24} L{W - 18} {H - 26} Q{W - 22} {H - 6} {W - 46} {H - 6} H46 Q22 {H - 6} 18 {H - 26} Z", id=f"{dev}-case", fill="#2f3134", stroke="#0b0c0e", stroke_width=2)
    feet = "".join(rect(x, H - 7, 90, 7, fill="#0b0c0e") for x in (60, W - 150))
    return [lid, path(f"M60 34 H{W - 60}", stroke="#c4c9cc", stroke_width=6, stroke_linecap="round", fill="none"), feet, box]


def front(dev):
    top = H - BOX
    out = body(dev)
    out.append(rect(70, top + 70, W - 140, BOX - 110, rx=20, id=f"{dev}-window", fill="#1d1f21", stroke="#0b0c0e", stroke_width=2))
    out.append(el("g", "".join(rect(W * f - 62, top + 190, 124, 200, rx=16, fill="#4a4d52") for f in (0.18, 0.39, 0.605, 0.82)), id=f"{dev}-feeders"))
    out.append(text(W * 0.93 - 14, top + 138, "Bambu Lab AMS", 44, "#d9dbdd", "end", font_weight="bold"))
    out.append(el("g", rect(W / 2 - 62, top - 26, 124, 44, rx=22, fill="#b4b8bd", stroke="#4a4d52", stroke_width=2), id=f"{dev}-latch"))
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    def X(px):
        return W / 2 + (px - 446) * W / 893

    def Y(py):
        return H - (360 - py) * W / 893

    out = body(dev)
    out.append(rect(X(88), H - BOX - 14, X(790) - X(88), 14, id=f"{dev}-hinge", fill="#17181a"))
    x, y = X(440), Y(203)
    out.append(circle(x, y, 53, fill="#1b1d20", stroke="#0b0c0e", stroke_width=2))
    out.append(port(dev, "filament", (x - 20, y - 52, 40, 40), [circle(x, y - 32, 17, fill="#26282b", stroke="#6b7076", stroke_width=2), circle(x, y - 32, 8, fill="#08090a", stroke="#8d9298", stroke_width=2)]))
    out.append(rect(X(363), Y(281), X(516) - X(363), Y(335) - Y(281), rx=44, id=f"{dev}-recess", fill="#232528", stroke="#0b0c0e", stroke_width=3))
    for name, px in (("bus-left", 417), ("bus-right", 464)):
        x, y = X(px), Y(312)
        out.append(port(dev, name, (x - 28, y - 34, 56, 56), [rect(x - 26, y - 16, 52, 36, rx=2, fill="#08090a", stroke="#6b7076", stroke_width=1.5), rect(x - 12, y - 32, 24, 17, fill="#08090a", stroke="#6b7076", stroke_width=1.5),
                                                             *(rect(x + a * 15 - 2, y - 8 + b * 15, 4, 4, fill=GOLD) for a in (-1, 0, 1) for b in (0, 1))]))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear}
