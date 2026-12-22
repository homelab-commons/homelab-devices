"""GL.iNet Flint 4 (GL-BE14000).

The rear follows GL.iNet's cabling drawing; an assumed 14 mm jack pitch gives
the scale. The wall view has the rear's port order mirrored; its depth (170 mm)
is an estimate, and the port names on the lid's edge are not printed on the
device. The left side is estimated from a perspective drawing.
"""

from shapes import *


def rear(dev, antennas=False):
    k = 14 * MM / 49.2

    def X(px):
        return (px - 878) * k

    def Y(px):
        return (px - 670) * k

    def P(*pts):
        return [(X(a), Y(b)) for a, b in pts]

    defs = [gradient(f"{dev}-body", "#4b4e53", "#33363a"), gradient(f"{dev}-ant", "#3a3d41", "#4a4d52"),
            gradient(f"{dev}-shell", "#dcc08c", "#cfc6b8")]
    out = []
    dark = "#1d1f22"
    if antennas:
        g = [poly(P((867, 380), (886, 380), (896, 385), (886, 800), (876, 810), (862, 810), (852, 797), (854, 775)),
                  fill=f"url(#{dev}-ant)", stroke=dark),
             poly(P((1729, 380), (1710, 380), (1700, 385), (1710, 800), (1720, 810), (1734, 810), (1744, 797), (1742, 775)),
                  fill=f"url(#{dev}-ant)", stroke=dark)]
        for c, top in ((1005, 201), (1200, 193), (1396, 193), (1590, 201)):
            b = top + 469
            g.append(poly(P((c - 29, top + 5), (c - 25, top), (c + 25, top), (c + 31, top + 7),
                            (c + 39, b - 14), (c + 32, b), (c - 34, b), (c - 40, b - 9)),
                          fill=f"url(#{dev}-ant)", stroke=dark))
        out.append(el("g", "".join(g), id=f"{dev}-antennas"))
    out.append(poly(P((886, 706), (1076, 670), (1519, 670), (1700, 703), (1717, 854), (1451, 854),
                      (1423, 849), (1170, 849), (1142, 854), (878, 854)),
                    id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=dark, stroke_width=1.5, stroke_linejoin="round"))

    # Vents: slanted slots, a chevron in the middle.
    def vent(x0, x1, y0, y1, lean, cid):
        defs.append(el("clipPath", rect(X(x0), Y(y0), (x1 - x0) * k, (y1 - y0) * k), id=cid))
        d = "".join(f"M{n(X(x))} {n(Y(y0 - 3))} L{n(X(x + lean * 1.5 * (y1 - y0 + 6)))} {n(Y(y1 + 3))} "
                    for x in range(x0 - 100, x1 + 101, 13))
        return el("g", path(d, stroke="#141517", stroke_width=5.5, fill="none"), clip_path=f"url(#{cid})")

    vents = [(898, 958, 712, 735, -1), (1049, 1156, 683, 734, 1), (1246, 1297, 683, 732, 1),
             (1300, 1351, 683, 732, -1), (1437, 1545, 683, 734, -1), (1635, 1696, 712, 735, 1)]
    out.append(el("g", "".join(vent(*v, f"{dev}-vent{i}") for i, v in enumerate(vents)), id=f"{dev}-vents"))

    hinges = []
    for c, y in ((1005, 694), (1200, 685), (1396, 685), (1590, 694)):
        stem = y - 61
        hinges.append(poly(P((c - 17, stem), (c + 13, stem), (c + 13, y), (c + 39, y), (c + 39, y + 41),
                             (c - 40, y + 41), (c - 40, y), (c - 17, y)),
                           fill="#505358", stroke=dark, stroke_linejoin="round"))
    out.append(el("g", "".join(hinges), id=f"{dev}-hinges"))

    ty = Y(823)
    out.append(el("g", circle(X(964), Y(786), 26, fill="#25272a", stroke=dark)
                  + circle(X(964), Y(786), 16, fill="#55585d", stroke="#17181a")
                  + text(X(962), ty, "OFF/ON"), id=f"{dev}-power-button"))
    out.append(port(dev, "dc", "12 V DC", (X(1027) - 21, Y(785) - 21, 42, 42),
                    [circle(X(1027), Y(785), 20, fill="#25272a", stroke=dark),
                     circle(X(1027), Y(785), 12, fill="#0b0c0e"),
                     circle(X(1027), Y(785), 3.6, fill="#c9ccd1"), text(X(1027), ty, "DC")]))
    sx, sy, sw, sh = X(1067), Y(774), 49 * k, 32 * k
    out.append(port(dev, "sfp", "10G SFP+", (sx, sy, sw, sh),
                    [rect(sx, sy, sw, sh, rx=1.5, fill="#aeb3b9", stroke=dark),
                     rect(sx + 3.5, sy + 3.5, sw - 7, sh - 7, fill="#0b0c0e"),
                     rect(sx + 12, sy + sh - 13, sw - 24, 3.5, fill=GOLD),
                     rect(sx + sw / 2 - 7, sy + sh - 3, 14, 5, fill="#0b0c0e"),
                     text(X(1091), ty, "SFP+")]))
    jacks = [("wan", 1161, "10G", "WAN/LAN 1"), ("lan2", 1221, "2.5G", "WAN/LAN 2")]
    jacks += [(f"lan{i}", x, "2.5G", f"LAN {i}") for i, x in ((3, 1270.2), (4, 1319.4), (5, 1368.6))]
    jacks += [(f"lan{i}", x, "1G", f"LAN {i}") for i, x in ((6, 1429), (7, 1478.2), (8, 1527.4), (9, 1576.6))]
    for a, b in ((1135, 1187), (1195, 1395), (1403, 1603)):
        out.append(rect(X(a), Y(763), (b - a) * k, 43 * k, fill=f"url(#{dev}-shell)", stroke=dark))
    for name, x, speed, label in jacks:
        out.append(port(dev, name, speed, (X(x) - 27, Y(763) + 1, 54, 43 * k - 2),
                        jack(X(x), Y(763) + 5.5, "up") + [text(X(x), ty, label, size=8)], label=label))
    # Speed bar, colours as printed on the device.
    bar = []
    for a, b, colour, label, ink in ((1135, 1187, "#1fb0ec", "10GE", "#10222c"), (1187, 1245, "#1fb0ec", "2.5GE", "#10222c"),
                                     (1245, 1399, "#9094a8", "2.5GE", "#1d1f22"), (1399, 1603, "#5f636a", "1GE", "#e8eaed")):
        bar.append(rect(X(a), Y(828), (b - a) * k, 11, fill=colour)
                   + text(X((a + b) / 2), Y(828) + 8.6, label, size=8.5, fill=ink, font_weight="bold"))
    out.append(el("g", "".join(bar), id=f"{dev}-speeds"))
    out.append(el("g", circle(X(1643), Y(781), 15, fill="#25272a", stroke=dark)
                  + circle(X(1643), Y(781), 8, fill="#55585d", stroke="#17181a")
                  + text(X(1645), ty, "RESET"), id=f"{dev}-reset"))
    if antennas:
        box = (X(852) - 4, Y(193) - 4, (1744 - 852) * k + 8, (854 - 193) * k + 8)
    else:
        box = (X(878) - 4, Y(624) - 4, (1717 - 878) * k + 8, (854 - 624) * k + 8)
    return View(box, defs, out)


