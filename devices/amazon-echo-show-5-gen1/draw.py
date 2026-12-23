"""Amazon Echo Show 5 (1st generation), 148 x 73 x 86 mm.

After photos in a review; they are slightly turned, so distances are partly estimated.
"""

from shapes import *

W, D, H = 148 * MM, 73 * MM, 86 * MM


def front(dev):
    kx, ky = W / 823, H / 480
    out = [rect(0, 0, W, H, rx=44, id=f"{dev}-case", fill="#1d1f21", stroke="#0b0c0e", stroke_width=1.5),
           rect(5, 5, W - 10, H - 10, rx=40, fill="#0f1011"),
           rect(63 * kx, 65 * ky, 692 * kx, 352 * ky, id=f"{dev}-screen", fill="#1b2f3f", stroke="#000"),
           text(W / 2, H / 2 + 24, "12:34", 76, "#e8eaed"),
           el("g", circle(701 * kx, 40 * ky, 7, fill="#26282b", stroke="#3a3d41") + circle(701 * kx, 40 * ky, 3, fill="#0b0c0e"), id=f"{dev}-camera")]
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    defs = [gradient(f"{dev}-body", "#3b3c40", "#2c2d30")]
    out = [rect(0, 0, W, H, rx=44, id=f"{dev}-case", fill="#1d1f21", stroke="#0b0c0e", stroke_width=1.5),
           path(f"M1 44 Q3 28 44 28 H{W - 44} Q{W - 3} 28 {W - 1} 44 V{H - 60} Q{W - 4} {H - 1} {W - 64} {H - 1} H64 Q4 {H - 1} 1 {H - 60} Z", id=f"{dev}-fabric", fill=f"url(#{dev}-body)", stroke="#141516")]
    buttons = rect(68, 9, 48, 10, rx=5, fill="#0f1011", stroke="#4a4d52") + rect(92, 10, 23, 8, rx=4, fill="#2f3235")
    buttons += "".join(rect(x - 14, 9, 28, 10, rx=5, fill="#2a2c2f", stroke="#4a4d52") for x in (190, 281, 372))
    ink = {"stroke": "#aeb3b9", "stroke_width": 1.5, "fill": "none"}
    buttons += path("M186 14 h8 M190 10.5 v7 M277 14 h8", **ink) + circle(372, 14, 3.4, **ink) + path("M369 17 l6 -6", **ink)
    out.append(el("g", buttons, id=f"{dev}-buttons"))
    cx, y = W * 0.47, H * 0.86
    w = 172
    out.append(rect(cx - w / 2, y - 24, w, 48, rx=24, id=f"{dev}-recess", fill="#17181a", stroke="#0b0c0e", stroke_width=2))
    out.append(barrel(dev, "power", cx - w / 2 + 28, y, 12))
    ux = cx + 4
    out.append(port(dev, "micro-usb", (ux - 17, y - 7, 34, 14), [poly([(ux + a, y + b) for a, b in ((-15, -5), (15, -5), (15, 1), (11, 5), (-11, 5), (-15, 1))], fill="#08090a", stroke="#8d9298", stroke_width=1.5),
                                                                 rect(ux - 9, y - 1.5, 18, 2.5, fill="#8d9298")]))
    out.append(audio(dev, "audio-out", cx + w / 2 - 28, y, 10))
    return View((-4, -4, W + 8, H + 8), defs, out)


def left(dev):
    def P(px, py):
        return f"{n((px - 1890) * D / 2835)} {n((py - 400) * H / 2840)}"

    out = [path(f"M{P(3050, 610)} L{P(2250, 1580)} Q{P(1890, 2020)} {P(1890, 2320)} Q{P(1890, 2700)} {P(2150, 3000)} Q{P(2340, 3190)} {P(2640, 3200)} L{P(4260, 3240)} Z",
                id=f"{dev}-fabric", fill="#35363a", stroke="#141516", stroke_width=1.2),
           path(f"M{P(3050, 610)} L{P(3440, 410)} Q{P(3485, 395)} {P(3510, 440)} L{P(4715, 3000)} Q{P(4730, 3050)} {P(4680, 3075)} L{P(4300, 3235)} Q{P(4260, 3250)} {P(4240, 3200)} Z",
                id=f"{dev}-case", fill="#1d1f21", stroke="#0b0c0e", stroke_width=1.2),
           path(f"M{P(3510, 440)} L{P(4715, 3000)}", stroke="#3a3d41", stroke_width=3, fill="none")]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear, "left": left}
