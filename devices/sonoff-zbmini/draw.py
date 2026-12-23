"""SONOFF ZBMINI, 42.6 x 42.6 x 20 mm.

After the wiring drawing in the manual and the picture at zigbee2mqtt.
"""

from shapes import *

W = 42.6 * MM
K = W / 358
INK = "#55585d"


def X(px):
    return (px - 660) * K


def Y(px):
    return (px - 1167) * K


def terminal(dev, name, px, fill):
    x, y = X(px), Y(1501)
    return port(dev, name, (x - 9.5, y - 11, 19, 22),
                [rect(x - 9.5, y - 11, 19, 22, rx=1, fill=fill),
                 circle(x, y, 7.6, fill="#aeb3b8", stroke="#17181a", stroke_width=1.5),
                 path(f"M{n(x - 4.5)} {n(y + 4.5)} L{n(x + 4.5)} {n(y - 4.5)}", stroke="#17181a", stroke_width=2)])


def front(dev):
    out = [rect(0, 0, W, W, rx=10, id=f"{dev}-case", fill="#f4f5f4", stroke="#b9bcbf", stroke_width=1.5),
           text(X(807), Y(1310), "SONOFF", 17, INK, font_weight="bold"),
           path(f"M{n(X(956))} {n(Y(1256))} V{n(Y(1286))} A{n(22 * K)} {n(22 * K)} 0 1 0 {n(X(973))} {n(Y(1286))} V{n(Y(1256))}",
                id=f"{dev}-button", fill="none", stroke="#b9bcbf", stroke_width=2.5, stroke_linecap="round")]
    for px, label in zip((734, 776, 818, 860, 902, 944), ("N In", "N In", "L In", "L Out", "S1", "S2")):
        out.append(text(X(px), Y(1451), label, 6.5, INK))
        out.append(poly([(X(px) - 2, Y(1459)), (X(px) + 2, Y(1459)), (X(px), Y(1468))], fill=INK))
    for name, px in (("n-in-left", 734), ("n-in-right", 776), ("l-in", 818), ("l-out", 860)):
        out.append(terminal(dev, name, px, "#2b2d30"))
    out += [terminal(dev, name, px, "#c4c7ca") for name, px in (("s1", 902), ("s2", 944))]
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front}