def wall(dev):
    k = 14 * MM / 49.2
    w, h, dark = 839 * k, 680, "#1d1f22"
    mid = w / 2

    def X(px):
        return w - (px - 878) * k

    defs = [gradient(f"{dev}-body", "#54585d", "#3a3d42"), gradient(f"{dev}-ant", "#3a3d41", "#4a4d52")]
    out = [poly([(8, 0), (w - 8, 0), (w, 14), (w, h - 60), (w - 30, h - 12), (mid + 190, h), (mid - 190, h),
                 (30, h - 12), (0, h - 60), (0, 14)],
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=dark, stroke_width=1.5, stroke_linejoin="round")]
    # Facets, then the tapered grille with the badge, then the touchscreen.
    out.append(path(f"M0 {n(h * 0.52)} L{n(mid - 185)} {n(h * 0.62)} L{n(mid - 120)} {n(h - 2)} "
                    f"M{n(w)} {n(h * 0.52)} L{n(mid + 185)} {n(h * 0.62)} L{n(mid + 120)} {n(h - 2)}",
                    fill="none", stroke="#2c2f33", stroke_width=2))
    out.append(poly([(mid - 250, 50), (mid + 250, 50), (mid + 150, 500), (mid - 150, 500)], fill="#474b50"))
    slots = ""
    for i in range(-15, 16):
        slots += f"M{n(mid + i * 15.5)} 62 L{n(mid + i * 9.4)} 488 "
    out.append(path(slots, fill="none", stroke="#1f2124", stroke_width=5, id=f"{dev}-grille"))
    out.append(poly([(mid - 95, 50), (mid + 95, 50), (mid + 90, 165), (mid, 205), (mid - 90, 165)], fill="#2a2d31")
               + text(mid, 125, "GL.iNet", 30, "#fff", font_weight="bold"))
    out.append(rect(mid - 125, 520, 250, 135, rx=6, fill="#0b0c0e", stroke="#5a5e64", id=f"{dev}-touchscreen"))
    ports = [("dc", 1027, "12 V DC", "DC"), ("sfp", 1091, "10G SFP+", "SFP+"), ("wan", 1161, "10G", "WAN 1"),
             ("lan2", 1221, "2.5G", "WAN 2")]
    ports += [(f"lan{i}", x, "2.5G", f"LAN {i}") for i, x in ((3, 1270.2), (4, 1319.4), (5, 1368.6))]
    ports += [(f"lan{i}", x, "1G", f"LAN {i}") for i, x in ((6, 1429), (7, 1478.2), (8, 1527.4), (9, 1576.6))]
    for name, x, speed, label in ports:
        out.append(port(dev, name, speed, (X(x) - 26, 4, 52, 24),
                        [rect(X(x) - 26, 4, 52, 24, rx=2.5, fill="#17181a"), text(X(x), 21, label, 13, font_weight="bold")]))
    ants = []
    for c in (1005, 1200, 1396, 1590):
        x = X(c)
        ants.append(poly([(x - 31, -430), (x + 31, -430), (x + 42, 28), (x + 34, 44), (x - 34, 44), (x - 42, 28)],
                         fill=f"url(#{dev}-ant)", stroke=dark))
    # See-through, below the labels: the real ones hide half of the plugs.
    out.insert(1, el("g", "".join(ants), id=f"{dev}-antennas", opacity="0.28"))
    return View((-4, -434, w + 8, h + 438), defs, out)


def left(dev):
    """The USB side; the rear with the ports is at the viewer's left."""
    dark = "#1d1f22"
    defs = [gradient(f"{dev}-body", "#4b4e53", "#33363a")]
    out = [poly([(0, 0), (14, -6), (672, 22), (680, 34), (668, 150), (610, 158), (580, 136), (120, 136), (84, 168), (0, 168)],
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=dark, stroke_width=1.5, stroke_linejoin="round")]
    slots = "".join(f"M{x} 30 V104 " for x in range(64, 190, 14))
    out.append(path(slots, stroke="#141517", stroke_width=6, fill="none", id=f"{dev}-vents"))
    out.append(text(300, 52, "USB-C") + usb_c(dev, "usb-c", "5G USB-C", 300, 76))
    out.append(text(450, 52, "USB-A") + usb_a(dev, "usb-a", "5G USB-A", 424, 64))
    return View((-4, -10, 688, 182), defs, out)


VIEWS = {"rear": rear, "rear-antennas": lambda dev: rear(dev, antennas=True), "left": left, "wall": wall}
