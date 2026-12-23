"""Homematic IP HmIP-eTRV-2 radiator thermostat, 58 x 71 x 97 mm.

After the maker's product pictures. The top carries the display, the wheel is at the front end.
"""

from shapes import *

W, H, D = 58 * MM, 71 * MM, 97 * MM
BODY, EDGE = "#f6f6f4", "#b4b7ba"


def nut(dev, x, y, w, h, upright):
    """The ribbed metal union nut."""
    out = [rect(x, y, w, h, rx=3, fill="#c9ccd0", stroke="#8d9298")]
    for i in range(1, 17 if upright else 14):
        step = i * (w / 17 if upright else h / 14)
        out.append(rect(x + step - 0.8, y + 2, 1.6, h - 4, fill="#80858b") if upright
                   else rect(x + 2, y + step - 0.8, w - 4, 1.6, fill="#80858b"))
    return el("g", "".join(out), id=f"{dev}-nut")


def top(dev):
    kx, ky = W / 325, D / 589

    def p(px, py):
        return f"{n((px - 750) * kx)} {n((py - 633) * ky)}"

    def box(x1, y1, x2, y2, **kw):
        return rect((x1 - 750) * kx, (y1 - 633) * ky, (x2 - x1) * kx, (y2 - y1) * ky, **kw)

    out = [nut(dev, 68 * kx, 0, 185 * kx, 75 * ky, True),
           box(820, 700, 1006, 718, fill="#e8e8e6", stroke=EDGE),
           path(f"M{p(752, 750)} Q{p(755, 718)} {p(800, 715)} H{n((1025 - 750) * kx)} Q{p(1072, 718)} {p(1074, 750)} "
                f"L{p(1072, 1140)} Q{p(1070, 1170)} {p(1040, 1180)} H{n((785 - 750) * kx)} Q{p(755, 1170)} {p(752, 1140)} Z",
                id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           box(803, 745, 1024, 968, rx=10, fill="#fbfbfa", stroke="#c9cbcd"),
           box(814, 753, 1016, 885, id=f"{dev}-screen", fill="#b9c4bc", stroke="#7d847f"),
           text((900 - 750) * kx, (862 - 633) * ky, "21.0", 50, "#1b1f1d", font_weight="bold"),
           text((990 - 750) * kx, (793 - 633) * ky, "°C", 13, "#1b1f1d"),
           text((838 - 750) * kx, (880 - 633) * ky, "MANU", 8, "#1b1f1d"),
           box(894, 915, 933, 952, rx=5, fill="#fff", stroke="#8d9298"),
           box(903, 923, 924, 944, rx=3, fill="none", stroke="#2f86a8", stroke_width=2),
           text((913 - 750) * kx, (1002 - 633) * ky, "homematic IP", 14, "#85898d"),
           path(f"M{p(765, 1178)} Q{p(765, 1150)} {p(800, 1147)} H{n((1030 - 750) * kx)} Q{p(1062, 1150)} {p(1062, 1178)} "
                f"Q{p(1055, 1222)} {p(913, 1222)} Q{p(772, 1222)} {p(765, 1178)} Z", id=f"{dev}-wheel", fill="#f1f1ef", stroke=EDGE)]
    return View((-4, -4, W + 8, D + 8), [], out)


def right(dev):
    kx, ky = D / 593, H / 410

    def p(px, py):
        return f"{n((px - 10) * kx)} {n((py - 733) * ky)}"

    out = [nut(dev, 512 * kx, 57 * ky, 83 * kx, 190 * ky, False),
           path(f"M{p(500, 838)} H{n((525 - 10) * kx)} V{n((960 - 733) * ky)} H{n((500 - 10) * kx)} Z", fill="#e8e8e6", stroke=EDGE),
           path(f"M{p(62, 795)} C{p(130, 750)} {p(180, 740)} {p(270, 735)} L{p(420, 733)} Q{p(470, 735)} {p(478, 780)} "
                f"L{p(505, 830)} V{n((965 - 733) * ky)} L{p(478, 1000)} L{p(455, 1135)} L{p(100, 1143)} L{p(55, 1130)} Z",
                id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           rect((225 - 10) * kx, 0, 55 * kx, 10 * ky, rx=1.5, fill="#8d9298"),
           path(f"M{p(57, 985)} C{p(200, 940)} {p(330, 870)} {p(505, 850)} M{p(57, 985)} Q{p(110, 1050)} {p(100, 1143)}",
                fill="none", stroke="#c9cbcd", stroke_width=1.2),
           path(f"M{p(62, 832)} Q{p(12, 840)} {p(12, 900)} V{n((1080 - 733) * ky)} Q{p(12, 1125)} {p(55, 1128)} "
                f"L{p(62, 1100)} Z", id=f"{dev}-wheel", fill="#f1f1ef", stroke=EDGE)]
    return View((-4, -4, D + 8, H + 8), [], out)


def front(dev):
    kx, ky = W / 475, H / 603

    def p(px, py):
        return f"{n((px - 65) * kx)} {n(py * ky)}"

    out = [path(f"M{p(105, 30)} Q{p(303, -12)} {p(505, 30)} L{p(540, 300)} V{n(380 * ky)} C{p(530, 520)} {p(420, 602)} {p(303, 602)} "
                f"C{p(185, 602)} {p(75, 520)} {p(65, 380)} V{n(300 * ky)} Z", id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.2),
           rect((150 - 65) * kx, 0, 305 * kx, 45 * ky, rx=4, fill="#d9dbdc", stroke=EDGE),
           rect((276 - 65) * kx, 8 * ky, 52 * kx, 30 * ky, rx=3, fill="#fff", stroke="#2f86a8", stroke_width=1.5),
           text((303 - 65) * kx, 72 * ky, "homematic IP", 11, "#85898d"),
           circle((303 - 65) * kx, (370 - 0) * ky, 213 * kx, id=f"{dev}-wheel", fill="#f9f9f8", stroke=EDGE, stroke_width=1.5),
           rect((272 - 65) * kx, 112 * ky, 57 * kx, 7 * ky, rx=2, fill="#2a2d31"),
           rect((283 - 65) * kx, 125 * ky, 35 * kx, 6 * ky, rx=2, fill="#2a2d31")]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"top": top, "front": front, "right": right}
