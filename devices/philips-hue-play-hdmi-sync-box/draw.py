"""Philips Hue Play HDMI Sync Box, 182 x 99 x 23 mm.

The rear follows a straight photo, the top Philips' picture of the box contents.
"""

from shapes import *

W, D, H = 182 * MM, 99 * MM, 23 * MM
K = W / 641


def X(px):
    return (px - 103) * K


def Y(px):
    return (px - 224) * K


def top(dev):
    defs = [gradient(f"{dev}-body", "#38383a", "#2b2b2d")]
    out = [rect(0, 0, W, D, rx=68, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#111213", stroke_width=1.5),
           text(W / 2, D / 2 + 12, "hue", 46, "#1d1d1f")]
    return View((-4, -4, W + 8, D + 8), defs, out)


def case(dev):
    defs = [gradient(f"{dev}-body", "#38383b", "#1d1d1f")]
    return defs, [path(f"M6 0 H{W - 6} Q{W - 3} 0 {W - 3} 4 L{W} {H - 12} Q{W} {H} {W - 16} {H} H16 Q0 {H} 0 {H - 12} L3 4 Q3 0 6 0 Z",
                       id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1)]


def front(dev):
    defs, out = case(dev)
    out += [text(W / 2, H / 2 + 6, "PHILIPS", 17, "#0b0c0e", font_weight="bold"), led(W * 0.72, H / 2, "#fff", f"{dev}-led", 2),
            rect(W * 0.813 - 27, H / 2 - 13, 54, 26, rx=13, id=f"{dev}-window", fill="#08090a", stroke="#48484b")]
    return View((-4, -4, W + 8, H + 8), defs, out)


def hdmi(dev, name, cx, label=""):
    x, y, w, h = X(cx) - 28.5 * K, Y(247), 57 * K, 25 * K
    pts = [(0, 0), (w, 0), (w, 15), (w - 6, 18), (w - 11, h), (11, h), (6, 18), (0, 15)]
    return port(dev, name, (x, y, w, h), [poly([(x + a, y + b) for a, b in pts], fill="#0b0c0e", stroke="#c9ccd0", stroke_width=2, stroke_linejoin="round"),
                                          rect(x + 12, y + 9, w - 24, 4, fill="#6b7076"), text(X(cx), Y(281), label, 7, "#c9ccd0") if label else ""])


def rear(dev):
    defs, out = case(dev)
    ink = "#c9ccd0"
    out.append(path(f"M{n(X(130))} {n(H - 1)} V{n(Y(246))} Q{n(X(130))} {n(Y(234))} {n(X(142))} {n(Y(234))} H{n(X(710))} Q{n(X(722))} {n(Y(234))} {n(X(722))} {n(Y(246))} V{n(H - 1)} Z",
                    fill="#0d0d10", stroke="#48484b", stroke_width=0.8))
    out += [hdmi(dev, f"hdmi{i + 1}", 191.5 + i * 86.3, f"HDMI {i + 1}") for i in range(4)]
    out.append(rect(X(523), Y(241), 69 * K, 35 * K, rx=7, fill="none", stroke="#48484b"))
    out.append(hdmi(dev, "out-tv", 557.5))
    for a, b, s, gap in ((160, 482, "IN", 5), (523, 596, "OUT / TV", 16)):
        c = (a + b) / 2
        out.append(text(X(c), Y(290), s, 7, ink) + rect(X(a), Y(288), (c - gap - a) * K, 0.8, fill=ink) + rect(X(c + gap), Y(288), (b - c - gap) * K, 0.8, fill=ink))
    x, y, w, h = X(627) - 14, Y(265) - 5.5, 28, 11
    out.append(port(dev, "usb", (x, y, w, h), [poly([(x + 4, y), (x + w - 4, y), (x + w, y + 4), (x + w, y + h), (x, y + h), (x, y + 4)], fill="#0b0c0e", stroke="#8d9298", stroke_width=1.3),
                                               rect(x + 7, y + 4, w - 14, 2.4, fill="#6b7076"), text(X(627), Y(290), "USB", 7, ink)]))
    px, py = X(680), Y(262)
    out.append(port(dev, "power", (px - 12, py - 12, 24, 24), [circle(px, py, 10.5, fill="#050506", stroke="#3a3d41", stroke_width=1.2), circle(px, py, 2.4, fill=ink),
                                                               text(px, Y(290), "POWER", 7, ink)]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"top": top, "front": front, "rear": rear}
