"""LG 55UK6300LLB, 1247 x 729 x 89 mm without its feet.

After LG's straight pictures of the 55UK6300PLB; the port panel after the one of the 43 inch model. All places on the back are shares of its width and height.
"""

from shapes import *

W, H, D = 1247 * MM, 729 * MM, 89 * MM
FULL_H, FOOT_D = 785 * MM, 231 * MM  # with the feet
FEET = ((0.012, 0.067), (0.928, 0.988))  # outer and inner end, seen from the rear
VESA, VESA_X, VESA_Y = 300, 0.498, (0.43, 0.791)
BAR = (0.225, 0.772, 0.276)
LABEL = (0.212, 0.288, 0.685, 0.747)
POWER = (0.255, 0.799)
PANEL = (0.641, 0.7)
RECESS = (0.8, 0.609, 0.905, 0.819)
CHANNEL = (0.62, 0.803)
STEP, HOLES = 0.87, ((0.182, 0.931), (0.392, 0.931), (0.603, 0.931), (0.814, 0.931))
STAND = (0.411, 0.799, 0.584, 0.924)
CASE = {"fill": "#2c2c2e", "stroke": "#0b0c0e", "stroke_width": 3}
INK = "#8d9298"


def feet(dev):
    out = ""
    for a, b in FEET:
        outer = a if a < 0.5 else b
        s = 1 if outer < 0.5 else -1
        x, y = outer * W, H - 6
        out += poly([(x + s * 100, y), (x + s * 190, y), (x + s * 190, y + 150), (x + s * 150, y + 150)], fill="#1d1e20", stroke="#0b0c0e")
        out += poly([(x + s * 70, y), (x + s * 150, y), (x + s * 40, FULL_H), (x, FULL_H)], fill="#3f4042", stroke="#0b0c0e", stroke_width=2)
    return el("g", out, id=f"{dev}-feet")


def front(dev):
    defs = [gradient(f"{dev}-glass", "#2b2d30", "#17181a")]
    out = [feet(dev), rect(0, 0, W, H, rx=14, id=f"{dev}-case", **CASE),
           rect(48, 48, W - 96, H - 128, id=f"{dev}-screen", fill=f"url(#{dev}-glass)", stroke="#000", stroke_width=2),
           rect(W / 2 - 52, H - 4, 104, 20, rx=5, fill="#1d1e20"), text(W / 2, H - 26, "LG", 34, "#aeb3b9", font_weight="bold")]
    return View((-8, -8, W + 16, FULL_H + 16), defs, out)


