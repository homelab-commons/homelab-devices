"""Sonos One (Gen 1), 119.7 x 119.7 x 161.45 mm.

After Sonos' straight product pictures, stretched to the stated size.
"""

from math import cos, radians, sin

from shapes import *

W, D, H = 119.7 * MM, 119.7 * MM, 161.45 * MM


def body(dev, seam_top, seam_bottom):
    defs = [gradient(f"{dev}-body", "#fbfbfb", "#f0f0f0")]
    y = H * seam_bottom
    foot = f"{n(W - 2)} {n(y)} Q{n(W * 0.94)} {n(H - 10)} {n(W * 0.76)} {H} H{n(W * 0.24)} Q{n(W * 0.06)} {n(H - 10)} 2 {n(y)}"
    return defs, [path(f"M0 12 Q0 2 14 0 H{n(W - 14)} Q{n(W)} 2 {n(W)} 12 V{n(y - 12)} L{foot} L0 {n(y - 12)} Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#b4b6b8", stroke_width=1.5),
                  path(f"M{foot} Z", id=f"{dev}-foot", fill="#c4c5c6"),
                  path(f"M1 {n(H * seam_top)} H{W - 1}", stroke="#c4c5c6", fill="none")]


def grille(dev, top, bottom, spans):
    """Rows of slots as dashed lines, every other row shifted."""
    rows = round((bottom - top) * 161.45 / 1.33)
    d = "".join(f"M{n(a + (3.8 if i % 2 else 0))} {n(H * top + i * 1.33 * MM)} H{n(b)}" for i in range(rows) for a, b in spans)
    return path(d, id=f"{dev}-grille", stroke="#3a3c3f", stroke_width=1.8, stroke_dasharray="7 4", fill="none")


def front(dev):
    defs, out = body(dev, 0.102, 0.935)
    out.append(grille(dev, 0.121, 0.93, [(6, W - 6)]))
    out.append(text(W / 2, H * 0.062, "SONOS", 28, "#c9cbcd", font_weight="bold", letter_spacing=4))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    defs, out = body(dev, 0.102, 0.935)
    k = W / 890
    out.append(grille(dev, 0.122, 0.925, [(6, 275 * k), (615 * k, W - 6)]))

    def Y(py):
        return py * H / 1277

    out.append(rect(W / 2 - 93 * k, Y(743), 186 * k, Y(378), rx=93 * k, id=f"{dev}-panel", fill="#f7f7f7", stroke="#55585c", stroke_width=1.2))
    y = Y(836)
    out.append(el("g", circle(W / 2, y, 59 * k, fill="#f2f2f2", stroke="#3a3c3f", stroke_width=1.2) + "".join(circle(W / 2 + s * 5, y, 4.5, fill="none", stroke="#aeb0b3", stroke_width=1.8) for s in (-1, 1)), id=f"{dev}-button-join"))
    top = Y(1007) - 19
    out.append(port(dev, "ethernet", (W / 2 - 27, top - 4, 54, 46), [rect(W / 2 - 27, top - 4, 54, 46, rx=2, fill="#2a2c2f"), *jack(W / 2, top, "up")]))
    out.append(path(f"M{n(W / 2 - 50 * k)} {n(H)} V{n(Y(1242))} q0 -6 6 -6 h{n(100 * k - 12)} q6 0 6 6 V{n(H)} Z", id=f"{dev}-cord-exit", fill="#8d9093"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def top(dev):
    c, k = W / 2, W / 900
    # A square with bulging sides: a superellipse
    curve = [(cos(radians(w)), sin(radians(w))) for w in range(0, 360, 3)]
    bulge = [tuple(c + c * (abs(v) ** (2 / 3.1)) * (1 if v > 0 else -1) for v in xy) for xy in curve]
    out = [poly(bulge, id=f"{dev}-case", fill="#f7f7f7", stroke="#b4b6b8", stroke_width=1.5)]
    ring = "".join(circle(c + s * 274 * k * cos(radians(w)), c - 274 * k * s * sin(radians(w)), 1.6, fill="#77797c") for s in (-1, 1) for w in range(24, 157, 6))
    ink = {"stroke": "#aeb0b3", "stroke_width": 2, "fill": "none"}
    out.append(el("g", ring, id=f"{dev}-microphones"))
    out.append(rect(c - 25 * k, 334 * k, 50 * k, 9 * k, rx=4.5 * k, id=f"{dev}-led", fill="#c9cbcd", stroke="#aeb0b3"))
    out.append(rect(c - 5 * k, 92 * k, 10 * k, 18 * k, rx=5 * k, id=f"{dev}-button-microphone", fill="#c9cbcd"))
    out.append(path(f"M{n(c - 10 * k)} {n(106 * k)} q{n(10 * k)} {n(16 * k)} {n(20 * k)} 0", **ink))
    out.append(path(f"M{n(c - 19 * k)} {n(436 * k)} l{n(14 * k)} {n(14 * k)} l{n(-14 * k)} {n(14 * k)} M{n(c + 4 * k)} {n(436 * k)} v{n(28 * k)} M{n(c + 15 * k)} {n(436 * k)} v{n(28 * k)}", id=f"{dev}-button-play", **ink))
    out.append(el("g", "".join(circle(c + s * (276 + q) * k, c + r * k, 1.8, fill="#c9cbcd") for s in (-1, 1) for q in (-8, 8) for r in (-8, 8)), id=f"{dev}-volume"))
    return View((-4, -4, W + 8, D + 8), [], out)


VIEWS = {"front": front, "rear": rear, "top": top}
