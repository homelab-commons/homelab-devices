"""HP Officejet Pro 8600 (N911), 494 x 460 x 300 mm.

After the perspective drawings in the user guide; all distances are estimated.
"""

from shapes import *

W, H = 494 * MM, 300 * MM
DARK, EDGE = "#3a3c3f", "#17181a"


def case(dev):
    return [path(f"M20 150 V60 Q24 0 90 0 H{W - 260} L{W - 130} 60 Q{W} 66 {W} 150 V{H - 40} Q{W} {H} {W - 40} {H} H40 Q0 {H} 0 {H - 40} V190 Q0 160 20 150 Z",
                 id=f"{dev}-case", fill="#2f3134", stroke=EDGE, stroke_width=2)]


def front(dev):
    x = W * 0.47
    out = case(dev)
    out.append(path(f"M14 165 H{n(x)} L{W - 130} 62", id=f"{dev}-lid", stroke=EDGE, stroke_width=3, fill="none"))
    out.append(rect(W * 0.03, 230, 50, 330, rx=20, id=f"{dev}-grip", fill="#26282b", stroke=EDGE, stroke_width=2))
    out.append(path(f"M{n(W * 0.25)} 200 H{n(W * 0.55)} V420 H{n(W * 0.36)} Q{n(W * 0.32)} 420 {n(W * 0.3)} 360 Z", id=f"{dev}-cartridge-door", fill=DARK, stroke=EDGE, stroke_width=2))
    px, pw = W * 0.56, W * 0.42
    out.append(rect(px, 180, pw, 250, rx=16, id=f"{dev}-control-panel", fill="#1b1d20", stroke=EDGE, stroke_width=2))
    out.append(rect(px + pw * 0.24, 212, pw * 0.54, 186, rx=4, id=f"{dev}-screen", fill="#1b2f3f", stroke="#000"))
    out.append(el("g", "".join(circle(px + pw * f, y, 9, fill="#6b7076") for f in (0.13, 0.88) for y in (235, 305, 375)), id=f"{dev}-keys"))
    out.append(rect(x, 480, W * 0.51, 305, rx=26, id=f"{dev}-output-slot", fill="#101113", stroke=EDGE, stroke_width=2))
    out.append(circle(W * 0.955, 540, 17, id=f"{dev}-button-power", fill="#4a4d52", stroke="#8d9298", stroke_width=2))
    out.append(rect(x + 10, 780, W * 0.49, 110, rx=12, id=f"{dev}-output-tray", fill="#4a4d52", stroke=EDGE, stroke_width=2))
    out.append(rect(x - 12, 900, W * 0.53, H - 912, rx=16, id=f"{dev}-tray-1", fill=DARK, stroke=EDGE, stroke_width=2))
    out.append(rect(W * 0.6, 1010, W * 0.27, 46, rx=12, fill="#17181a"))
    y = H - 57 * MM
    out.append(path(f"M10 {n(y - 60)} H{n(x - 30)} M10 {n(y + 60)} H{n(x - 30)}", stroke=EDGE, stroke_width=2, fill="none"))
    out.append(usb_a(dev, "usb-front", W * 0.1, y - 12, tongue="#e8eaed"))
    out.append(el("g", "".join(rect(W * 0.18, y - 22 + i * 24, 130, 12, rx=2, fill="#08090a", stroke="#6b7076") for i in range(2)), id=f"{dev}-card-slots"))
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    # seen from behind, the document tray is on the left
    out = [el("g", "".join(case(dev)), transform=f"translate({n(W)} 0) scale(-1 1)"),
           path(f"M10 165 H{W - 14}", stroke=EDGE, stroke_width=3, fill="none"),
           rect(W * 0.2, 520, W * 0.68, 560, rx=30, id=f"{dev}-duplexer", fill=DARK, stroke=EDGE, stroke_width=2),
           path(f"M{n(W * 0.2)} 800 H{n(W * 0.88)}", stroke=EDGE, stroke_width=2, fill="none"),
           text(W * 0.62, 900, "hp", 60, "#8d9298", font_style="italic")]
    x = 460 * MM
    out.append(rect(x - 42, 560, 84, 136, rx=4, id=f"{dev}-fax-panel", fill="#8d9298", stroke=EDGE))
    for name, y in (("1-line", 578), ("2-ext", 642)):
        out.append(port(dev, name, (x - 22, y - 3, 44, 42), [rect(x - 22, y - 3, 44, 42, rx=2, fill="#d3d4d5"), poly([(x + a, y + b) for a, b in ((-17, 8), (-7, 8), (-7, 2), (7, 2), (7, 8), (17, 8), (17, 34), (-17, 34))], fill="#0b0c0e"),
                                                        *(rect(x - 6.5 + i * 4, y + 24, 1.7, 9, fill=GOLD) for i in range(4))]))
    out.append(rect(x - 42, 800, 84, 150, rx=4, id=f"{dev}-network-panel", fill="#8d9298", stroke=EDGE))
    out.append(port(dev, "ethernet", (x - 27, 812, 54, 46), [rect(x - 27, 812, 54, 46, rx=2, fill="#d3d4d5"), *jack(x, 816, "up")]))
    y = 906
    out.append(port(dev, "usb-rear", (x - 24, y - 22, 48, 44), [rect(x - 24, y - 22, 48, 44, rx=2, fill="#d3d4d5", stroke="#6b7076"),
                                                               poly([(x + a, y + b) for a, b in ((-11, -16), (11, -16), (17, -9), (17, 16), (-17, 16), (-17, -9))], fill="#0b0c0e"), rect(x - 10, y - 6, 20, 13, fill="#e8eaed")]))
    y = 1060
    out.append(port(dev, "power", (x - 48, y - 32, 96, 64), [rect(x - 48, y - 32, 96, 64, rx=3, fill="#6b7076", stroke=EDGE), rect(x - 34, y - 17, 68, 34, rx=17, fill="#08090a"),
                                                            circle(x - 16, y, 4.5, fill="#aeb3b9"), circle(x + 16, y, 4.5, fill="#aeb3b9")]))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear}
