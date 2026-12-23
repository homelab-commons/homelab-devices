"""AVM FRITZ!Box 7412, 113 x 150 mm.

After the pictures in AVM's manual. They show the 1&1 version; its logo is left out.
"""

from shapes import *

W, H = 113 * MM, 150 * MM


def front(dev):
    kx, ky = W / 921, H / 1230

    def X(px):
        return (px - 60) * kx

    def Y(px):
        return (px - 69) * ky

    defs = [gradient(f"{dev}-body", "#3c3838", "#231f20"), gradient(f"{dev}-strip", "#393535", "#1f1c1c")]
    out = [rect(0, 0, W, H, rx=17, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1.5),
           path(f"M5 60 V17 Q5 5 17 5 H{W - 17} Q{W - 5} 5 {W - 5} 17 V60", fill="none", stroke="#8d8a8b", stroke_width=2.5),
           text(X(167), Y(211), "FRITZ!Box", 28, "#fff", "start", font_weight="bold"),
           rect(X(622), Y(169), 219 * kx, 1029 * ky, rx=7, fill=f"url(#{dev}-strip)", stroke="#8d8a8b", stroke_width=1.2)]
    leds = ""
    for name, y in (("Info", 282), ("Fon", 383), ("WLAN", 484), ("DECT", 585), ("Power / DSL", 686)):
        leds += rect(X(692), Y(y) - 4, 80 * kx, 8, rx=1.5, id=f"{dev}-led-{name.split()[0].lower()}", fill="#a9d62f", stroke="#0b0c0e", stroke_width=0.8)
        leds += text(X(731), Y(y + 35), name, 12, "#fff")
    out.append(el("g", leds, id=f"{dev}-leds"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    kx, ky = W / 926, H / 1222

    def X(px):
        return (px - 54) * kx

    def Y(px):
        return (px - 52) * ky

    def shape(*pairs, **kw):
        return poly([(X(a), Y(b)) for a, b in pairs], stroke_linejoin="round", **kw)

    defs = [gradient(f"{dev}-body", "#3a3637", "#2a2627")]
    out = [shape((120, 1200), (120, 1262), (195, 1262), (232, 1200), fill="#1d1a1b", stroke="#0b0c0e"),
           shape((800, 1200), (838, 1262), (906, 1262), (906, 1200), fill="#1d1a1b", stroke="#0b0c0e"),
           path(f"M{n(X(54))} {n(Y(105))} Q{n(X(54))} 0 {n(X(110))} 0 H{n(X(925))} Q{n(X(980))} 0 {n(X(980))} {n(Y(105))} "
                f"L{n(X(948))} {n(Y(1180))} Q{n(X(946))} {n(Y(1220))} {n(X(900))} {n(Y(1220))} H{n(X(134))} Q{n(X(90))} {n(Y(1220))} {n(X(86))} {n(Y(1180))} Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.5),
           shape((66, 85), (965, 85), (918, 325), (118, 325), fill="#332f30", stroke="#1d1a1b")]
    vents = "".join(rect(X(a), Y(y) - 3.5, w * kx, 7, rx=1.5, fill="#141213")
                    for y in (108, 145, 182, 219, 256, 292) for a, w in ((216, 106), (340, 106), (464, 106), (588, 106), (712, 104)))
    out.append(el("g", vents, id=f"{dev}-vents"))
    mounts = "".join(rect(X(cx - 41), Y(100), 82 * kx, 130 * ky, rx=4, fill="#2a2627", stroke="#1d1a1b")
                     + rect(X(cx - 14), Y(106), 28 * kx, 80 * ky, rx=3, fill="#141213")
                     + rect(X(cx - 29), Y(160), 58 * kx, 52 * ky, rx=7, fill="#141213")
                     for cx in (161, 873))
    out.append(el("g", mounts, id=f"{dev}-wall-mount"))
    for name, y in (("DECT", 593), ("WPS", 722)):
        out.append(el("g", rect(X(114), Y(y), 168 * kx, 110 * ky, rx=4, fill="#2a2627", stroke="#0b0c0e", stroke_width=2)
                      + text(X(182), Y(y + 66), name, 13, "#8d8a8b"), id=f"{dev}-button-{name.lower()}"))
    out.append(el("g", rect(X(308), Y(600), 505 * kx, 226 * ky, rx=7, fill="#fff", stroke="#141213", stroke_width=1.5)
                  + rect(X(310), Y(602), 501 * kx, 60 * ky, rx=6, fill="#141213")
                  + text(X(323), Y(642), "FRITZ!Box 7412", 14, "#fff", "start")
                  + text(X(323), Y(810), "12V 1A", 8, "#231f20", "start"), id=f"{dev}-label"))
    # The recess with the port panel.
    out.append(rect(X(134), Y(858), 770 * kx, 362 * ky, rx=14, fill="#1d1a1b", stroke="#0b0c0e"))
    out.append(rect(X(222), Y(965), 590 * kx, 200 * ky, fill="#474344", stroke="#0b0c0e"))
    ribs = "".join(rect(X(262 + i * 43), Y(1172), 28 * kx, 45 * ky, rx=5, fill="#332f30") for i in range(13))
    out.append(el("g", ribs, id=f"{dev}-ribs"))
    ink = "#aeabac"

    # The TAE socket opens upwards; its contacts show from behind.
    tx, ty, tw, th = X(570), Y(966), 208 * kx, 62 * ky
    contacts = "".join(rect(X(594 + i * 31), Y(976), 20 * kx, 36 * ky, rx=1.5, fill="#0f1011") + rect(X(614 + i * 31), Y(985), 11 * kx, 18 * ky, fill="#7a6a45")
                       for i in range(3)) + rect(X(686), Y(976), 25 * kx, 36 * ky, rx=1.5, fill="#0f1011") + rect(X(711), Y(970), 36 * kx, 50 * ky, rx=2, fill="#0b0c0e")
    tae = port(dev, "fon-tae", (tx, ty, tw, th), [rect(tx, ty, tw, th, rx=4, fill="#3a3637", stroke="#231f20"), contacts])
    y, h = Y(1058), 91 * ky
    for name, a, b, fill, cx in (("dsl", 267, 391, "#eceef1", 330), ("lan", 413, 537, "#f5d21f", 476)):
        x, w = X(a), (b - a) * kx
        out.append(port(dev, name, (x, y, w, h), [rect(x, y, w, h, fill=fill, stroke="#141213"), text(X(cx), Y(1050), name.upper(), 12, ink), *jack(X(cx), y + 4, "down")]))
    x, w = X(560), 113 * kx
    slot = poly([(X(616) + a, y + 5 + b) for a, b in ((-20, 0), (20, 0), (20, 22), (11, 22), (11, 34), (-11, 34), (-11, 22), (-20, 22))], fill="#0b0c0e", stroke="#000", stroke_width=0.6)
    pins = "".join(rect(X(616) - 9.2 + i * 5.6, y + 6, 1.7, 9, fill=GOLD) for i in range(4))
    out.append(port(dev, "fon", (x, y, w, h), [rect(x, y, w, h, fill="#2a2627", stroke="#141213"), text(X(616), Y(1050), "FON", 12, ink), slot, pins]))
    out.append(tae)
    px, py = X(730), Y(1112)
    out.append(port(dev, "power", (px - 19, py - 19, 38, 38),
                    [rect(px - 18, py - 18, 36, 36, rx=2, fill="#332f30", stroke="#141213"), text(px, Y(1064), "Power", 9.5, ink),
                     circle(px, py, 12, fill="#0b0c0e", stroke="#6b7076"), circle(px, py, 3, fill="#c9ccd1")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
