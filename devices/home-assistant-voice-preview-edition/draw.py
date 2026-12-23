"""Home Assistant Voice Preview Edition, 84 x 84 x 21 mm.

After the maker's straight pictures. The side with the speaker holes is the front.
"""

from shapes import *

W, H = 84 * MM, 21 * MM
K = W / 600
EDGE = "#8f97a6"


def shell(dev):
    """The case from any side, with its feet."""
    defs = [gradient(f"{dev}-body", "#dfe2e6", "#b3bac4")]
    out = ["".join(rect(px * K, H - 7, 63 * K, 7, rx=2, fill="#a9a79f", stroke=EDGE, stroke_width=0.6) for px in (31, 502)),
           rect(130 * K, 0, 340 * K, 5, rx=2, id=f"{dev}-dial", fill="#eef0f3", stroke=EDGE, stroke_width=0.6),
           path(f"M0 6 Q0 3 4 3 H{W - 4} Q{W} 3 {W} 6 V{H - 22} Q{W - 2} {H - 4} {W - 22} {H - 4} H22 Q2 {H - 4} 0 {H - 22} Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=EDGE, stroke_width=1),
           path(f"M0.5 16 V6 Q0.5 3.5 4 3.5 H{W - 4} Q{W - 0.5} 3.5 {W - 0.5} 6 V16 Z", fill="#eceef1")]
    return defs, out


def top(dev):
    defs = [gradient(f"{dev}-ring", "#a3abbc", "#8f98aa")]
    c = W / 2
    out = [rect(W - 6, 402 * K, 8, 22 * K, rx=2, fill="#fff", stroke=EDGE, stroke_width=0.6),
           rect(0, 0, W, W, rx=48 * K, id=f"{dev}-case", fill="#cfd5e2", stroke=EDGE),
           rect(9 * K, 9 * K, 582 * K, 582 * K, rx=40 * K, fill="#f2f3f8"),
           circle(c, c, 180 * K, id=f"{dev}-led-ring", fill="none", stroke=f"url(#{dev}-ring)", stroke_width=14 * K),
           circle(c, c, 66 * K, id=f"{dev}-button", fill="#f4f5f9", stroke="#c9ccd4", stroke_width=1.2),
           el("g", "".join(circle(c + s * 256 * K, c, 5.3 * K, fill="#0b0c0e") for s in (-1, 1)), id=f"{dev}-microphones")]
    return View((-4, -4, W + 8, W + 8), defs, out)


def front(dev):
    defs, out = shell(dev)
    holes = "".join(circle((80 + i * 17.6) * K, (85 + j * 17.5) * K, 4.6 * K, fill="#0b0c0e" if 9 <= i <= 16 else "#a4acb7") for i in range(26) for j in range(3))
    out.append(el("g", holes, id=f"{dev}-speaker"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    defs, out = shell(dev)
    y = 36 * K
    out.append(path(f"M{130 * K} {H - 4} V{y + 8} Q{130 * K} {y} {130 * K + 8} {y} H{466 * K - 8} Q{466 * K} {y} {466 * K} {y + 8} V{H - 4} Z", id=f"{dev}-recess", fill="#8a939f", stroke="#727b87"))
    out.append(rect(172 * K, 40 * K, 82 * K, 54 * K, rx=6, fill="#a3abb6"))
    out.append(usb_c(dev, "usb-c", 213 * K, 73 * K, 68 * K, 26 * K))
    out.append(circle(386 * K, 79 * K, 32 * K, fill="#a3abb6"))
    out.append(audio(dev, "audio-out", 386 * K, 79 * K, 23 * K))
    return View((-4, -4, W + 8, H + 8), defs, out)


def right(dev):
    defs, out = shell(dev)
    out.append(el("g", rect(126 * K, 34 * K, 108 * K, 80 * K, rx=4, fill="#eceef1") + rect(131 * K, 55 * K, 66 * K, 48 * K, rx=4, fill="#d5d8dc", stroke="#b4b8bd")
                  + rect(165 * K, 53 * K, 30 * K, 50 * K, rx=5, fill="#fff", stroke="#b4b8bd") + "".join(rect((171 + i * 8) * K, 62 * K, 1.2, 32 * K, fill="#c9ccd1") for i in range(3))
                  + rect(205 * K, 63 * K, 14 * K, 32 * K, fill="#cf6f86"), id=f"{dev}-mute-switch"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def bottom(dev):
    defs = [gradient(f"{dev}-body", "#b9c4d8", "#c6cfe0")]
    out = [rect(W - 6, 164 * K, 8, 26 * K, rx=2, fill="#fff", stroke=EDGE, stroke_width=0.6),
           rect(0, 0, W, W, rx=52 * K, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=EDGE),
           path(f"M{132 * K} {W} V{540 * K} Q{136 * K} {528 * K} {150 * K} {528 * K} H{446 * K} Q{460 * K} {528 * K} {464 * K} {540 * K} V{W} Z", id=f"{dev}-recess", fill="#dcdde8", stroke=EDGE)]
    out.append(el("g", "".join(circle(x * K, y * K, 33 * K, fill="#c9c9cd", stroke="#aab2c2") for x in (64, 533) for y in (66, 540)), id=f"{dev}-feet"))
    ink = "#17181a"
    label = rect(152 * K, 243 * K, 289 * K, 248 * K, rx=5, fill="#fff", stroke="#b9c0cd", stroke_width=0.6)
    label += text(166 * K, 275 * K, "Home Assistant Voice", 11, ink, "start", font_weight="bold") + text(166 * K, 296 * K, "Preview Edition", 7.5, ink, "start")
    label += text(206 * K, 473 * K, "AUDIO OUT", 6.5, ink) + text(383 * K, 459 * K, "USB-C", 6.5, ink) + text(383 * K, 474 * K, "5V 2A", 6.5, ink)
    label += "".join(poly([(x * K - 4, 480 * K), (x * K + 4, 480 * K), (x * K, 486 * K)], fill=ink) for x in (206, 383))
    gx, gy = 418 * K, 313 * K
    label += text(gx, gy, "GROVE PORT", 6.5, ink, transform=f"rotate(-90 {n(gx)} {n(gy)})") + poly([(424 * K, 308 * K), (424 * K, 320 * K), (431 * K, 314 * K)], fill=ink)
    out.append(el("g", label, id=f"{dev}-label"))
    x, y, w, h = 455 * K, 266 * K, 73 * K, 102 * K
    out.append(port(dev, "grove", (x, y, w, h), [rect(x, y, w, h, rx=2, fill="#17181a", stroke="#727b87"), rect(x + 3, y + 4, w - 10, h - 9, rx=3, fill="#d9dbe0"),
                                                 *(rect(x + w - 6, y + 14 + i * 9, 4, 3, fill=GOLD) for i in range(4))]))
    return View((-4, -4, W + 8, W + 8), defs, out)


VIEWS = {"top": top, "front": front, "rear": rear, "right": right, "bottom": bottom}
