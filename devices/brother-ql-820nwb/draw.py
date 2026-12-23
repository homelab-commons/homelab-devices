"""Brother QL-820NWB, 125 x 234 x 145 mm.

After a picture taken from above and a small perspective drawing; heights are estimated.
"""

from shapes import *

W, H = 125 * MM, 145 * MM
K = W / 417  # pixels of the front picture


def front(dev):
    def X(px):
        return (px - 240) * K

    def Y(py):  # the upper part of the picture is the sloped face, 103 mm high seen from the front
        return (py - 125) * 103 * MM / 457

    out = [path(f"M{n(X(262))} {n(Y(210))} Q{n(X(266))} 0 {n(X(335))} 0 H{n(X(562))} Q{n(X(631))} 0 {n(X(635))} {n(Y(210))} L{W} {n(H * 0.72)} L{n(W - 14)} {H - 30} Q{n(W - 20)} {H} {n(W - 60)} {H} H60 Q20 {H} 14 {H - 30} L0 {n(H * 0.72)} Z",
                id=f"{dev}-case", fill="#eceded", stroke="#a9abad", stroke_width=1.5),
           path(f"M{n(X(284))} {n(Y(232))} L{n(X(296))} {n(Y(140))} Q{n(X(305))} 0 {n(X(345))} 0 H{n(X(552))} Q{n(X(592))} 0 {n(X(601))} {n(Y(140))} L{n(X(614))} {n(Y(232))} L{n(X(627))} {n(Y(510))} Q{n(X(624))} {n(Y(582))} {n(X(565))} {n(Y(582))} H{n(X(333))} Q{n(X(274))} {n(Y(582))} {n(X(271))} {n(Y(510))} Z",
                id=f"{dev}-face", fill=f"url(#{dev}-face-fill)", stroke="#17181a", stroke_width=1.5),
           path(f"M{n(X(284))} {n(Y(232))} Q{n(X(300))} {n(Y(222))} {n(X(320))} {n(Y(222))} H{n(X(578))} Q{n(X(598))} {n(Y(222))} {n(X(614))} {n(Y(232))}", stroke="#0b0c0e", stroke_width=2, fill="none"),
           path(f"M8 {H - 160} Q30 {H - 138} 90 {H - 138} H{W - 90} Q{W - 30} {H - 138} {W - 8} {H - 160}", stroke="#a9abad", stroke_width=1.5, fill="none"),
           text(X(451), Y(156), "brother", 24, font_weight="bold"), text(X(451), Y(180), "QL-820NWB", 13),
           rect(X(386), Y(190), 127 * K, 30, rx=4, id=f"{dev}-latch", fill="#17181a", stroke="#0b0c0e"),
           rect(X(326), Y(241), 247 * K, 105 * 103 * MM / 457, rx=9, fill="#3a3b3d", stroke="#1b1c1e", stroke_width=1.5),
           rect(X(352), Y(264), 196 * K, 64 * 103 * MM / 457, id=f"{dev}-screen", fill="#55604f", stroke="#26282a"),
           circle(X(310), Y(378), 4, id=f"{dev}-led", fill="#3bd63b")]
    keys, y = "", Y(377)
    for px, w, s in ((335, 22, "power"), (367, 22, "cut"), (400, 22, "Menu"), (433, 22, "back"), (471, 32, "▲"), (514, 32, "▼"), (557, 32, "OK")):
        x = X(px)
        keys += rect(x - w * K / 2, y - 11, w * K, 22, rx=4, fill="#2c2d2f", stroke="#6b7076")
        if s == "power":
            keys += path(f"M{n(x - 3)} {n(y - 3)} a5 5 0 1 0 6 0 M{n(x)} {n(y - 6)} v6", stroke="#e8eaed", stroke_width=1.3, fill="none")
        elif s == "cut":
            keys += path(f"M{n(x - 6)} {n(y - 5)} l12 8 M{n(x - 6)} {n(y + 5)} l12 -8", stroke="#e8eaed", stroke_width=1.3, fill="none")
        elif s == "back":
            keys += path(f"M{n(x - 2)} {n(y - 7)} l-4 4 l4 4 M{n(x - 6)} {n(y - 3)} h9 a4 4 0 0 1 0 8 h-6", stroke="#e8eaed", stroke_width=1.3, fill="none")
        else:
            keys += text(x, y + 3, s, 8 if s != "Menu" else 7)
    out.append(el("g", keys, id=f"{dev}-buttons"))
    a, b, t, u = X(325), X(575), Y(433), Y(572)
    out.append(rect(a, t, b - a, u - t, rx=3, id=f"{dev}-label-slot", fill="#101112", stroke="#0b0c0e"))
    out.append(rect(a + 3, Y(526), b - a - 6, u - Y(526) - 2, fill="#3a3b3d"))
    out.append(path(f"M{n(a)} {n(Y(462))} H{n(b)}" + "".join(f"M{n(X(px))} {n(Y(484))} V{n(u - 3)}" for px in (353, 392, 430, 469, 508, 546)), stroke="#26282a", stroke_width=2, fill="none"))
    defs = [gradient(f"{dev}-face-fill", "#4a4b4d", "#2c2d2f")]
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    out = [path(f"M6 {H * 0.32} Q10 0 90 0 H{W - 90} Q{W - 10} 0 {W - 6} {H * 0.32} L{W} {H - 170} L{W - 8} {H - 4} Q{W - 8} {H} {W - 14} {H} H14 Q8 {H} 8 {H - 4} L0 {H - 170} Z",
                id=f"{dev}-case", fill="#eceded", stroke="#a9abad", stroke_width=1.5),
           path(f"M40 {H * 0.14} Q56 0 110 0 H{W - 110} Q{W - 56} 0 {W - 40} {H * 0.14} L{W - 44} {H * 0.24} Q{W - 46} {H * 0.32} {W - 80} {H * 0.32} H80 Q46 {H * 0.32} 44 {H * 0.24} Z", id=f"{dev}-window", fill="#3a3b3d", stroke="#17181a", stroke_width=1.5),
           path(f"M0 {H - 170} H{W}", stroke="#a9abad", stroke_width=1.5, fill="none"),
           rect(24, H - 104, W - 72, 100, rx=4, id=f"{dev}-port-panel", fill="#d3d4d5", stroke="#a9abad", stroke_width=1.5)]
    y = H - 14 * MM
    out.append(port(dev, "lan", (20.5 * MM - 27, y - 23, 54, 46), [rect(20.5 * MM - 27, y - 23, 54, 46, rx=2, fill="#8d9298"), *jack(20.5 * MM, y - 19, "up")]))
    x = 37.5 * MM
    out.append(port(dev, "usb-host", (x - 12, y - 26, 24, 52), [rect(x - 12, y - 26, 24, 52, rx=1.5, fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2.5), rect(x - 7, y - 22, 7, 44, fill="#e8eaed")]))
    x = 53.5 * MM
    out.append(port(dev, "usb", (x - 24, y - 22, 48, 44), [rect(x - 24, y - 22, 48, 44, rx=2, fill="#b4b8bd", stroke="#6b7076"),
                                                          poly([(x + a, y + b) for a, b in ((-11, -16), (11, -16), (17, -9), (17, 16), (-17, 16), (-17, -9))], fill="#0b0c0e"), rect(x - 10, y - 6, 20, 13, fill="#e8eaed")]))
    x = 77 * MM
    out.append(rect(x - 22, y - 22, 44, 44, rx=3, fill="#2a2c2f"))
    out.append(barrel(dev, "power", x, y, 14))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear}
