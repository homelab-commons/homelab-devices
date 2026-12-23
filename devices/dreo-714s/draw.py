"""Dreo 714S heater, 280 x 180 x 315 mm.

After a review picture and the line art on the box.
"""

from shapes import *

W, H = 280 * MM, 315 * MM
LINE = "#a9aaac"


def front(dev):
    def X(px):
        return (px - 1165) * W / 1195

    def Y(px):
        return (px - 15) * H / 1415

    cx, cy, r = X(1774), Y(560), 515 * W / 1195
    cradle = (f"M0 {n(Y(445))} Q{n(X(1190))} {n(Y(425))} {n(X(1255))} {n(Y(450))} L{n(X(2285))} {n(Y(445))} Q{n(X(2330))} {n(Y(420))} {W} {n(Y(440))} "
              f"L{n(X(2345))} {n(Y(1200))} Q{n(X(2320))} {H} {n(X(2080))} {H} H{n(X(1420))} Q{n(X(1200))} {H} {n(X(1185))} {n(Y(1200))} Z")
    out = [path(cradle, id=f"{dev}-cradle", fill="#eeeeec", stroke=LINE, stroke_width=3),
           circle(cx, cy, r, id=f"{dev}-head", fill="#f4f4f3", stroke=LINE, stroke_width=3),
           circle(cx, cy, r - 30, fill="#4a4d52")]
    blades = "".join(path(f"M{n(cx)} {n(cy - 0.2 * r)} Q{n(cx + 0.45 * r)} {n(cy - 0.45 * r)} {n(cx + 0.45 * r)} {n(cy - 0.82 * r)}",
                          fill="none", stroke="#17181a", stroke_width=18, transform=f"rotate({i * 9} {n(cx)} {n(cy)})") for i in range(40))
    out.append(el("g", blades, id=f"{dev}-grille"))
    out += [circle(cx, cy, 0.18 * r, fill="#c9ccd1", stroke=LINE, stroke_width=2), text(cx, cy + 14, "DREO", 42, "#17181a", font_weight="bold")]
    out.append(path(f"M{n(X(1250))} {n(Y(1262))} L{n(X(2300))} {n(Y(1232))} Q{n(X(2150))} {n(Y(1395))} {n(X(2000))} {n(Y(1390))} "
                    f"L{n(X(1520))} {n(Y(1396))} Q{n(X(1330))} {n(Y(1390))} {n(X(1250))} {n(Y(1262))} Z", id=f"{dev}-panel", fill="#9a9fa4"))
    marks = "".join(text(X(px), Y(1345), s, 34, "#2a2d31", id=f"{dev}-button-{k}") for px, s, k in
                    ((1530, "↻", "oscillate"), (1625, "◡", "timer"), (1718, "−", "minus"), (2047, "+", "plus"), (2136, "≡", "mode"), (2227, "⏻", "power")))
    out.append(marks)
    return View((-8, -8, W + 16, H + 16), [], out)


VIEWS = {"front": front}