def rear(dev):
    defs = [gradient(f"{dev}-body", "#4a4a4c", "#333335")]
    out = [feet(dev), rect(0, 0, W, H, rx=14, id=f"{dev}-case", **CASE | {"fill": f"url(#{dev}-body)"}),
           rect(60, H * STEP, W - 120, H * (1 - STEP), rx=24, fill="#2f2f31", stroke="#1b1c1e", stroke_width=3),
           rect(BAR[0] * W, BAR[2] * H - 12, (BAR[1] - BAR[0]) * W, 24, rx=12, id=f"{dev}-vent", fill="#141516"),
           rect(LABEL[0] * W, LABEL[2] * H, (LABEL[1] - LABEL[0]) * W, (LABEL[3] - LABEL[2]) * H, fill="#2b2b2d")]
    v = VESA * MM / 2
    cy = sum(VESA_Y) / 2 * H
    out.append(el("g", "".join(circle(VESA_X * W + sx * v, cy + sy * v, 16, fill="#0b0c0e", stroke=INK, stroke_width=5) for sx in (-1, 1) for sy in (-1, 1)), id=f"{dev}-vesa"))
    if STAND:
        x, y, w, h = STAND[0] * W, STAND[1] * H, (STAND[2] - STAND[0]) * W, (STAND[3] - STAND[1]) * H
        out.append(el("g", rect(x, y, w, h, rx=24, fill="#39393b", stroke="#141516", stroke_width=4)
                      + "".join(screw(x + w / 2 + s * w * 0.4, y + h * f, 18) for s in (-1, 1) for f in (0.18, 0.82)), id=f"{dev}-stand-plate"))
    out.append(el("g", "".join(circle(x * W, y * H, 26, fill="#0b0c0e") for x, y in HOLES), id=f"{dev}-holes"))
    x, y = POWER[0] * W, POWER[1] * H
    out.append(port(dev, "power", (x - 44, y - 26, 88, 52), [rect(x - 44, y - 26, 88, 52, rx=6, fill="#1b1c1e"), rect(x - 36, y - 17, 72, 34, rx=17, fill="#08090a", stroke="#4a4d52"),
                                                             *(circle(x + s * 16, y, 5, fill="#aeb3b9") for s in (-1, 1))]))
    out += panel(dev, PANEL[0] * W, PANEL[1] * H)
    # The recess with the side ports; from here only its floor shows.
    a, b, c, d = RECESS[0] * W, RECESS[1] * H, RECESS[2] * W, RECESS[3] * H
    t, u = (CHANNEL[0] * H, CHANNEL[1] * H)
    out.append(el("g", rect(a, b, c - a, d - b, rx=26, fill="#29292b", stroke="#0f1011", stroke_width=7) + rect(a, t, 26, u - t, fill="#0b0c0e") + screw(a + 74, b + (d - b) * 0.2, 17), id=f"{dev}-side-recess"))
    lx, h = a + 100, 268
    ly = u - h - 8
    labels = rect(lx, ly, 34, h, rx=4, fill="#e8eaed")
    for name, f in (("HDMI IN", 0.33), ("USB IN", 0.85)):
        labels += text(lx + 24, ly + h * f, name, 20, "#17181a", transform=f"rotate(-90 {n(lx + 24)} {n(ly + h * f)})")
    out.append(el("g", labels, id=f"{dev}-side-label"))
    return View((-8, -8, W + 16, FULL_H + 16), defs, out)


def panel(dev, x0, y0):
    """The port panel, 179 x 95 mm, after the close-up."""
    k = 179 * MM / 650

    def X(px):
        return x0 + (px - 229) * k

    def Y(px):
        return y0 + (px - 218) * k

    out = [rect(x0, y0, 650 * k, 332 * k, rx=24, id=f"{dev}-panel", fill="#29292b", stroke="#0f1011", stroke_width=6)]
    x, y = X(427), Y(363)
    out.append(text(x - 28, y - 4, "OPTICAL", 11, INK, "end") + text(x - 28, y + 10, "AUDIO OUT", 11, INK, "end"))
    out.append(port(dev, "optical", (x - 22, y - 26, 44, 52), [rect(x - 22, y - 26, 44, 52, rx=2, fill="#0f1011", stroke="#4a4d52"), rect(x - 12, y - 11, 24, 23, rx=4, fill="#dfe3e6")]))
    x, y = X(494), Y(365)
    out.append(port(dev, "lan", (x - 32, y - 35, 64, 70), [text(x, y - 42, "LAN", 14, INK), rect(x - 32, y - 35, 64, 70, fill="#a4a7ab", stroke="#5a5e63"), *jack(x, y - 8, "up")]))
    x, y = X(570), Y(374)
    out.append(text(x, y - 22, "USB IN 2", 12, INK))
    out.append(usb_a(dev, "usb-2", x - 28, y - 14, 56, 28, "#e8eaed"))
    x, y = X(653), Y(323)
    out.append(port(dev, "hdmi-3", (x - 36, y - 18, 72, 36), [text(x, y - 26, "HDMI IN 3", 14, INK), poly([(x + a, y + b) for a, b in ((-32, -14), (32, -14), (32, 5), (22, 15), (-22, 15), (-32, 5))], fill="#08090a", stroke="#aeb3b9", stroke_width=3),
                                                              rect(x - 20, y - 4, 40, 4, fill="#8d9298")]))
    for name, label, px, colour in (("video-y", "VIDEO/Y", 460, "#35a853"), ("pb", "PB", 509, "#2f7fd6"), ("pr", "PR", 560, "#d23b3b"), ("audio-l", "L", 611, "#f2f3f5"), ("audio-r", "R", 661, "#d23b3b")):
        x, y = X(px), Y(452)
        out.append(port(dev, name, (x - 18, y - 18, 36, 36), [text(x, y - 24, label, 11, INK), circle(x, y, 17, fill="#c9ccd1", stroke="#5a5e63"), circle(x, y, 12, fill=colour), circle(x, y, 6, fill="#0b0c0e", stroke="#e8eaed", stroke_width=1.5)]))
    x, y = X(803), Y(497)
    out.append(port(dev, "antenna", (x - 24, y - 24, 48, 48), [text(x, y - 46, "ANTENNA /", 11, INK), text(x, y - 33, "CABLE IN", 11, INK), circle(x, y, 22, fill="#aeb3b9", stroke="#5a5e63", stroke_width=2),
                                                               circle(x, y, 16, fill="#3a3d41"), circle(x, y, 7, fill="#c9ccd1", stroke="#6b7076"), circle(x, y, 2.6, fill="#0b0c0e")]))
    return out


