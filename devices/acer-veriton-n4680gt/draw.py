"""Acer Veriton N4680GT, 192 x 204 x 33.2 mm.

After the pictures in Acer's data sheet. The small symbols beside the ports are left out.
"""

from shapes import *

W, H = 192 * MM, 33.2 * MM
KY = H / 87


def usb(dev, name, x, y, w, h, colour):
    return port(dev, name, (x, y, w, h), [rect(x, y, w, h, rx=1.5, fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2), rect(x + 4, y + 3, w - 8, h * 0.45, fill=colour)])


def front(dev):
    k = W / 505

    def X(px):
        return (px - 22) * k

    def Y(px):
        return (px - 23) * KY

    defs = [gradient(f"{dev}-body", "#33353c", "#1f2026"), gradient(f"{dev}-strip", "#f1f1f4", "#cfd0d6")]
    out = [rect(X(p), Y(108), 17 * k, H - Y(108), fill="#0b0c0e") for p in (85, 446)]
    out.append(rect(0, 0, W, Y(108.5), rx=5, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.2))
    holes = "".join(circle(X(27 + i * 3.6 + (j % 2) * 1.8), Y(33.5 + j * 4 + (j // 2) * 4.6), 1.7, fill="#0b0c0e")
                    for j in range(6) for i in range(137) if j < 4 or i > 108)
    out.append(el("g", holes, id=f"{dev}-vents"))
    out.append(poly([(0, Y(57.5)), (X(407), Y(57.5)), (X(418), Y(69)), (0, Y(69))], fill=f"url(#{dev}-strip)"))
    out.append(poly([(X(402), Y(71)), (W, Y(71)), (W, Y(90)), (X(419), Y(90))], fill=f"url(#{dev}-strip)"))
    out.append(text(X(42), Y(96), "acer", 40, "#9a9ca2", "start", font_weight="bold", font_style="italic", textLength=65 * k))
    out.append(circle(X(129.5), Y(84), 2.2, id=f"{dev}-reset", fill="#0b0c0e"))
    out.append(audio(dev, "headphone", X(158.5), Y(82), 12))
    out.append(audio(dev, "headset", X(192.5), Y(82), 12))
    out.append(usb_c(dev, "usb-c", X(230), Y(82)))
    out.append(usb(dev, "usb-a-red", X(260), Y(75), 34 * k, 14 * KY, "#b3202c"))
    out.append(usb(dev, "usb-a-blue", X(310), Y(75), 34 * k, 14 * KY, "#2f6fd6"))
    px, py = X(427), Y(80)
    out.append(el("g", circle(px, py, 6, fill="none", stroke="#4a4d52", stroke_width=1.4) + rect(px - 2, py - 8, 4, 6, fill="#e6e6ea")
                  + rect(px - 0.7, py - 7.5, 1.4, 6.5, fill="#4a4d52"), id=f"{dev}-button-power"))
    out.append(rect(X(388.5), Y(80), 1.5, 9, id=f"{dev}-led-disk", fill="#4a4d52"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    k, ky = W / 477, H / 81

    def X(px):
        return (px - 37.5) * k

    def Y(px):
        return (px - 32.5) * ky

    ink = "#7f94ab"
    defs = [gradient(f"{dev}-body", "#2c2d33", "#232429")]
    out = [rect(0, 0, W, H, rx=5, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.5),
           rect(X(51), Y(35), 54 * k, 77 * ky, rx=2, fill="#1a1b1f", stroke="#0b0c0e"),
           rect(X(53), Y(48), 37 * k, 62 * ky, rx=2, fill="#25262b", stroke="#0b0c0e"), rect(X(55), Y(65), 20 * k, 3, fill="#0b0c0e"),
           rect(X(87), Y(39), 12 * k, 7 * ky, fill="#0b0c0e")]
    hexa = [(0, -5.6), (5, -2.8), (5, 2.8), (0, 5.6), (-5, 2.8), (-5, -2.8)]
    vents = "".join(poly([(X(109 + i * 7.7 + (j % 2) * 3.8) + a, Y(43.5 + j * 7.3) + b) for a, b in hexa], fill="#0b0c0e")
                    for j in range(4) for i in range(22))
    out.append(el("g", vents, id=f"{dev}-vents"))
    out += [screw(X(298), Y(46), 9), circle(X(347), Y(47), 7, fill="#1a1b1f", stroke="#0b0c0e"), circle(X(380), Y(47), 7, fill="#1a1b1f", stroke="#0b0c0e")]
    out.append(rect(X(322), Y(55), 84 * k, 36 * ky, rx=5, id=f"{dev}-cover", fill="#1e1f24", stroke="#0b0c0e") + rect(X(352), Y(73.5), 22 * k, 1.5, fill="#0b0c0e"))
    out.append(el("g", rect(X(475), Y(46), 18 * k, 8 * ky, rx=1, fill="#0b0c0e", stroke="#4a4d52"), id=f"{dev}-lock"))
    x, y, w, h = X(116), Y(82), 38 * k, 12.5 * ky
    out.append(port(dev, "hdmi", (x, y, w, h),
                    [poly([(x, y), (x + w, y), (x + w, y + 12), (x + w - 9, y + h), (x + 9, y + h), (x, y + 12)], fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2),
                     rect(x + 10, y + 7, w - 20, 3.4, fill="#6b7076"), text(X(135), Y(105), "HDMI", 10, ink)]))
    x, y, w, h = X(173), Y(82), 42 * k, 12.5 * ky
    out.append(port(dev, "dp", (x, y, w, h),
                    [poly([(x, y), (x + w, y), (x + w, y + h), (x + 9, y + h), (x, y + h - 8)], fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2),
                     rect(x + 10, y + 7, w - 20, 3.4, fill="#6b7076"), text(X(196), Y(105), "DP", 10, ink)]))
    for name, x, y, colour in (("usb-a-dp", 233, 81, "#2f6fd6"), ("usb-a-top", 281, 58, "#3a3d41"), ("usb-a-bottom", 281, 79.5, "#3a3d41")):
        out.append(usb(dev, name, X(x), Y(y), 33 * k, 13 * ky, colour))
    x, y, w, h = X(420), Y(45), 37 * k, 25 * ky
    out.append(port(dev, "lan", (x, y, w, h), [rect(x, y, w, h, fill="#b4b8bd", stroke="#0b0c0e"), *jack(x + w / 2, y + 1.5, "up"),
                                               rect(x + 1, y + 1, 9, 7, fill="#3f9a56"), rect(x + w - 10, y + 1, 9, 7, fill="#d5d8dc")]))
    out.append(usb(dev, "usb-a-lan", X(422), Y(81), 33 * k, 13 * ky, "#2f6fd6"))
    out.append(barrel(dev, "dc-in", X(479), Y(88), 13))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
