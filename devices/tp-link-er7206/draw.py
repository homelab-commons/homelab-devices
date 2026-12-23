"""TP-Link Omada ER7206 (v1), 226 x 35 mm.

After TP-Link's product photos.
"""

from shapes import *

W, H = 226 * MM, 35 * MM
K = W / 871


def X(px):
    return (px - 65) * K


def Y(px):
    return (px - 493) * H / 134


def case(dev):
    defs = [gradient(f"{dev}-body", "#55585c", "#3f4246")]
    return defs, [rect(0, 0, W, H, rx=3, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1.5),
                  rect(1, 1, W - 2, 4, rx=2, fill="#7a7e83"), rect(1, H - 5, W - 2, 4, rx=2, fill="#232528")]


def front(dev):
    defs, out = case(dev)
    out.append(text(X(76), Y(526), "tp-link", 20, "#fff", "start", font_weight="bold")
               + text(X(76), Y(591), "ER7206", 12, "#fff", "start", font_weight="bold")
               + text(X(76), Y(613), "Omada Gigabit VPN Router", 10.5, "#fff", "start"))
    leds = text(X(237), Y(566), "PWR", 11, anchor="end") + text(X(237), Y(590), "SYS", 11, anchor="end")
    for name, x, y in (("pwr", 247, 565), ("sys", 247, 589), ("sfp", 292, 589)):
        leds += rect(X(x) - 8, Y(y) - 4, 16, 8, id=f"{dev}-led-{name}", fill="#4fa57c", stroke="#1d1f22", stroke_width=0.8)
    out.append(el("g", leds + text(X(294), Y(613), "SFP WAN", 10), id=f"{dev}-leds"))

    x, y, w, h = X(333), Y(561), 56 * K, 40 * H / 134
    out.append(port(dev, "sfp-wan", (x, y, w, h),
                    [rect(x, y, w, h, rx=1.5, fill="#0b0c0e", stroke="#c9ccd0", stroke_width=2),
                     rect(x + 8, y + 9, w - 16, h - 18, fill="#1d1f22"), rect(x + w / 2 - 9, y + h - 5, 18, 3, fill="#c9ccd0"),
                     text(x + w / 2, Y(613), "SFP WAN", 10)]))
    out.append(rect(X(429), Y(549), 312 * K, 51 * H / 134, fill="#d5d8dc", stroke="#17181a"))
    out.append(text(X(741), Y(541.5), "Link/Act", 7.5, anchor="end"))
    for i, (name, over) in enumerate((("wan1", "WAN"), ("wan-lan2", "WAN/LAN"), ("wan-lan3", "WAN/LAN"), ("lan4", "LAN"), ("lan5", "LAN"))):
        cx = X((461.5, 525, 586, 647, 708)[i])
        out.append(port(dev, name, (cx - 29, Y(549), 58, 51 * H / 134),
                        [text(cx, Y(526), over, 10.5), text(cx, Y(613), i + 1, 11), *jack(cx, Y(549) + 8, "up", ("#9fe08a", "#f0ead9"))]))
    out.append(el("g", circle(X(778), Y(588), 5.5, fill="#0b0c0e", stroke="#6b7076") + text(X(777), Y(613), "Reset", 10.5), id=f"{dev}-reset"))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    defs, out = case(dev)

    def R(px):  # The rear photo sits 3 px higher.
        return Y(px + 3)

    out.append(el("g", rect(X(141), R(536), 18 * K, 34 * K, rx=9, fill="#0b0c0e", stroke="#8d9298", stroke_width=1.5)
                  + rect(X(146), R(588), 8 * K, 8 * K, rx=1, fill="none", stroke="#e8eaed", stroke_width=1.4)
                  + path(f"M{n(X(147.5))} {n(R(588))} v-3 a2.6 2.6 0 0 1 5.2 0 v3", fill="none", stroke="#e8eaed", stroke_width=1.4), id=f"{dev}-lock"))
    x, y = X(666), R(553)
    ground = "".join(path(d, stroke="#e8eaed", stroke_width=1.3, fill="none") for d in
                     (f"M{n(x)} {n(R(583))} v9 M{n(x - 6)} {n(R(583) + 9)} h12 m0 0 l-3 6 m-3 -6 l-3 6 m-3 -6 l-3 6",))
    out.append(el("g", circle(x, y, 19 * K, fill="#d5d8dc", stroke="#1b1d20") + circle(x, y, 12, fill="#aeb3b9", stroke="#6b7076")
                  + rect(x - 8, y - 1.5, 16, 3, fill="#4a4d52") + rect(x - 1.5, y - 8, 3, 16, fill="#4a4d52") + ground, id=f"{dev}-ground"))
    # IEC 60320 C6, three round pins in a clover.
    bx, by, bw, bh = X(740), R(528), 83 * K, 63 * H / 134
    holes = [(781, 552), (763, 568), (800, 568)]
    out.append(port(dev, "power", (bx, by, bw, bh),
                    [rect(bx, by, bw, bh, rx=9, fill="#26282b", stroke="#8d9298", stroke_width=1.2),
                     *(circle(X(a), R(b), 17.5, fill="#0b0c0e") for a, b in holes),
                     *(circle(X(a), R(b), 3.6, fill="#c9ccd0") for a, b in holes),
                     text(X(780), R(608), "100-240V~50/60Hz 0.2A", 11)]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
