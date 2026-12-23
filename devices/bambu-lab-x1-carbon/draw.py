"""Bambu Lab X1 Carbon, 389 x 389 x 457 mm.

The front after a photo, the rear after Bambu Lab's drawing and a photo that cuts off its edges.
"""

from shapes import *

W, H = 389 * MM, 457 * MM
SCREEN = 25 * MM  # the folded-up screen stands above the case


def front(dev):
    defs = ['<linearGradient id="%s-body"><stop offset="0" stop-color="#9da0a3"/><stop offset="0.07" stop-color="#d9dbdc"/><stop offset="0.93" stop-color="#d9dbdc"/><stop offset="1" stop-color="#9da0a3"/></linearGradient>' % dev]
    out = [rect(20, H - 6, 60, 14, fill="#17181a"), rect(W - 80, H - 6, 60, 14, fill="#17181a"),
           rect(0, 0, W, H, rx=24, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#77797c", stroke_width=2),
           path(f"M{n(W * 0.075)} 2 V{H - 2} M{n(W * 0.925)} 2 V{H - 2}", stroke="#aeb0b3", stroke_width=2, fill="none"),
           rect(W * 0.079, H * 0.148, W * 0.845, H * 0.782, id=f"{dev}-door", fill="#26282b", stroke="#0b0c0e", stroke_width=3),
           rect(W * 0.125, H * 0.19, W * 0.755, H * 0.7, fill="#33363a"),
           rect(W * 0.16, H * 0.33, W * 0.6, 34, id=f"{dev}-bed", fill="#6b7076"),
           rect(W * 0.81, H * 0.51, W * 0.125, H * 0.034, rx=18, id=f"{dev}-handle", fill="#d9dbdc", stroke="#77797c", stroke_width=2),
           text(W * 0.7725, H * 0.045, "Bambu Lab X1-Carbon", 40, "#4a4d52"),
           rect(W * 0.11, -SCREEN, W * 0.358, SCREEN + H * 0.127, rx=20, id=f"{dev}-screen", fill="#17181a", stroke="#c4c6c8", stroke_width=6),
           rect(W * 0.13, -SCREEN + 24, W * 0.318, SCREEN + H * 0.127 - 48, rx=6, fill="#1b2f3f")]
    return View((-4, -SCREEN - 8, W + 8, H + SCREEN + 20), defs, out)


def rear(dev):
    def X(px):
        return W / 2 + (px - 437) * MM / 2.43

    def Y(py):
        return (py - 365) * MM / 2.43

    def box(a, b, c, d, **kw):
        return rect(X(a), Y(b), (c - a) * MM / 2.43, (d - b) * MM / 2.43, **kw)

    def vents(a, b, c, d):
        return box(a, b, c, d, fill="#c4c9cb") + path("".join(f"M{n(X(a) + 6)} {n(Y(y))} H{n(X(c) - 4)}" for y in range(b + 4, d, 8)), stroke="#17181a", stroke_width=9, stroke_linecap="round", stroke_dasharray="0.1 13", fill="none")

    ink = {"fill": "#17181a", "stroke": "#4a4d52", "stroke_width": 2}
    out = [rect(20, H - 6, 60, 14, fill="#17181a"), rect(W - 80, H - 6, 60, 14, fill="#17181a"),
           rect(0, 0, W, H, rx=24, id=f"{dev}-case", fill="#a9acae", stroke="#77797c", stroke_width=2),
           rect(X(40), 4, 795 * MM / 2.43, H - 12, id=f"{dev}-panel", fill="#d3dadc", stroke="#77797c", stroke_width=2),
           el("g", "".join(circle(X(px), Y(py), 9, fill="#26282b") for px in (30, 53, 819, 843) for py in (400, 765, 1105)), id=f"{dev}-screws"),
           el("g", "".join(box(a, b, a + 91, b + 87, **ink) + box(a + 28, b + 28, a + 63, b + 58, fill="#4a4d52") for a, b in ((52, 491), (733, 572))), id=f"{dev}-belt-tensioners"),
           el("g", vents(70, 912, 302, 1168) + vents(715, 915, 800, 1170), id=f"{dev}-vents"),
           box(541, 915, 673, 1170, rx=16, id=f"{dev}-chute", **ink), box(547, 1062, 660, 1164, fill="#8d9298")]
    x, y = X(550), Y(406)
    out.append(port(dev, "filament", (x - 18, y - 18, X(665) - x + 36, 36), [rect(x - 18, y - 18, X(665) - x + 36, 36, rx=18, **ink), circle(x + 2, y, 8, fill="#08090a", stroke="#8d9298", stroke_width=2)]))
    x, y = X(788), Y(828)
    out.append(port(dev, "bus", (x - 20, y - 18, 40, 36), [rect(x - 20, y - 18, 40, 36, rx=3, **ink)] + [rect(x + a - 5, y + b - 5, 10, 10, fill="#08090a", stroke="#8d9298") for a in (-8, 8) for b in (-7, 7)]))
    # Inlet and switch in one block
    a, b, w, h = X(70), Y(1335), 80 * MM / 2.43, 48 * MM
    out.append(rect(a, b, w, h, rx=8, id=f"{dev}-inlet-block", **ink))
    out.append(rect(a + 24, b + 14, w - 48, 58, rx=3, id=f"{dev}-switch", fill="#7d1f1b", stroke="#0b0c0e", stroke_width=2))
    cx, y = a + w / 2, b + 88
    out.append(port(dev, "power", (cx - 56, y, 112, 88), [poly([(cx - 54, y + 2), (cx + 54, y + 2), (cx + 54, y + 60), (cx + 34, y + 86), (cx - 34, y + 86), (cx - 54, y + 60)], fill="#08090a", stroke="#6b7076", stroke_width=2),
                                                        *(rect(cx + p - 4, y + q, 8, 22, fill="#c4c6c8") for p, q in ((-28, 24), (28, 24), (0, 46)))]))
    return View((-4, -4, W + 8, H + 16), [], out)


VIEWS = {"front": front, "rear": rear}
