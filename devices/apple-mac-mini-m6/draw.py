"""Apple Mac mini (M6), 127 x 127 x 50 mm.

After the pictures in Apple's technical specifications. The front is the face:
the lid is plain except for Apple's logo, which is not drawn.
"""

from shapes import *


def rear(dev):
    k = 127 * MM / 1283

    def X(px):
        return (px - 7) * k

    def Y(px):
        return (px - 8) * k

    side = "".join(el("stop", offset=o, stop_color=c) for o, c in
                   (("0", "#d9dbde"), ("0.04", "#9b9ea3"), ("0.1", "#d5d7da"), ("0.9", "#d5d7da"), ("0.96", "#9b9ea3"), ("1", "#d9dbde")))
    defs = [el("linearGradient", side, id=f"{dev}-body")]
    out = [poly([(X(105), Y(446)), (X(1190), Y(446)), (X(1125), Y(505)), (X(1000), Y(514)), (X(300), Y(514)), (X(170), Y(505))], fill="#2a2d31"),
           path("".join(f"M{n(X(150 + i * 29))} {n(Y(456))} L{n(X(200 + i * 26))} {n(Y(502))} " for i in range(35)),
                stroke="#0b0c0e", stroke_width=5, fill="none"),
           rect(0, 0, 508, Y(448), rx=3, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#8d9298")]
    ink = "#4a4d52"
    out.append(text(X(324), Y(203), "~", 15, ink) + text(X(546), Y(200), "\u2039\u00b7\u00b7\u00b7\u203a", 11, ink)
               + text(X(739), Y(201), "HDMI", 9, ink))
    out.append(poly([(X(970), Y(178)), (X(966), Y(192)), (X(973), Y(192)), (X(969), Y(206)), (X(982), Y(188)), (X(975), Y(188)), (X(979), Y(178))], fill=ink))
    px, py = X(220), Y(226)
    out.append(port(dev, "power", "230 V AC", (px, py, 208 * k, 124 * k),
                    [rect(px, py, 208 * k, 124 * k, rx=62 * k, fill="#3a3d41", stroke="#17181a"),
                     rect(px + 6, py + 6, 208 * k - 12, 124 * k - 12, rx=18, fill="#0b0c0e"),
                     circle(X(282), Y(288), 7, fill="#8d9298"), circle(X(368), Y(288), 7, fill="#8d9298")]))
    lan = (X(483), Y(233), 127 * k, 108 * k)
    out.append(port(dev, "lan", "2.5G", lan, [rect(*lan, rx=3, fill="#17181a"), *jack(X(546.5), Y(237), "up")]))
    hx, hy = X(665), Y(261)
    out.append(port(dev, "hdmi", "HDMI", (hx, hy, 149 * k, 52 * k),
                    [poly([(hx, hy), (hx + 59, hy), (hx + 59, hy + 12), (hx + 48, hy + 20), (hx + 11, hy + 20), (hx, hy + 12)], fill="#0b0c0e"),
                     rect(hx + 10, hy + 9, 39, 3, fill="#5a5e64")]))
    for i, x in enumerate((873, 960, 1048), 1):
        ux, uy = X(x), Y(244)
        out.append(port(dev, f"tb{i}", "Thunderbolt 4", (ux, uy, 29 * k, 87 * k),
                        [rect(ux, uy, 29 * k, 87 * k, rx=5.7, fill="#0b0c0e", stroke="#5a5e64"), rect(ux + 4.5, uy + 8, 2.6, 18, fill="#8d9298")]))
    return View((-4, -4, 516, 209), defs, out)


def front(dev):
    k = 127 * MM / 896

    def X(px):
        return (px - 8) * k

    def Y(px):
        return (px - 62) * k

    side = "".join(el("stop", offset=o, stop_color=c) for o, c in
                   (("0", "#d9dbde"), ("0.04", "#9b9ea3"), ("0.1", "#d5d7da"), ("0.9", "#d5d7da"), ("0.96", "#9b9ea3"), ("1", "#d9dbde")))
    defs = [el("linearGradient", side, id=f"{dev}-body")]
    h = Y(369)
    out = [poly([(X(74), h - 1), (X(838), h - 1), (X(790), Y(410)), (X(700), Y(415)), (X(212), Y(415)), (X(122), Y(410))], fill="#2a2d31"),
           path("".join(f"M{n(X(100 + i * 18.3))} {n(Y(374))} L{n(X(136 + i * 16.6))} {n(Y(406))} " for i in range(40)),
                stroke="#0b0c0e", stroke_width=5, fill="none"),
           rect(0, 0, 508, h, rx=3, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#8d9298")]
    for name, x in (("usb-c-left", 195), ("usb-c-right", 300)):
        out.append(usb_c(dev, name, "10G USB-C", X(x), Y(257), 34, 11, upright=True))
    out.append(led(X(628), Y(257), "#ffffff", f"{dev}-led", 3.5))
    out.append(audio(dev, "audio", X(712), Y(257)))
    return View((-4, -4, 516, 209), defs, out)


VIEWS = {"front": front, "rear": rear}
