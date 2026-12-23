"""Elgato Key Light Mini, 147 x 17 x 100 mm.

After the drawings in Elgato's quick start guide.
"""

from shapes import *

W, D, H = 147 * MM, 17 * MM, 100 * MM
BODY, EDGE, INK = "#2b2d30", "#141517", "#c9ccd1"


def front(dev):
    k, ky = W / 399, H / 265

    def box(a, b, c, d, r, **kw):
        return rect((a - 776) * k, (b - 122) * ky, (c - a) * k, (d - b) * ky, rx=r * k, **kw)

    out = [box(776, 122, 1175, 387, 29, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           box(787, 134, 1163, 375, 18, fill="#1c1d20", stroke="#4a4d52", stroke_width=1.5),
           box(793, 139, 1158, 370, 13, fill="#3a3d41"),
           box(807, 150, 1144, 359, 8, id=f"{dev}-diffuser", fill="#f2f1ec", stroke="#9a9d9f", stroke_width=1)]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    kx, ky = D / 46, H / 268

    def X(px):
        return (px - 322) * kx

    def Y(px):
        return (px - 124) * ky

    case = [(327, 125), (366, 124), (368, 128), (368, 389), (366, 392), (327, 391), (322, 382), (322, 134)]
    out = [poly([(X(a), Y(b)) for a, b in case], id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           rect(X(327) - 0.5, Y(126), 1, 264 * ky, fill="#4a4d52"),
           text(X(337), Y(163), "Reset", 5.5, INK),
           circle(X(355), Y(160), 3.2, id=f"{dev}-button-reset", fill="#0b0c0e", stroke="#6b7076"),
           rect(X(347), Y(184), 16 * kx, 44 * ky, rx=8 * kx, fill="#141517", stroke="#55595f")]
    wheel = rect(X(351), Y(188), 8 * kx, 36 * ky, rx=2, fill="#3a3d41")
    wheel += "".join(rect(X(351), Y(191 + i * 4), 8 * kx, 1, fill="#0b0c0e") for i in range(9))
    out.append(el("g", wheel, id=f"{dev}-jog-wheel"))
    out.append(circle(X(355.5), Y(257.5), 9, id=f"{dev}-button-power", fill="#3a3d41", stroke="#0b0c0e", stroke_width=1.5))
    out += [text(X(336), Y(193), "+", 12, INK), text(X(336), Y(227), "−", 12, INK),
            circle(X(335.5), Y(258), 3.5, fill="none", stroke=INK, stroke_width=1),
            rect(X(335.5) - 0.7, Y(258) - 6, 1.4, 6, fill=INK)]
    out += [text(X(331), Y(y), s, 5.5, INK, "start") for y, s in ((333, "5 V"), (340, "2.4 A"), (347, "Min."))]
    out.append(usb_c(dev, "usb-c", X(354.5), Y(337.5), h=15, upright=True))
    return View((-4, -4, D + 8, H + 8), [], out)


def rear(dev):
    k = W / 398

    def X(px):
        return (px - 145) * k

    def Y(px):
        return (px - 428) * k

    out = [rect(0, 0, W, H, rx=28 * k, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           text(W / 2, H / 2 + 6, "elgato", 22, "#77797d", font_weight="bold")]
    leds = ""
    for name, a, b, dots in (("wifi", 468, 497, [475]), ("battery", 557, 647, [564, 578, 592, 606, 620])):
        out.append(rect(X(160), Y(a), 15 * k, (b - a) * k, rx=7 * k, fill="#1c1d20", stroke="#4a4d52"))
        leds += "".join(led(X(167.5), Y(y), "#e8eaed", f"{dev}-led-{name}-{i + 1}", 1.8) for i, y in enumerate(dots))
    out.append(el("g", leds, id=f"{dev}-leds"))
    out += [rect(X(165), Y(631), 5 * k, 9 * k, fill="none", stroke=INK, stroke_width=0.8),
            text(X(167.5), Y(493), "≈", 8, INK)]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right, "rear": rear}
