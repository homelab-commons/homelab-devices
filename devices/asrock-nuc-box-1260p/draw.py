"""ASRock Industrial NUC BOX-1260P, 117.5 x 47.9 mm.

After ServeTheHome's photos of the front and the rear ports.
"""

from shapes import *


def rear(dev):
    k = 117.5 * MM / 910
    w, h = 910 * k, 370 * k

    def X(px):
        return (px - 262) * k

    def Y(px):
        return (px - 285) * k

    defs = [gradient(f"{dev}-body", "#26282d", "#141518")]
    out = [rect(X(325), h - 3, 105 * k, 14 * k, rx=3, fill="#0b0c0e"), rect(X(1005), h - 3, 105 * k, 14 * k, rx=3, fill="#0b0c0e"),
           rect(0, 0, w, h, rx=16, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.5),
           rect(14, 5, w - 28, 3, rx=1.5, fill="#6b7076"),
           path(f"M1 {n(Y(335))} H{n(w - 1)} M1 {n(Y(612))} H{n(w - 1)}", stroke="#3d4046", stroke_width=1.5)]
    out.append(el("g", "".join(rect(X(400 + i * 49), Y(352), 36 * k, 46 * k, rx=3, fill="#060708", stroke="#4a4d52") for i in range(13)),
                  id=f"{dev}-vents"))
    out.append(rect(X(1046), Y(366), 60 * k, 30 * k, rx=7, fill="#8a857c", stroke="#4a4d52", id=f"{dev}-kensington"))
    out.append(barrel(dev, "dc", "19 V DC", X(413), Y(500), 14))
    out.append(text(X(541), Y(461), "USB", 8.5))
    out.append(usb_a(dev, "usb1", "10G USB-A", X(490), Y(468), 105 * k, 48 * k))
    out.append(usb_a(dev, "usb2", "10G USB-A", X(490), Y(535), 105 * k, 46 * k))
    hx, hy = X(648), Y(466)
    out.append(text(X(708), Y(461), "HDMI", 8.5, font_weight="bold"))
    out.append(port(dev, "hdmi", "HDMI", (hx, hy, 60, 23),
                    [poly([(hx, hy + 23), (hx, hy + 9), (hx + 10, hy), (hx + 50, hy), (hx + 60, hy + 9), (hx + 60, hy + 23)],
                          fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2), rect(hx + 12, hy + 9, 36, 5, fill="#5a5e64")]))
    dx, dy = X(640), Y(561)
    out.append(text(X(706), Y(554), "DP", 8.5))
    out.append(port(dev, "dp", "DisplayPort", (dx, dy, 68, 21),
                    [poly([(dx, dy), (dx + 68, dy), (dx + 68, dy + 13), (dx + 60, dy + 21), (dx, dy + 21)],
                          fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2), rect(dx + 9, dy + 6, 48, 5, fill="#5a5e64")]))
    # The photo shows two equal 2.5G jacks without numbers: left and right.
    for name, x in (("lan-left", 855), ("lan-right", 980)):
        cx, top = X(x), Y(476)
        shell = (cx - 29, top, 58, 86 * k)
        out.append(port(dev, name, "2.5G", shell, [rect(*shell, fill="#b4b8bd", stroke="#0b0c0e"),
                                                   *jack(cx, top + 3.5, "down", ("#e8eaed", "#c6d42c"))]))
        out.append(rect(cx - 7, Y(455), 14, 3, fill="#e8eaed") + rect(cx - 2, Y(449), 4, 6, fill="#e8eaed"))
    return View((-4, -4, w + 8, h + 14), defs, out)


def front(dev):
    k = 470 / 510
    w, h = 470, 191.6

    def X(px):
        return (px - 150) * k

    def Y(px):
        return (px - 178) * k

    defs = [gradient(f"{dev}-body", "#26282d", "#141518")]
    out = [rect(X(182), h - 3, 60 * k, 13, rx=4, fill="#0b0c0e"), rect(X(566), h - 3, 60 * k, 13, rx=4, fill="#0b0c0e"),
           rect(0, 0, w, h, rx=18, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.5),
           rect(14, 5, w - 28, 3, rx=1.5, fill="#6b7076"),
           path(f"M1 {n(Y(206))} H{n(w - 1)} M1 {n(Y(361))} H{n(w - 1)}", stroke="#3d4046", stroke_width=1.5),
           rect(X(187), Y(212), 437 * k, 146 * k, rx=11, fill="#1a1b1f", stroke="#4a4d52", id=f"{dev}-panel")]
    # Headset symbol: a band with two ear pads.
    hx, hy = X(234), Y(269)
    out.append(path(f"M{n(hx - 4)} {n(hy + 3)} V{n(hy)} A4 4 0 0 1 {n(hx + 4)} {n(hy)} V{n(hy + 3)}", fill="none", stroke="#e8eaed", stroke_width=1.5))
    out.append(audio(dev, "audio", X(234), Y(290), 11))
    for name, x in (("usb-c-left", 289), ("usb-c-right", 523)):
        out.append(text(X(x), Y(278), "USB/DP", 8.5) + usb_c(dev, name, "USB-C, DisplayPort", X(x), Y(291)))
    out.append(text(X(359), Y(272), "USB", 8.5) + usb_a(dev, "usb-a", "10G USB-A", X(362) - 27, Y(278), 54, 25))
    return View((-4, -4, w + 8, h + 18), defs, out)


VIEWS = {"front": front, "rear": rear}
