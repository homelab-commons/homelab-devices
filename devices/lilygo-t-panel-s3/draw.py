"""LILYGO T-Panel S3 (4 inch), 89 x 89 x 28.5 mm.

After LILYGO's product picture and pin map. The rear shows the open board;
of the small parts only the larger ones are drawn.
"""

from shapes import *

W = 89 * MM
K = W / 1322
ORANGE = "#f0823a"


def front(dev):
    k = W / 408
    defs = [gradient(f"{dev}-screen-fill", "#39424d", "#1b2027")]
    out = [rect(0, 0, W, W, rx=26, id=f"{dev}-case", fill="#2a2d2f", stroke="#0b0c0e", stroke_width=1.2), rect(9, 9, W - 18, W - 18, rx=19, fill="#08090a", stroke="#3a3d41"),
           rect(39 * k, 42 * k, 331 * k, 327 * k, id=f"{dev}-screen", fill=f"url(#{dev}-screen-fill)")]
    return View((-4, -4, W + 8, W + 8), defs, out)


def rear(dev):
    def X(px):
        return (px - 367) * K

    def Y(px):
        return (px - 363) * W / 1346

    def box(x, y, w, h, fill="#17181a", **kw):
        return rect(X(x), Y(y), w * K, h * K, fill=fill, **kw)

    ink = "#e8eaed"
    out = [rect(0, 0, W, W, rx=26, id=f"{dev}-case", fill="#17181a", stroke="#0b0c0e", stroke_width=1.2),
           box(400, 404, 1253, 1270, "#25272c", rx=6, id=f"{dev}-board", stroke="#0b0c0e")]
    out += [circle(X(a), Y(b), 5, fill="#0b0c0e", stroke="#4a4d52") for a in (437, 1612) for b in (437, 1635)]
    out.append(text(X(475), Y(465), "WIFI", 13, ink, "start", font_weight="bold") + text(X(712), Y(842), "LILYGO", 11, ink, font_weight="bold")
               + text(X(712), Y(895), "T-Panel", 7, ink) + text(X(1495), Y(1650), "7~24V", 11, ink, font_weight="bold"))
    # Antenna, isolated transceiver, chips, H2 module, card slot, screen cable.
    out += [box(677, 411, 216, 88, "#e3e1da"), path(f"M{n(X(765))} {n(Y(465))} V{n(Y(430))} H{n(X(850))} V{n(Y(450))}", fill="none", stroke="#17181a", stroke_width=3),
            box(973, 413, 382, 387, "#0e0f11", stroke="#3a3d41"), box(693, 645, 108, 108, "#0e0f11", stroke="#8d9298", stroke_width=0.8),
            box(953, 937, 110, 80, "#0e0f11", stroke="#8d9298", stroke_width=0.8), box(1108, 937, 97, 80, "#0e0f11", stroke="#8d9298", stroke_width=0.8),
            box(1285, 1107, 115, 85, "#0e0f11", stroke="#8d9298", stroke_width=0.8), box(487, 1053, 163, 197, "#c9c4b8", stroke="#8d9298"),
            box(1430, 864, 215, 228, "#c9ccd0", id=f"{dev}-tf-card", stroke="#8d9298"), box(823, 1307, 377, 91, "#ecebe6", stroke="#8d9298"),
            box(860, 1427, 307, 64, "#d89a34"), box(793, 1465, 483, 26, "#08090a"), circle(X(1384), Y(1536), 50 * K, fill="#c9ccd0", stroke="#6b7076")]
    for name, x in (("h2-boot", 571), ("s3-rst", 637), ("h2-rst", 708), ("s3-boot", 779)):
        out.append(el("g", box(x - 22, 1350, 44, 78, "#c9ccd0", rx=1) + circle(X(x), Y(1390), 4.2, fill="#ecebe6", stroke="#8d9298"), id=f"{dev}-button-{name}"))
    cx, cy = X(881), Y(536)
    out.append(port(dev, "antenna", (cx - 6, cy - 6, 12, 12), [rect(cx - 5.5, cy - 5.5, 11, 11, fill="#ecebe6"), circle(cx, cy, 4, fill=GOLD, stroke="#7d6427"), circle(cx, cy, 1.2, fill="#6b5420")]))

    def terminal(name, x, y, w, h, wires):
        x0, y0 = X(x), Y(y)
        out.append(port(dev, name, (x0, y0, w * K, h * K), [rect(x0, y0, w * K, h * K, rx=1, fill=ORANGE, stroke="#a8531c"),
                                                            *(rect(x0 + 6, Y(c) - 5, 21, 10, rx=2, fill="#c9ccd0", stroke="#5a5e64") + rect(x0 + 12, Y(c) - 5, 8, 10, fill="#6b7076") for c in wires)]))

    terminal("rs485", 1450, 540, 163, 251, (569, 632, 693, 757))
    for name, y in (("qwiic-uart", 1133), ("qwiic-i2c", 1283)):
        x0, y0, w, h = X(1564), Y(y), 69 * K, 95 * K
        out.append(port(dev, name, (x0, y0, w, h), [rect(x0, y0, w, h, rx=1, fill="#ecebe6", stroke="#8d9298"), rect(x0 + 6, y0 + 4, w - 9, h - 8, fill="#c9c4b8"),
                                                    *(rect(x0 + 3, y0 + 5 + i * 4.6, 8, 1.6, fill="#8d7440") for i in range(4))]))
    terminal("dc-in", 1456, 1429, 170, 141, (1469, 1533))
    x0, y0 = X(456), Y(1388)
    out.append(port(dev, "h2-io", (x0, y0, 50 * K, 155 * K), [rect(x0, y0, 50 * K, 155 * K, fill="#0b0c0e", stroke="#4a4d52", stroke_width=0.6),
                                                              *(rect(x0 + 2.5 + i * 6, y0 + 2.5 + j * 4.9, 2.4, 2.4, fill=GOLD) for i in range(2) for j in range(8))]))
    for name, x in (("h2-usb", 880), ("s3-usb", 1098)):
        out.append(usb_c(dev, name, X(x), Y(1606), 134 * K, 50 * K) + text(X(x) - 6, Y(1532), name.upper().replace("-", " "), 6, ink))
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front, "rear": rear}
