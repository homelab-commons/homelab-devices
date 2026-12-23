"""IKEA SYMFONISK sound remote gen 2 (E2123), 73 x 73 x 20 mm.

After IKEA's product picture, taken at a slight angle.
"""

from shapes import *

W = 73 * MM
INK, LINE = "#8d9298", "#c4c7ca"


def front(dev):
    c = W / 2
    a, b = W * 0.26, W * 0.74
    out = [rect(0, 0, W, W, rx=72, id=f"{dev}-case", fill="#f3f4f2", stroke="#b9bcbf", stroke_width=1.5),
           rect(9, 9, W - 18, W - 18, rx=63, fill="#f9faf8", stroke=LINE)]
    out += [path(f"M{n(x)} {n(y)} L{n(u)} {n(v)}", stroke=LINE, stroke_width=1.5)
            for x, y, u, v in ((30, 30, a + 8, a + 8), (W - 30, 30, b - 8, a + 8), (30, W - 30, a + 8, b - 8), (W - 30, W - 30, b - 8, b - 8))]
    out.append(rect(a, a, b - a, b - a, rx=40, id=f"{dev}-button-play", fill="#f9faf8", stroke=LINE, stroke_width=1.5))

    def triangle(x, y, s, way=1):
        return poly([(x - s * way, y - s), (x + s * way, y), (x - s * way, y + s)], fill=INK)

    top, side = W * 0.13, W * 0.13
    out += [triangle(c + 3, c, 16),
            path(f"M{n(c - 10)} {n(top)} h20 M{n(c)} {n(top - 10)} v20 M{n(c - 10)} {n(W - top)} h20", stroke=INK, stroke_width=3),
            triangle(side, W * 0.35, 8, -1), rect(side - 12, W * 0.35 - 8, 3, 16, fill=INK),
            triangle(W - side, W * 0.35, 8), rect(W - side + 9, W * 0.35 - 8, 3, 16, fill=INK),
            circle(side, W * 0.65, 4.5, fill=INK),
            circle(W - side - 7, W * 0.65, 4.5, fill=INK), circle(W - side + 7, W * 0.65, 4.5, fill=INK)]
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front}
