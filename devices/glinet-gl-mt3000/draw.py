"""GL.iNet Beryl AX (GL-MT3000), 120 x 83 x 34 mm with the antennas at the sides.

After ServeTheHome's straight photos. The case alone is about 107 mm wide.
"""

from shapes import *

W, H, UP = 120 * MM, 34 * MM, 162  # UP = antennas above the case
K = 107 * MM / 742  # rear photo
KY = H / 255


def X(px):
    return W / 2 + (px - 596) * K


def Y(px):
    return UP + (px - 357) * KY


def body(dev):
    """Antennas, feet and the rounded case."""
    a, b, h = X(225), X(967), Y(601)
    defs = [gradient(f"{dev}-body", "#eceef0", "#c3c8cc")]
    out = [rect(x, 0, 27, UP + 118, rx=9, id=f"{dev}-antenna-{side}", fill="#dfe2e5", stroke="#8d9298", stroke_width=1)
           for side, x in (("left", 0), ("right", W - 27))]
    out += [rect(X(px), Y(596), 50 * K, UP + H - Y(596), rx=2, fill="#9a9fa4") for px in (300, 842)]
    out.append(path(f"M{n(X(350))} {UP} H{n(X(842))} C{n(X(915))} {UP} {n(b)} {n(Y(430))} {n(b)} {n(Y(490))} C{n(b)} {n(Y(560))} {n(X(930))} {n(h)} {n(X(860))} {n(h)} "
                    f"H{n(X(332))} C{n(X(262))} {n(h)} {n(a)} {n(Y(560))} {n(a)} {n(Y(490))} C{n(a)} {n(Y(430))} {n(X(277))} {UP} {n(X(350))} {UP} Z",
                    id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#8d9298", stroke_width=1.2))
    out.append(rect(a, Y(498), b - a, 1, fill="#8d9298"))
    return defs, out


def front(dev):
    defs, out = body(dev)
    out.append(rect(W / 2 - 25, Y(498), 50, 4.5, rx=2, id=f"{dev}-led", fill="#4a4d52"))
    return View((-4, -4, W + 8, UP + H + 8), defs, out)


def rear(dev):
    defs, out = body(dev)
    ink = "#8d9298"
    out.append(rect(X(275), Y(418), 640 * K, 158 * KY, rx=43, fill="#d3d7da", stroke="#7a7e83", stroke_width=1.2))
    out.append(usb_c(dev, "power", X(395), Y(471)) + text(X(392), Y(446), "5V 3A", 9, ink))
    for name, x, cx, label in (("wan", 490, 546, "2.5G WAN"), ("lan", 601.5, 656, "LAN")):
        x0, y0, w, h = X(x), Y(461), 111 * K, 88 * KY
        out.append(port(dev, name, (x0, y0, w, h), [rect(x0, y0, w, h, fill="#eef0f1", stroke="#4a4d52", stroke_width=1), *jack(X(cx), y0 + 3.5, "down"),
                                                    text(X(cx), Y(446), label, 9, ink)]))
    x0, y0, w, h = X(778), Y(465), 41 * K, 92 * K
    out.append(port(dev, "usb-a", (x0, y0, w, h), [rect(x0, y0, w, h, rx=1.5, fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2.2), rect(x0 + 4, y0 + 4, 9, h - 8, fill="#2f6fd6"),
                                                   text(X(796), Y(446), "USB3.0", 9, ink)]))
    return View((-4, -4, W + 8, UP + H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
