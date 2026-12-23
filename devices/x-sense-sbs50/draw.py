"""X-Sense SBS50 base station, 90 x 90 x 26 mm.

After The Gadgeteer's photos.
"""

from shapes import *

W, H = 90 * MM, 26 * MM
K = W / 1034


def top(dev):
    k = W / 714

    def X(px):
        return (px - 248) * k

    def Y(px):
        return (px - 198) * W / 684

    c, r = W / 2, 84
    defs = [gradient(f"{dev}-body", "#f4f4f5", "#e2e3e6")]
    out = [path(f"M{r} 5 Q{c} -5 {W - r} 5 Q{W - 12} 12 {W - 5} {r} Q{W + 5} {c} {W - 5} {W - r} Q{W - 12} {W - 12} {W - r} {W - 5} "
                f"Q{c} {W + 5} {r} {W - 5} Q12 {W - 12} 5 {W - r} Q-5 {c} 5 {r} Q12 12 {r} 5 Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#a3a8ad", stroke_width=1.2)]
    marks = "".join(path(f"M{n(c + a * 105)} {n(c + b * 105)} L{n(c + a * 140)} {n(c + b * 140)}", stroke="#b4b8bd", stroke_width=3, stroke_linecap="round")
                    for a in (-1, 1) for b in (-1, 1))
    out.append(el("g", marks, id=f"{dev}-marks"))
    out.append(text(c, Y(507) + 11, "X", 32, "#8d9298", font_weight="bold") + text(c, Y(774), "X-SENSE", 14, "#8d9298", font_weight="bold"))
    return View((-4, -4, W + 8, W + 8), defs, out)


def rear(dev):
    def X(px):
        return (px - 58) * K

    def Y(px):
        return (px - 105) * H / 309

    defs = [gradient(f"{dev}-body", "#f4f4f5", "#cfd1d5")]
    b = Y(396)
    out = [rect(x, b - 3, 80 * K, H - b + 3, rx=3, fill="#b4b8bd") for x in (X(276), W - X(356))]
    out.append(path(f"M0 {n(Y(190))} Q8 {n(Y(145))} 70 6 Q{W / 2} -6 {W - 70} 6 Q{W - 8} {n(Y(145))} {W} {n(Y(190))} Q{W - 6} {n(Y(345))} {W - 62} {n(b - 3)} "
                    f"Q{W / 2} {n(b + 3)} 62 {n(b - 3)} Q6 {n(Y(345))} 0 {n(Y(190))} Z", id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#a3a8ad", stroke_width=1.2))
    out.append(path(f"M1 {n(Y(184))} Q14 {n(Y(155))} 70 {n(Y(152))} Q{W / 2} {n(Y(140))} {W - 70} {n(Y(152))} Q{W - 14} {n(Y(155))} {W - 1} {n(Y(184))}", fill="none", stroke="#a3a8ad", stroke_width=1.2))
    out.append(rect(X(206), Y(216), 146 * K, 66 * K, rx=9, id=f"{dev}-button-pair", fill="#eceef0", stroke="#8d9298", stroke_width=1.2))
    out.append(rect(X(446), Y(190), 297 * K, 128 * K, rx=5, fill="#dcdee1", stroke="#a3a8ad") + rect(X(450), Y(192), 289 * K, 10, rx=3, fill="#aeb3b9"))
    out.append(usb_c(dev, "usb-c", X(592), Y(262), 113 * K, 38 * K))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"top": top, "rear": rear}
