"""Zyxel NWA50AX Pro, 140 x 140 mm.

The underside is after a photo taken at an angle, so its distances are
estimates. The top is after Zyxel's product picture.
"""

from shapes import *


def bottom(dev):
    w = 140 * MM
    line = "#aeb3b9"
    dots = "".join(circle(20 + (i % 2) * 10 + j * 20, 20 + i * 20, 2.6, fill="#c3c7cc") for i in range(27) for j in range(27)
                   if 24 < 20 + (i % 2) * 10 + j * 20 < w - 24)
    clip = el("clipPath", rect(16, 16, w - 32, w - 32, rx=120), id=f"{dev}-clip")
    defs = [gradient(f"{dev}-body", "#ffffff", "#eceef1"), clip]
    out = [rect(0, 0, w, w, rx=132, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=line, stroke_width=1.5),
           el("g", dots, id=f"{dev}-vents", clip_path=f"url(#{dev}-clip)"),
           rect(125, 70, 310, 270, rx=10, fill="#f7f8f9", stroke="#d1d5da"),
           rect(250, 4, 60, 44, rx=6, fill="#eef0f2", stroke=line), rect(264, 14, 32, 26, rx=4, fill="#ffffff", stroke=line)]
    for x in (92, 440):
        out.append(rect(x, 130, 28, 92, rx=6, fill="#ffffff", stroke=line) + rect(x + (22 if x == 92 else 0), 150, 6, 62, fill="#59636e"))
    for x in (110, 450):
        out.append(circle(x, 420, 20, fill="#e3e6ea", stroke="#d1d5da"))
    out.append(poly([(158, 372), (402, 372), (416, 548), (144, 548)], fill="#f4f5f7", stroke="#c9ced4", stroke_linejoin="round"))
    out.append(rect(474, 212, 42, 34, fill="#fafbfc") + circle(495, 238, 4, fill="#59636e", id=f"{dev}-reset") + text(495, 226, "RESET", 9, "#59636e"))
    dc = (181, 392, 44, 42)
    out.append(port(dev, "dc", "12 V DC", dc, [rect(*dc, rx=2, fill="#17181a", stroke=line), circle(203, 413, 15, fill="#0b0c0e", stroke="#6b7076"),
                                                circle(203, 413, 3.5, fill="#c9ccd1")]))
    up = (242, 386, 68, 56)
    out.append(port(dev, "uplink", "2.5G PoE+", up, [rect(*up, fill="#d9b25a", stroke="#8a6a1f"), *jack(276, 397, "up", ("#e0a43a", "#5dd46a"))]))
    # The console header sits behind a cover.
    con = (328, 388, 74, 46)
    out.append(port(dev, "console", "serial console, covered", con, [rect(*con, rx=8, fill="#ffffff", stroke=line)]))
    for x, label in ((203, "DC 12V"), (276, "UPLINK"), (365, "CONSOLE")):
        out.append(text(x, 466, label, 11.5, "#59636e"))
    return View((-4, -4, w + 8, w + 8), defs, out)


def top(dev):
    w = 140 * MM
    defs = [gradient(f"{dev}-lid", "#ffffff", "#e9ebee")]
    out = [rect(0, 0, w, w, rx=132, id=f"{dev}-case", fill=f"url(#{dev}-lid)", stroke="#aeb3b9", stroke_width=1.5),
           rect(9, 9, w - 18, w - 18, rx=124, fill="none", stroke="#c3c7cc", stroke_width=2.5)]
    # Three rings of holes along a rounded square, one every 7.5 degrees at the corners.
    dots = ""
    for half, r, size in ((179, 90, 2.1), (166, 77, 1.9), (152, 63, 1.5)):
        flat = half - r
        steps = 9
        for turn in range(4):
            spots = [(-flat + i * 2 * flat / steps, -half) for i in range(steps + 1)]
            spots += [(flat + r * a, -flat - r * b) for a, b in ((0.259, 0.966), (0.5, 0.866), (0.707, 0.707), (0.866, 0.5), (0.966, 0.259))]
            for x, y in spots:
                for _ in range(turn):
                    x, y = -y, x
                dots += circle(w / 2 + x, w / 2 + y, size, fill="#4a4d52")
    out.append(el("g", dots, id=f"{dev}-vents"))
    out.append(text(w / 2, w / 2 + 11, "ZYXEL", 32, "#b4b8bd", font_weight="bold"))
    out.append(path("M474 470 L502 498", stroke="#b9e629", stroke_width=11, stroke_linecap="round", id=f"{dev}-led"))
    return View((-4, -4, w + 8, w + 8), defs, out)


VIEWS = {"top": top, "bottom": bottom}
