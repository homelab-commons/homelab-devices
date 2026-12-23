"""Reolink E1 Zoom, 84 x 118 mm, the version with Ethernet.

After the maker's straight pictures.
"""

from math import cos, pi, sin

from shapes import *

W, H = 84 * MM, 118 * MM


def case(dev, X, Y, ball, neck, rim):
    """Ball, cone and foot; neck = (left, right, y), rim = (y top, y bottom)."""
    defs = [el("linearGradient", "".join(el("stop", offset=o, stop_color=c) for o, c in ((0, "#f2f3f4"), (0.45, "#ffffff"), (1, "#c9cccf"))), id=f"{dev}-body")]
    kw = {"fill": f"url(#{dev}-body)", "stroke": "#a9adb2", "stroke_width": 1.2}
    top, low = Y(rim[0]), Y(rim[1])
    out = [path(f"M0 {n(low - 6)} Q14 {n(H)} 60 {n(H)} H{W - 60} Q{W - 14} {n(H)} {W} {n(low - 6)} Z", fill="#b9bcc0", stroke="#8d9298"),
           circle(X(ball[0]), Y(ball[1]), Y(ball[1]), id=f"{dev}-ball", **kw),
           path(f"M{n(X(neck[0]))} {n(Y(neck[2]))} H{n(X(neck[1]))} L{W} {n(top)} H0 Z", stroke_linejoin="round", **kw),
           rect(0, top, W, low - top, rx=5, id=f"{dev}-foot", **kw)]
    return defs, out


def front(dev):
    def X(px):
        return (px - 89) * W / 222

    def Y(px):
        return (px - 36) * H / 328

    k = W / 222
    defs, out = case(dev, X, Y, (200, 146), (140, 260, 240), (284, 342))
    out.append(rect(X(131), Y(40), 138 * k, 187 * k, rx=69 * k, fill="#d5d8db", stroke="#a9adb2"))
    out.append(rect(X(136), Y(45), 128 * k, 178 * k, rx=64 * k, id=f"{dev}-face", fill="#17181a", stroke="#000"))
    lens = "".join(circle(X(200), Y(146), r * k, fill=f, stroke="#33363a") for r, f in ((58, "#1e2022"), (38, "#26282b"), (29, "#0b0c0e"), (19, "#15171a"), (6, "#3d4a5c")))
    out.append(el("g", lens, id=f"{dev}-lens"))
    out.append(text(W / 2, Y(327), "reolink", 30, "#1a9ad6", font_weight="bold"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    def X(px):
        return (px - 314) * W / 272

    def Y(px):
        return (px - 48) * H / 403

    k = W / 272
    defs, out = case(dev, X, Y, (450, 175), (380, 520, 284), (336, 420))
    holes = "".join(circle(X(450) + r * k * cos(2 * pi * (i + s) / m), Y(176) + r * k * sin(2 * pi * (i + s) / m), 2.8, fill="#17181a" if r > 60 else "#4a4d52")
                    for r, m, s in ((22, 12, 0), (30, 14, 0.5), (38, 16, 0), (46, 18, 0.5), (65, 14, 0), (74, 14, 0.5)) for i in range(m))
    out.append(el("g", holes, id=f"{dev}-speaker"))
    out.append(rect(X(401), Y(362), 98 * k, 62 * k, rx=6, id=f"{dev}-recess", fill="#eceef0", stroke="#c3c7cb"))
    x, y, w, h = X(408), Y(369), 57 * k, 44 * k
    out.append(port(dev, "ethernet", (x, y, w, h), [rect(x, y, w, h, fill="#a4a7ab", stroke="#6b7076"), *jack(x + w / 2, y + 8, "up")]))
    x, y, w = X(472), Y(395), 19 * k
    out.append(port(dev, "power", (x, y, w, w), [rect(x, y, w, w, rx=1.5, fill="#2a2d31", stroke="#17181a"), circle(x + w / 2, y + w / 2, 8, fill="#0b0c0e", stroke="#6b7076"),
                                                 circle(x + w / 2, y + w / 2, 2, fill=GOLD)]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
