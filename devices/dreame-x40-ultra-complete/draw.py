"""Dreame X40 Ultra Complete: station 340 x 457 x 590.5 mm, robot 350 x 350 x 97 mm.

After shop pictures and the drawing in the manual.
"""

from shapes import *

W, H = 340 * MM, 590.5 * MM
R = 350 * MM
LINE = "#a9a7a2"
GOLDS = ((0, "#cdbfa9"), (0.15, "#cbbca4"), (0.3, "#f6efe2"), (0.7, "#f8f1e5"), (0.86, "#c9bba5"), (1, "#e3d8c6"))


def front(dev):
    def X(px):
        return (px - 95) * W / 807

    def Y(px):
        return (px - 10) * W / 807

    defs = [el("linearGradient", "".join(el("stop", offset=o, stop_color=c) for o, c in GOLDS), id=f"{dev}-gold"), gradient(f"{dev}-cavity", "#a9a9a9", "#c9c9c9")]
    out = [rect(0, 0, W, H, rx=14, id=f"{dev}-station", fill="#e9e9e8", stroke=LINE, stroke_width=2)]
    out.append(el("g", "".join(rect(14 + i * 26.6, 4, 12, Y(668) - 4, fill="#dcdcda") for i in range(50)), id=f"{dev}-ribs"))
    out.append(path(f"M{n(X(415))} 0 H{n(X(583))} V16 Q{n(X(583))} 28 {n(X(575))} 28 H{n(X(423))} Q{n(X(415))} 28 {n(X(415))} 16 Z", fill="#f7f7f6", stroke=LINE))
    out.append(rect(X(487), Y(60), 40, 5, rx=2, id=f"{dev}-led", fill="#9a9a98"))
    out.append(text(X(735), Y(645), "DREAME", 38, "#a08f74", font_weight="bold", letter_spacing=3))
    out.append(rect(0, Y(668), W, Y(1036) - Y(668), id=f"{dev}-front-panel", fill=f"url(#{dev}-gold)", stroke="#a3947b", stroke_width=2))
    out.append(rect(X(118), Y(1040), W - 2 * X(118), H - Y(1040), fill=f"url(#{dev}-cavity)"))
    dock = "".join(rect(X(px), Y(1145), 100 * W / 807, H - Y(1145) - 60, rx=36, fill="#4a4b4d", stroke="#ececec", stroke_width=12) for px in (182, 717))
    dock += rect(X(446), Y(1124), 105 * W / 807, 150, rx=16, fill="#2f3032")
    dock += "".join(rect(X(px), Y(1158), 58, 58, rx=12, fill="#d5d5d4", stroke="#6b6c6e", stroke_width=2) for px in (385, 576))
    out.append(el("g", dock, id=f"{dev}-dock"))
    # The docked robot, 97 mm high.
    x0, t = (W - R) / 2, H - 97 * MM - 8
    k = R / 1004

    def RX(px):
        return x0 + px * k

    robot = rect(RX(130), H - 40, R - 260 * k, 40, rx=6, fill="#2a2b2d") + rect(x0, t + 48, R, 300, rx=60, fill="#26272a")
    robot += rect(x0, t + 48, R, 268, rx=48, fill="#f4f4f3", stroke=LINE, stroke_width=2)
    robot += rect(RX(396), t, 212 * k, 48, rx=8, fill="#f4f4f3", stroke=LINE, stroke_width=2) + rect(RX(404), t + 16, 196 * k, 30, rx=6, fill="#2a2b2d")
    robot += rect(RX(300), t + 104, 405 * k, 180, rx=26, fill="#1d1e20") + rect(RX(416), t + 122, 174 * k, 140, rx=16, fill="#303134", stroke="#4a4b4d")
    robot += rect(RX(488), t + 136, 30 * k, 34, rx=5, fill="#c9c6bd") + "".join(circle(RX(px), t + 212, 15, fill="#17181a", stroke="#5a5b5d", stroke_width=2) for px in (473, 503, 533))
    out.append(el("g", robot, id=f"{dev}-robot"))
    return View((x0 - 6, -6, R + 12, H + 12), defs, out)