def left(dev):
    def P(depth, share):
        """depth counted from the front, which is at the right."""
        return f"{n(D - depth * D)} {n(share * H)}"

    x0 = (FOOT_D - D) / 2
    foot = poly([(D * 0.62, H - 10), (D * 0.36, H - 10), (-x0, FULL_H), (-x0 + 40, FULL_H), (D * 0.49, H + 50), (D + x0 - 40, FULL_H), (D + x0, FULL_H)], fill="#3f4042", stroke="#0b0c0e", stroke_width=2)
    out = [el("g", foot, id=f"{dev}-foot"),
           path(f"M{P(0, 0)} L{P(0.36, 0)} Q{P(0.9, 0.13)} {P(0.92, 0.34)} L{P(0.92, 0.8)} L{P(1, 0.83)} L{P(1, 0.985)} L{P(0.8, 1)} L{P(0, 1)} Z", id=f"{dev}-case", stroke_linejoin="round", **CASE),
           rect(D * 0.82, 0, D * 0.18, H, fill="#1d1e20", stroke="#0b0c0e", stroke_width=2)]
    t, u, b, d = CHANNEL[0] * H, CHANNEL[1] * H, RECESS[1] * H, RECESS[3] * H
    out.append(rect(D * 0.08, b, D * 0.42, d - b, rx=10, id=f"{dev}-side-recess", fill="#1b1c1e", stroke="#0b0c0e", stroke_width=3))
    x = D * 0.27
    out.append(rect(x - 34, t, 68, u - t, rx=4, fill="#29292b", stroke="#0b0c0e", stroke_width=2))
    out.append(rect(x - 8, t + 12, 16, 214, rx=3, id=f"{dev}-ci-slot", fill="#08090a"))
    for name, back in (("hdmi-1", 249), ("hdmi-2", 151)):
        y = u - back
        out.append(port(dev, name, (x - 17, y - 34, 34, 68), [poly([(x + a, y + b) for a, b in ((-13, -30), (-13, 30), (5, 30), (14, 21), (14, -21), (5, -30))], fill="#08090a", stroke="#aeb3b9", stroke_width=3),
                                                             rect(x - 3, y - 19, 4, 38, fill="#8d9298")]))
    y = u - 56
    out.append(port(dev, "usb-1", (x - 15, y - 28, 30, 56), [rect(x - 14, y - 27, 28, 54, rx=2, fill="#08090a", stroke="#b4b8bd", stroke_width=3), rect(x + 1, y - 21, 8, 42, fill="#e8eaed")]))
    return View((-x0 - 8, -8, FOOT_D + 16, FULL_H + 16), [], out)


VIEWS = {"front": front, "rear": rear, "left": left}
