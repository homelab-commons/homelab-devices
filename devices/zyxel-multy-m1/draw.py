"""Zyxel Multy M1 (WSM20), 133 x 66 x 192 mm, on its foot.

The ports are on the narrow rear edge, after Zyxel's user guide; the front with
the LED strip and the left side are after pictures in Zyxel's data sheet, which
show them small or at an angle.
"""

from shapes import *


def rear(dev):
    k = 192 * MM / 404

    def X(px):
        return (px - 187) * k

    def Y(px):
        return (px - 222) * k

    line, ink = "#9aa0a6", "#59636e"
    defs = [gradient(f"{dev}-body", "#ffffff", "#e3e6ea")]

    def shell(sign):
        """One half of the case, mirrored at the middle axis x = 256."""
        def P(dx, y):
            return f"{n(X(256 + sign * dx))} {n(Y(y))}"
        return path(f"M{P(28, 223)} C{P(44, 240)} {P(50, 290)} {P(50, 340)} V{n(Y(500))} C{P(50, 560)} {P(42, 600)} {P(28, 607)} Z",
                    fill=f"url(#{dev}-body)", stroke=line, stroke_width=1.5)

    out = [path(f"M{n(X(187))} {n(Y(620))} Q{n(X(256))} {n(Y(600))} {n(X(325))} {n(Y(620))} V{n(Y(626))} H{n(X(187))} Z", fill="#e3e6ea", stroke=line, stroke_width=1.5),
           rect(X(231), Y(232), 50 * k, 376 * k, rx=4, id=f"{dev}-case", fill="#f4f5f7", stroke=line, stroke_width=1.5),
           shell(-1), shell(1), path(f"M{n(X(231))} {n(Y(332))} H{n(X(281))} M{n(X(231))} {n(Y(572))} H{n(X(281))}", stroke=line, stroke_width=1.5),
           circle(X(256), Y(350), 10 * k, fill="#ffffff", stroke=line, stroke_width=2, id=f"{dev}-led-button"),
           circle(X(258), Y(376), 6 * k, fill="#ffffff", stroke=line) + circle(X(258), Y(376), 4, fill=ink, id=f"{dev}-reset"),
           rect(X(238), Y(393), 29 * k, 132 * k, rx=2, fill="#d1d5da", stroke=line)]

    def label(y, s):
        x = X(274)
        return el("g", text(0, 3, s, 8, ink), transform=f"translate({n(x)} {n(Y(y))}) rotate(-90)")

    out += [label(350, "LED ON/OFF"), label(376, "RESET"), label(549, "POWER")]
    for name, y, s in (("lan1", 411, "LAN1"), ("lan2", 443, "LAN2"), ("lan3", 475, "LAN3"), ("wan", 507, "WAN/LAN4")):
        cx, cy = X(252.5), Y(y)
        turned = el("g", "".join(jack(0, -19, "up")), transform=f"translate({n(cx)} {n(cy)}) rotate(-90)")
        out.append(port(dev, name, "1G", (cx - 23, cy - 26, 46, 52), [turned]) + label(y, s))
    px, py = X(240), Y(537)
    out.append(port(dev, "power", "12 V DC", (px, py, 27 * k, 23 * k),
                    [rect(px, py, 27 * k, 23 * k, fill="#2a2d31", stroke=line), circle(X(252), Y(548.5), 15, fill="#0b0c0e", stroke="#6b7076"),
                     circle(X(252), Y(548.5), 3.5, fill="#c9ccd1")]))
    return View((-4, -4, 138 * k + 8, 404 * k + 8), defs, out)


def front(dev):
    """The narrow edge with the LED strip."""
    w, h, mid = 264, 768, 132
    line = "#9aa0a6"
    defs = [gradient(f"{dev}-body", "#ffffff", "#e3e6ea")]
    out = [path(f"M0 {h - 14} Q{mid} {h - 52} {w} {h - 14} V{h} H0 Z", fill="#e3e6ea", stroke=line, stroke_width=1.5),
           path(f"M{mid - 58} 0 H{mid + 58} C{mid + 88} 30 {mid + 96} 130 {mid + 96} 230 V520 C{mid + 96} 640 {mid + 80} 720 {mid + 54} 732 "
                f"H{mid - 54} C{mid - 80} 720 {mid - 96} 640 {mid - 96} 520 V230 C{mid - 96} 130 {mid - 88} 30 {mid - 58} 0 Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=line, stroke_width=1.5),
           path(f"M{mid - 50} 2 C{mid - 62} 160 {mid - 62} 580 {mid - 48} 730 M{mid + 50} 2 C{mid + 62} 160 {mid + 62} 580 {mid + 48} 730",
                fill="none", stroke="#c9ced4", stroke_width=1.5),
           rect(mid - 5, 190, 10, 330, rx=5, fill="#3ecf6e", stroke="#2ba455", id=f"{dev}-led")]
    return View((-4, -4, w + 8, h + 8), defs, out)


def left(dev):
    """The broad side with the WPS button; the front is at the viewer's left."""
    w, h, line = 532, 768, "#9aa0a6"
    defs = [gradient(f"{dev}-body", "#ffffff", "#e3e6ea")]
    out = [path(f"M60 {h - 14} Q{w / 2} {h - 44} {w - 60} {h - 14} V{h} H60 Z", fill="#e3e6ea", stroke=line, stroke_width=1.5),
           rect(0, 0, w, 732, rx=92, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=line, stroke_width=1.5),
           rect(14, 10, w - 28, 712, rx=82, fill="none", stroke="#d5d8dc", stroke_width=1.5),
           rect(58, 600, 40, 40, rx=12, fill="#f4f5f7", stroke="#c3c7cc", stroke_width=1.5, id=f"{dev}-wps") + circle(78, 620, 8, fill="none", stroke="#b4b8bd", stroke_width=1.5),
           text(w - 60, 634, "ZYXEL", 32, "#b4b8bd", "end", font_weight="bold")]
    return View((-4, -4, w + 8, h + 8), defs, out)


VIEWS = {"front": front, "left": left, "rear": rear}
