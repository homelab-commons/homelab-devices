"""Espressif ESP32-DevKitC V4, 27.94 x 54.3 mm with the antenna.

After the maker's dimension drawing.
"""

from shapes import *

W, L, OVER = 27.94 * MM, 48.26 * MM, 6.04 * MM
K = W / 348
LEFT = "3V3 EN VP VN 34 35 32 33 25 26 27 14 12 GND 13 D2 D3 CMD 5V".split()
RIGHT = "GND 23 22 TX RX 21 GND 19 18 5 17 16 4 0 2 15 D1 D0 CLK".split()
INK = "#e8eaed"


def X(px):
    return (px - 475) * K


def Y(px):
    return (px - 153) * K


def box(x0, y0, x1, y1, **kw):
    return rect(X(x0), Y(y0), (x1 - x0) * K, (y1 - y0) * K, **kw)


def header(dev, name, x):
    pins = [rect(x - 4.6, Y(245) + i * 2.54 * MM - 4.6, 9.2, 9.2, rx=1, fill="#17181a")
            + rect(x - 1.3, Y(245) + i * 2.54 * MM - 1.3, 2.6, 2.6, fill=GOLD) for i in range(19)]
    return port(dev, name, (x - 5, Y(245) - 5, 10, 18 * 2.54 * MM + 10), pins)


def top(dev):
    out = [rect(0, OVER, W, L, rx=5, id=f"{dev}-board", fill="#1d1f22", stroke="#0b0c0e", stroke_width=1),
           box(537, 153, 761, 471, fill="#2b2f35", stroke="#0b0c0e", stroke_width=0.8),
           path(f"M{n(X(548))} {n(Y(222))} V{n(Y(166))} h16 v14 h9 v-14 h9 v14 h9 v-14 h9 v14 h9 v-14 h7", fill="none", stroke=GOLD, stroke_width=1.8),
           box(547, 232, 751, 462, rx=2, id=f"{dev}-module", fill="#c4c8cc", stroke="#8d9298"),
           text(X(649), Y(350), "ESP32-WROOM-32", 6, "#55585d"),
           box(596, 552, 705, 630, fill="#0b0c0e", stroke="#55585d", stroke_width=0.5),
           box(616, 645, 682, 710, fill="#0b0c0e", stroke="#55585d", stroke_width=0.5)]
    for x, label in ((549, "EN"), (748, "Boot")):
        out.append(el("g", box(x - 19, 756, x + 19, 807, rx=1, fill="#aeb3b8") + circle(X(x), Y(781), 3.4, fill="#17181a"), id=f"{dev}-button-{label.lower()}")
                   + text(X(x), Y(733), label, 4.6, INK))
    for labels, x, turn in ((LEFT, 511, 90), (RIGHT, 785, -90)):
        for i, s in enumerate(labels):
            y = Y(245) + i * 2.54 * MM
            out.append(text(X(x), y, s, 3.8, INK, transform=f"rotate({turn} {n(X(x))} {n(y)})", dominant_baseline="central"))
    x, y, w, h = X(605), Y(755), 88 * K, 86 * K
    out += [header(dev, "header-left", X(490)), header(dev, "header-right", X(806)),
            port(dev, "usb", (x, y, w, h), [rect(x, y, w, h - 3, rx=1.5, fill="#b9bdc2", stroke="#6b7076"),
                                            rect(x - 1.5, y + h - 4, w + 3, 4, rx=1, fill="#aeb3b8", stroke="#6b7076", stroke_width=0.6)])]
    return View((-4, -4, W + 8, L + OVER + 12), [], out)


VIEWS = {"top": top}
