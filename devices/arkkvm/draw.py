"""ArkKVM, 52 x 67.8 x 40.8 mm.

After the maker's straight pictures. The addresses on the screen are left out.
"""

from shapes import *

W, H = 52 * MM, 40.77 * MM
K = W / 798
RED, ORANGE = "#d9533b", "#ff7a62"


def X(px):
    return (px - 112) * K


def Y(px):
    return (px - 34) * K


def front(dev):
    defs = [gradient(f"{dev}-body", "#2c3032", "#565b5d")]
    # The slanted face stands in front of the base.
    out = [rect(0, Y(300), W, H - Y(300), rx=14, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1),
           rect(0, 0, W, 575 * K, rx=50, fill=ORANGE, stroke="#a83a27", stroke_width=0.8),
           rect(X(135), Y(47), 752 * K, 522 * K, rx=44, fill=RED),
           rect(X(138), Y(50), 746 * K, 516 * K, rx=43, fill="#121313", stroke="#0b0c0e"),
           rect(X(244), Y(96), 535 * K, 411 * K, rx=20, id=f"{dev}-screen", fill="#000", stroke="#2a2d31", stroke_width=0.6),
           text(X(292), Y(187), "ARKKVM", 11.5, "#fff", "start", font_weight="bold")]
    for name, px in (("USB", 597), ("HDMI", 684)):
        out.append(el("g", text(X(px), Y(162), name, 5, "#1fc48a")
                      + rect(X(px) - 6, Y(180), 12, 6.5, rx=2, fill="none", stroke="#1fc48a", stroke_width=1.2), id=f"{dev}-status-{name.lower()}"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    defs = [gradient(f"{dev}-body", "#4e5051", "#3c3e3f")]
    out = [rect(0, 0, W, H, rx=48, fill=ORANGE),
           path(f"M0 46 Q2 2 50 2 H{W - 50} Q{W - 2} 2 {W} 46 V{n(H - 20)} Q{W} {n(H)} {W - 20} {n(H)} H20 Q0 {n(H)} 0 {n(H - 20)} Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1),
           rect(X(124), Y(250), 774 * K, 396 * K, rx=16, fill="#6f7172", stroke="#17181a", stroke_width=1)]
    out.append(el("g", screw(X(184), Y(448), 8.5) + screw(X(837), Y(448), 8.5), id=f"{dev}-screws"))
    ink = "#d5d8dc"
    bolt = [(0, 0), (4, 0), (2.4, 4), (5, 4), (-1.5, 11), (0, 6), (-2, 6)]
    x, y = X(178), Y(353)
    x0, y0, w, h = X(251), Y(296), 242 * K, 196 * K
    out.append(port(dev, "lan", (x0, y0, w, h),
                    [rect(x0, y0, w, h, fill="#8b8d8e", stroke="#0b0c0e", stroke_width=1.5), *jack(X(372), Y(303), "up"),
                     poly([(x + a, y + b) for a, b in bolt], fill=ink),
                     path(f"M{n(X(200))} {n(Y(383))} v-6 h2.5 v-2.5 h6 v2.5 h2.5 v6 Z", fill="none", stroke=ink, stroke_width=1.3)]))
    # RJ12 socket for the ATX extension.
    x0, y0, w, h = X(544), Y(309), 208 * K, 186 * K
    cx, t = X(648), Y(334)
    slot = [(-20, 0), (20, 0), (20, 27), (12, 27), (12, 39), (-12, 39), (-12, 27), (-20, 27)]
    pins = "".join(rect(cx - 12.6 + i * 4.7, t + 1.5, 1.7, 10, fill=GOLD) for i in range(6))
    sx, sy = X(764), Y(367)
    out.append(port(dev, "extension", (x0, y0, w, h),
                    [rect(x0, y0, w, h, fill="#8b8d8e", stroke="#0b0c0e", stroke_width=1.5),
                     poly([(cx + a, t + b) for a, b in slot], fill="#0b0c0e", stroke="#000", stroke_width=0.6), pins,
                     path(f"M{n(sx)} {n(sy)} h7 M{n(sx)} {n(sy + 3)} h2 l2 3 h2 M{n(sx)} {n(sy - 3)} h2 l2 -3 h2", fill="none", stroke=ink, stroke_width=1.2),
                     *(circle(sx + a, sy + b, 1.6, fill="none", stroke=ink, stroke_width=1) for a, b in ((8.5, 0), (7.5, 6), (7.5, -6)))]))
    ux, uy = X(248), Y(541)
    out.append(rect(X(301), Y(514), 145 * K, 56 * K, rx=7.3, fill="#4a4d52", stroke="#17181a"))
    out.append(usb_c(dev, "usb-c", X(373), Y(541.5), 33, 11))
    out.append(path(f"M{n(ux)} {n(uy)} h12 m-9 0 l3 -4 h2 m-3 4 l3 4 h2", fill="none", stroke=ink, stroke_width=1.2) + circle(ux, uy, 1.6, fill=ink))
    x0, y0, w, h = X(530), Y(523), 236 * K, 93 * K
    shell = [(0, 6.5), (6, 3.5), (10, 0), (w - 10, 0), (w - 6, 3.5), (w, 6.5), (w, h - 4), (w - 4, h), (4, h), (0, h - 4)]
    out.append(port(dev, "hdmi", (x0, y0, w, h),
                    [poly([(x0 + a, y0 + b) for a, b in shell], fill="#0b0c0e", stroke="#aeb3b9", stroke_width=1.8, stroke_linejoin="round"),
                     rect(x0 + 10, y0 + 10.5, w - 20, 3.4, fill="#8d9298"), text(X(818), Y(577), "HDMI", 8.5, ink, font_weight="bold")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


def left(dev):
    k = 67.8 * MM / 798

    def P(px, py):
        return f"{n((px - 112) * k)} {n((py - 52) * k)}"

    defs = [gradient(f"{dev}-body", "#4d5052", "#3a3d3f")]
    out = [path(f"M{P(112, 220)} L{P(124, 208)} L{P(500, 208)} Q{P(540, 208)} {P(575, 170)} L{P(702, 52)} L{P(718, 58)} L{P(908, 470)} "
                f"L{P(900, 492)} Q{P(880, 531)} {P(845, 531)} L{P(124, 531)} L{P(112, 519)} Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1.2, stroke_linejoin="round"),
           path(f"M{P(716, 57)} L{P(728, 64)} L{P(740, 74)} L{P(909, 436)} L{P(908, 470)} Z", fill="#0b0c0e", stroke="#0b0c0e", stroke_linejoin="round"),
           path(f"M{P(702, 52)} L{P(718, 58)} L{P(908, 470)} L{P(900, 492)} Z", fill=RED),
           path(f"M{P(124, 208)} L{P(124, 531)}", stroke="#17181a", stroke_width=1.2)]
    holes = "".join(circle((153 + i * 18.4 - 112) * k, (326 - (i % 2) * 10.6 + j * 21.2 - 52) * k, 2.2, fill="#0b0c0e")
                    for i in range(15) for j in range(6 + i % 2))
    out.append(el("g", holes, id=f"{dev}-speaker"))
    out.append(circle((573 - 112) * k, (373 - 52) * k, 1.9, id=f"{dev}-reset", fill="#0b0c0e"))
    return View((-4, -4, 67.8 * MM + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear, "left": left}