def rear(dev):
    def X(px):
        return (px - 393) * W / 236

    def Y(px):
        return (px - 38) * H / 438

    line = {"stroke": "#8d9298", "stroke_width": 3}
    out = [rect(0, 0, W, H, rx=14, id=f"{dev}-station", fill="#eeeeed", stroke=LINE, stroke_width=2)]
    out.append(el("g", "".join(circle(X(x), Y(y), 15, fill="#d5d5d4", **line) for x, y in ((452, 73), (603, 69), (443, 248), (603, 241), (452, 443), (601, 433))), id=f"{dev}-screws"))
    x, y, w, h = X(495), Y(66), 60 * W / 236, 30 * H / 438
    out.append(port(dev, "water-hookup", (x, y, w, h), [rect(x, y, w, h, rx=10, fill="#dcdcda", **line), rect(x + 40, y + h / 2 - 34, w - 90, 68, rx=34, fill="#c3c4c5", **line),
                                                        circle(x + w * 0.6, y + h / 2, 24, fill="#a4a6a8", **line)]))
    out.append(circle(X(564), Y(70), 34, fill="#d5d5d4", **line) + circle(X(564), Y(70), 18, fill="#b4b6b8", **line))
    out.append(el("g", rect(X(564) - 26, Y(95) - 48, 52, 96, rx=26, fill="#2a2b2d", **line) + text(X(564), Y(95) - 14, "I", 26, "#fff") + text(X(564), Y(95) + 34, "O", 26, "#fff"), id=f"{dev}-switch"))
    out.append(rect(X(472), Y(122), 10 * W / 236, 25 * H / 438, rx=26, fill="#d5d5d4", **line))
    a, b, c, d = X(438), Y(176), X(612), Y(268)
    out.append(rect(a, b, c - a, d - b, rx=50, id=f"{dev}-cord-slot", fill="#cfd0d1", **line))
    out.append(rect(X(454), Y(190), 116 * W / 236, 64 * H / 438, rx=14, fill="#e4e4e3", **line))
    out.append("".join(rect(X(px) - 20, y, 40, 52, rx=8, fill="#e4e4e3", **line) for px in (463, 512, 560) for y in (b, d - 52)))
    x = X(584)
    out.append(port(dev, "power", (x - 60, b, 120, 40), [rect(x - 54, b + 4, 108, 32, rx=8, fill="#17181a", **line), *(rect(x + s * 26 - 3, b + 12, 6, 18, fill="#c9ccd1") for s in (-1, 1))]))
    out.append(rect(X(493), Y(413), 68 * W / 236, 40 * H / 438, rx=8, id=f"{dev}-cover", fill="#e4e4e3", **line))
    return View((-6, -6, W + 12, H + 12), [], out)


def top(dev):
    k = R / 1323
    c = R / 2
    defs = [el("linearGradient", "".join(el("stop", offset=o, stop_color=s) for o, s in ((0, "#cdbfa9"), (0.5, "#f3eadb"), (1, "#cbbca4"))), id=f"{dev}-gold")]
    mops = "".join(circle(px * k, 1130 * k, 172 * k, fill="#4a4b4d", stroke="#2a2b2d", stroke_width=4) for px in (345, 975))
    brushes = "".join(path(f"M{n(x * k)} {n(y * k)} l{n(a * k)} {n(b * k)}", stroke="#5a5b5d", stroke_width=20) for x, y, a, b in ((1070, 160, 18, -60), (1262, 392, 46, 34)))
    out = [el("g", mops, id=f"{dev}-mops"), el("g", brushes, id=f"{dev}-side-brush"),
           circle(c, c, 655 * k, id=f"{dev}-robot", fill="#e3e3e2", stroke=LINE, stroke_width=2), circle(c, 660 * k, 620 * k, fill="#f8f8f7", stroke="#c3c3c1", stroke_width=2)]
    out.append(path(f"M{n(75 * k)} {n(475 * k)} H{n(200 * k)} L{n(275 * k)} {n(433 * k)} H{n(505 * k)} M{n(825 * k)} {n(440 * k)} H{n(1050 * k)} L{n(1130 * k)} {n(492 * k)} H{n(1255 * k)}", fill="none", stroke="#c3c3c1", stroke_width=4))
    out.append(el("g", rect(555 * k, 168 * k, 230 * k, 60 * k, rx=30 * k, fill="#f1f1f0", stroke="#d5d5d4", stroke_width=2) + "".join(circle(px * k, 199 * k, 11 * k, fill="none", stroke="#9a9a98", stroke_width=2.5) for px in (587, 671, 755)), id=f"{dev}-buttons"))
    out.append(el("g", rect(505 * k, 280 * k, 320 * k, 320 * k, rx=130 * k, fill="#c9c9c8", stroke=LINE, stroke_width=2) + rect(530 * k, 308 * k, 268 * k, 268 * k, rx=112 * k, fill=f"url(#{dev}-gold)", stroke="#fff", stroke_width=4), id=f"{dev}-lidar"))
    out.append(text(655 * k, 1152 * k, "DREAME", 34, "#b7a27e", font_weight="bold", letter_spacing=3))
    return View((-6, -6, R + 12, R + 12), defs, out)


VIEWS = {"front": front, "rear": rear, "top": top}
