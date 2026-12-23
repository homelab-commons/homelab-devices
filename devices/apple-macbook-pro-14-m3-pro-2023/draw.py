"""Apple MacBook Pro 14 inch (M3 Pro, 2023), 312.6 x 221.2 x 15.5 mm.

After the pictures in Apple's technical specifications. The front shows the open
lid upright; Apple's picture is in perspective, so the lid is widened to the case.
"""

from shapes import *

LIGHT, MID, DARK = "#77777b", "#4b4a4d", "#262527"
W, D = 312.6 * MM, 221.2 * MM
K = D / 929  # side pictures
LID, CASE, FOOT = 16 * K, 63 * K, 70 * K


def foot(x, w, y):
    return poly([(x, y - 1), (x + w, y - 1), (x + w - 9, y + FOOT - CASE), (x + 9, y + FOOT - CASE)], fill="#1d1e20")


def front(dev):
    s = W / 830
    lid = 567 * s
    base = CASE - LID

    def X(px):
        return (px - 133) * s

    def Y(px):
        return (px - 48) * s

    x0, y0, x1, y1 = X(146), Y(61), X(950), Y(584)
    defs = [gradient(f"{dev}-body", LIGHT, DARK), gradient(f"{dev}-picture", "#33415c", "#0f141f")]
    out = [foot(W * f, 75, lid + base) for f in (0.055, 0.945 - 75 / W)]
    out += [path(f"M0 {n(lid)} V34 Q0 0 34 0 H{n(W - 34)} Q{n(W)} 0 {n(W)} 34 V{n(lid)} Z", fill="#08090a", stroke=MID, stroke_width=3),
            path(f"M{n(x0)} {n(y1)} V{n(y0 + 14)} q0 -14 14 -14 H{n(x1 - 14)} q14 0 14 14 V{n(y1)} Z", id=f"{dev}-screen", fill=f"url(#{dev}-picture)"),
            path(f"M{n(X(499))} {n(y0 - 1)} H{n(X(597))} V{n(Y(74))} q0 6 -6 6 H{n(X(499) + 6)} q-6 0 -6 -6 Z", fill="#08090a"),
            circle(X(548), Y(66), 3, id=f"{dev}-camera", fill="#1c2430"),
            path(f"M0 {n(lid)} H{n(W)} v{n(base - 26)} q0 26 -26 26 H26 q-26 0 -26 -26 Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=DARK, stroke_width=1),
            path(f"M{n(W / 2 - 110)} {n(lid)} h220 q-1 11 -12 11 h-196 q-11 0 -12 -11 Z", fill=LIGHT, stroke=DARK, stroke_width=1)]
    return View((-4, -4, W + 8, lid + base + FOOT - CASE + 8), defs, out)


def side(dev, groove):
    """The closed case; groove = the slot along the lower edge."""
    a, b = groove
    defs = [gradient(f"{dev}-body", MID, DARK)]
    return defs, [foot(67 * K, 75 * K, CASE), foot(789 * K, 75 * K, CASE),
                  path(f"M0 {n(LID)} H{n(D)} V{n(CASE - 24)} q0 24 -24 24 H24 q-24 0 -24 -24 Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=DARK, stroke_width=1),
                  path(f"M0 {n(LID - 1.5)} V8 q0 -8 8 -8 H{n(D - 8)} q8 0 8 8 V{n(LID - 1.5)} Z", id=f"{dev}-lid", fill=MID, stroke=DARK, stroke_width=1),
                  rect(0, LID - 1.5, D, 1.8, fill="#0b0c0e"), rect(a * K, 55 * K, (b - a) * K, 5, rx=2.5, id=f"{dev}-vent", fill="#17181a")]


def left(dev):
    defs, out = side(dev, (365, 830))
    y = 31 * K
    x, w, h = 101 * K, 66 * K, 12 * K
    out.append(port(dev, "magsafe", (x, y - h / 2, w, h),
                    [rect(x, y - h / 2, w, h, rx=h / 2, fill=DARK, stroke=LIGHT, stroke_width=0.8), rect(x + 12, y - 3.5, w - 24, 7, rx=3.5, fill="#0b0c0e"),
                     *(circle(x + w / 2 + i * 7, y, 1.3, fill=GOLD) for i in range(-2, 3))]))
    out += [usb_c(dev, "usb-c-left-rear", 203.5 * K, y, 31 * K, 10 * K), usb_c(dev, "usb-c-left-front", 259.5 * K, y, 31 * K, 10 * K)]
    out.append(port(dev, "headphones", (307 * K - 9, y - 9, 18, 18), [circle(307 * K, y, 7.2 * K, fill="#0b0c0e", stroke=DARK)]))
    return View((-4, -4, D + 8, FOOT + 8), defs, out)


def right(dev):
    defs, out = side(dev, (99, 563))
    y = 30 * K
    out.append(rect(584 * K, y - 4.5 * K, 99 * K, 9 * K, rx=4, id=f"{dev}-sd-slot", fill="#0b0c0e", stroke=DARK))
    out.append(usb_c(dev, "usb-c-right", 726 * K, y, 31 * K, 10 * K))
    x, t, w, h = 768 * K, 23.5 * K, 54 * K, 17 * K
    out.append(port(dev, "hdmi", (x, t, w, h),
                    [poly([(x, t), (x + w, t), (x + w, t + 10), (x + w - 8, t + h), (x + 8, t + h), (x, t + 10)], fill="#0b0c0e", stroke=LIGHT, stroke_width=0.8, stroke_linejoin="round"),
                     rect(x + 8, t + 6, w - 16, 2.6, fill="#6b7076")]))
    return View((-4, -4, D + 8, FOOT + 8), defs, out)


VIEWS = {"front": front, "left": left, "right": right}
