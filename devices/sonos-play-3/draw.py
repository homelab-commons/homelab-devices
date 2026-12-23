"""Sonos Play:3, 268 x 160 x 132 mm, lying.

The front after a picture taken at an angle, the top after Sonos' button diagram.
"""

from shapes import *

W, D, H = 268 * MM, 160 * MM, 132 * MM


def front(dev):
    out = [rect(0, 0, W, H, rx=36, id=f"{dev}-case", fill="#4a4d52", stroke="#1b1d20", stroke_width=1.5),
           rect(18, 18, W - 36, H - 36, rx=22, id=f"{dev}-grille", fill="#75757a", stroke="#3a3d41", stroke_width=1.5)]
    d = "".join(f"M{26 + (4 if i % 2 else 0)} {28 + i * 8} H{W - 26}" for i in range(60))
    out.append(path(d, stroke="#55565b", stroke_width=3, stroke_dasharray="3 5", fill="none"))
    y = H - 24 * MM
    out.append(el("g", rect(W / 2 - 88, y - 26, 176, 52, rx=24, fill="#e8e9ea", stroke="#8d9298") + text(W / 2, y + 11, "SONOS", 32, "#6b7076", letter_spacing=3), id=f"{dev}-badge"))
    return View((-4, -4, W + 8, H + 8), [], out)


def top(dev):
    def X(px):
        return (px - 97) * W / 560

    def Y(py):
        return (py - 133) * D / 339

    defs = [gradient(f"{dev}-body", "#f1f0f0", "#e4e2e2")]
    out = [path(f"M{n(X(163))} {n(Y(160))} H{n(X(588))} L{n(X(654))} {n(Y(430))} Q{n(X(377))} {n(Y(463))} {n(X(100))} {n(Y(432))} Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#a9aaad", stroke_width=1.5),
           path(f"M{n(X(161))} {n(Y(161))} L{n(X(166))} {n(Y(143))} Q{n(X(169))} 0 {n(X(180))} 0 H{n(X(572))} Q{n(X(582))} 0 {n(X(584))} {n(Y(143))} L{n(X(589))} {n(Y(160))} Z", id=f"{dev}-rear-edge", fill="#4a4d50", stroke="#2a2d31"),
           path(f"M{n(X(99))} {n(Y(431))} Q{n(X(377))} {n(Y(463))} {n(X(655))} {n(Y(429))} L{W} {n(Y(448))} L{n(X(650))} {n(Y(455))} Q{n(X(377))} {n(D + Y(150))} {n(X(105))} {n(Y(458))} L0 {n(Y(451))} Z", id=f"{dev}-front-edge", fill="#4a4d50", stroke="#2a2d31")]
    x, ink = X(376), {"stroke": "#77797c", "stroke_width": 1.5, "fill": "none"}
    keys = rect(x - 19, Y(345), 38, Y(152), rx=7, fill="#ececec", stroke="#77797c", stroke_width=1.5) + path(f"M{n(x - 8)} {n(Y(350))} l8 4.5 l-8 4.5 Z M{n(x + 3)} {n(Y(350))} v9 M{n(x + 7)} {n(Y(350))} v9", **ink)
    keys += rect(x - 19, Y(376), 38, Y(180), rx=7, fill="#ececec", stroke="#77797c", stroke_width=1.5) + path(f"M{n(x - 5)} {n(Y(386))} h10 M{n(x)} {n(Y(386) - 5)} v10 M{n(x - 5)} {n(Y(413))} h10 M{n(x - 5)} {n(Y(402))} h10 v-6 Z", **ink)
    out.append(el("g", keys, id=f"{dev}-buttons"))
    out.append(rect(x - 9, Y(370.5) - 5, 18, 10, rx=5, id=f"{dev}-led", fill="#3a4550"))
    return View((-4, -4, W + 8, D + 8), defs, out)


VIEWS = {"front": front, "top": top}
