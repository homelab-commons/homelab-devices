"""Sonos Beam (Gen 1), 651 x 100 x 68 mm.

After Sonos' pictures, which look down on the device a little; heights are corrected for that.
"""

from shapes import *

W, D, H = 651 * MM, 100 * MM, 68 * MM
K = W / 1600


def body(dev):
    defs = [el("linearGradient", "".join(el("stop", offset=o, stop_color=c) for o, c in
                                         ((0, "#1f2021"), (0.07, "#3a3b3c"), (0.93, "#3a3b3c"), (1, "#1f2021"))), id=f"{dev}-body")]
    out = [path(f"M0 12 H{W} V{H - 26} Q{W - 8} {H} {W - 100} {H} H100 Q8 {H} 0 {H - 26} Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#141516", stroke_width=1.5),
           path(f"M0 13 Q2 0 26 0 H{W - 26} Q{W - 2} 0 {W} 13 Z", id=f"{dev}-lid", fill="#4a4b4c", stroke="#141516", stroke_width=1.5)]
    return defs, out


def front(dev):
    defs, out = body(dev)
    out.append(text(W / 2, H * 0.54, "SONOS", 34, "#0e0f10", font_weight="bold", letter_spacing=3))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    defs, out = body(dev)

    def Y(px):
        return H - (222 - px) * K / 0.97

    a, b, t = 637 * K, 973 * K, Y(125)
    out.append(path(f"M{n(a)} {H + 1} V{n(t + 60)} Q{n(a)} {n(t)} {n(a + 60)} {n(t)} H{n(b - 60)} Q{n(b)} {n(t)} {n(b)} {n(t + 60)} V{H + 1} Z",
                    id=f"{dev}-recess", fill="#0c0d0e"))
    out.append(path(f"M{n(a + 20)} {n(Y(208))} V{n(t + 56)} Q{n(a + 22)} {n(t + 5)} {n(a + 70)} {n(t + 5)} H{n(b - 70)} Q{n(b - 22)} {n(t + 5)} {n(b - 20)} {n(t + 56)} V{n(Y(208))} Z", fill="#2b2c2d"))
    y, r = Y(160), 23 * K

    def ring(cx):
        return circle(cx, y, r, fill="#242526", stroke="#101112", stroke_width=1.5)

    x = 677 * K
    out.append(port(dev, "power", (x - r, y - r, 2 * r, 2 * r), [ring(x), rect(x - 35, y - 18, 70, 36, rx=18, fill="#08090a"),
                                                                 circle(x - 16, y, 4.5, fill="#aeb3b9"), circle(x + 16, y, 4.5, fill="#aeb3b9")]))
    x = 757 * K
    out.append(el("g", ring(x) + "".join(circle(x + s * 6, y, 5, fill="none", stroke="#e8eaed", stroke_width=2) for s in (-1, 1)), id=f"{dev}-button-join"))
    x = 837 * K
    out.append(port(dev, "ethernet", (x - r, y - r, 2 * r, 2 * r), [ring(x), rect(x - 26, y - 21, 52, 28, fill="#8d9298"), *jack(x, y - 18, "down")]))
    x = 917 * K
    shell = [(-29, -9), (29, -9), (29, 2), (20, 10), (-20, 10), (-29, 2)]
    out.append(port(dev, "hdmi", (x - r, y - r, 2 * r, 2 * r), [ring(x), poly([(x + p, y + q) for p, q in shell], fill="#08090a", stroke="#aeb3b9", stroke_width=2),
                                                               rect(x - 20, y - 3, 40, 3.5, fill="#8d9298")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


def top(dev):
    defs = [gradient(f"{dev}-body", "#3a3b3c", "#48494a")]
    out = [rect(0, 0, W, D, rx=D / 2, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#141516", stroke_width=1.5)]
    # The picture shows the controls from behind; here the front edge is at the bottom.
    cx, cy, ink = W / 2, D * 0.5, "#e8eaed"
    marks = path(f"M{cx - 9} {cy - 7} l8 7 l-8 7 M{cx + 3} {cy - 7} v14 M{cx + 9} {cy - 7} v14", fill="none", stroke=ink, stroke_width=2.5)
    marks += "".join(circle(cx + s * 87 * K + a, cy + b, 1.8, fill=ink) for s in (-1, 1) for a in (-4, 4) for b in (-4, 4))
    marks += rect(cx - 11, cy + 41, 22, 3.5, rx=1.7, fill=ink)
    out.append(el("g", marks, id=f"{dev}-controls"))
    return View((-4, -4, W + 8, D + 8), defs, out)


VIEWS = {"front": front, "rear": rear, "top": top}
