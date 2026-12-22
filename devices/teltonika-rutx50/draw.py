"""Teltonika RUTX50, 132 x 44.2 mm.

Follows the front and back drawings of Teltonika's quick start guide.
"""

from shapes import *


def case(dev, w, h):
    defs = [gradient(f"{dev}-body", "#34373b", "#222427")]
    pts = [(9, 0), (w - 9, 0), (w - 3, 8), (w, 30), (w, h - 30), (w - 3, h - 8), (w - 9, h), (9, h),
           (3, h - 8), (0, h - 30), (0, 30), (3, 8)]
    out = [poly(pts, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#101113", stroke_width=1.5, stroke_linejoin="round")]
    out.append(el("g", "".join(screw(x, y, 9) for x in (18, w - 18) for y in (18, h - 18)), id=f"{dev}-screws"))
    return defs, out


def front(dev):
    k = 132 * MM / 711
    w, h = 528, 239 * k

    def X(px):
        return (px - 207) * k

    def Y(px):
        return (px - 81) * k

    defs, out = case(dev, w, h)
    leds = [text(X(341), Y(128), "WAN", 8.5, font_weight="bold")]
    for name, x in (("SIM1", 271), ("SIM2", 317), ("WiFi", 365), ("ETH", 411)):
        leds.append(led(X(x), Y(140), "#6b7076", f"{dev}-led-wan-{name.lower()}") + text(X(x), Y(160), name))
    for name, x in (("3G", 488), ("4G", 513), ("5G", 538)):
        leds.append(led(X(x), Y(139), "#6b7076", f"{dev}-led-{name.lower()}") + text(X(x), Y(130), name))
    for i, x in enumerate((732, 756, 781)):
        bar = 4 + i * 4
        leds.append(led(X(x), Y(139), "#6b7076", f"{dev}-led-signal{i + 1}")
                    + rect(X(x) - 2.5, Y(130) - bar, 5, bar, fill="#e8eaed"))
    leds.append(text(X(395), Y(260), "WiFi", 8.5))
    for name, x in (("2.4", 383), ("5", 406)):
        leds.append(led(X(x), Y(274), "#6b7076", f"{dev}-led-wifi-{name.replace('.', '')}") + text(X(x), Y(294), name))
    leds.append(led(X(268), Y(274), "#5dd46a", f"{dev}-led-power") + text(X(268), Y(294), "PWR"))
    out.append(el("g", "".join(leds), id=f"{dev}-leds"))
    for i, (a, b) in enumerate(((457, 569), (699, 811)), 1):
        out.append(el("g", rect(X(a), Y(147), (b - a) * k, 24 * k, rx=1.5, fill="#17181a", stroke="#5a5e64")
                      + text(X((a + b) / 2), Y(164), "SIM", 7, "#9aa0a6")
                      + circle(X(b + 16), Y(159), 3.2, fill="#0b0c0e", stroke="#5a5e64")
                      + text(X((a + b) / 2), Y(185), f"SIM{i}", 8.5), id=f"{dev}-sim{i}"))
    out.append(el("g", rect(X(318), Y(189), 4, 45 * k, rx=2, fill="#0b0c0e", stroke="#5a5e64", stroke_width=0.6), id=f"{dev}-sim-needle"))
    out.append(el("g", rect(X(313), Y(249), 11, 5, rx=2.5, fill="#0b0c0e", stroke="#5a5e64", stroke_width=0.6)
                  + text(X(320), Y(294), "RESET"), id=f"{dev}-reset"))
    px, py = X(247), Y(222)
    socket = [rect(X(257), Y(200), 22 * k, 23 * k, fill="#17181a", stroke="#5a5e64"),
              rect(px, py, 42 * k, 39 * k, rx=1.5, fill="#17181a", stroke="#5a5e64")]
    for dx in (4, 18):
        for dy in (3, 16):
            socket.append(rect(px + dx, py + dy, 10, 10, rx=1, fill="#0b0c0e", stroke="#5a5e64", stroke_width=0.6)
                          + circle(px + dx + 5, py + dy + 5, 1.6, fill=GOLD))
    out.append(port(dev, "power", "9-50 V DC", (px - 2, Y(200) - 2, 42 * k + 4, 61 * k + 4), socket))
    for name, x in (("lan1", 482), ("lan2", 568), ("lan3", 654), ("lan4", 740), ("wan", 838)):
        cx, top = X(x), Y(190)
        shell = (cx - 30, top, 60, 76 * k)
        out.append(port(dev, name, "1G", shell,
                        [rect(*shell, fill="#aeb3b9", stroke="#101113"),
                         *jack(cx, top + 11, "up", ("#e0a43a", "#5dd46a")), text(cx, Y(294), name.upper(), 9)],
                        label=name.upper()))
    return View((-4, -4, w + 8, h + 8), defs, out)


def rear(dev):
    k = 132 * MM / 695
    w, h = 528, 233 * k

    def X(px):
        return (px - 191) * k

    def Y(px):
        return (px - 88) * k

    defs, out = case(dev, w, h)

    def sma(name, x, y, label, ly, kind):
        cx, cy = X(x), Y(y)
        return port(dev, name, kind, (cx - 16, cy - 16, 32, 32),
                    [circle(cx, cy, 14, fill=GOLD, stroke="#7d6427"), circle(cx, cy, 9, fill="#b8923d", stroke="#7d6427"),
                     circle(cx, cy, 5.5, fill="#f0ead9"), circle(cx, cy, 1.6, fill="#6b5420"),
                     text(cx, Y(ly), label, 8.5)])

    for name, x, label in (("mobile1", 266, "MOBILE"), ("mobile2", 403, "MOBILE"), ("gps", 541, "GPS"),
                           ("mobile3", 678, "MOBILE"), ("mobile4", 816, "MOBILE")):
        out.append(sma(name, x, 146, label, 185, "SMA"))
    out.append(sma("wifi1", 335, 265, "WiFi", 304, "RP-SMA"))
    out.append(sma("wifi2", 610, 265, "WiFi", 304, "RP-SMA"))
    gx, gy = X(264), Y(250)
    ground = "".join(f"M{n(gx - a)} {n(gy + b)} H{n(gx + a)} " for a, b in ((11, 32), (7, 36), (3, 40)))
    out.append(el("g", circle(gx, gy, 11, fill="#a9aeb4", stroke="#1b1d20")
                  + path(f"M{n(gx - 5)} {n(gy)} H{n(gx + 5)} M{n(gx)} {n(gy - 5)} V{n(gy + 5)}", stroke="#2a2d31", stroke_width=2.5)
                  + path(f"M{n(gx)} {n(gy + 22)} V{n(gy + 32)} " + ground, stroke="#e8eaed", stroke_width=1.5, fill="none"),
                  id=f"{dev}-ground"))
    ux, uy, uw, uh = X(712), Y(232), 70 * k, 31 * k
    out.append(port(dev, "usb", "USB 2.0 Type-A", (ux, uy, uw, uh),
                    [rect(ux, uy, uw, uh, rx=2, fill="#c3c7cc", stroke="#101113"),
                     rect(ux + 3, uy + 3, uw - 6, uh - 6, fill="#0b0c0e"),
                     rect(ux + 7, uy + 4, uw - 14, 7, fill="#e8eaed"), text(X(747), Y(285), "USB", 8.5)]))
    return View((-4, -4, w + 8, h + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
