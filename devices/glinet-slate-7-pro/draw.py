"""GL.iNet Slate 7 Pro (GL-BE10000), 130 x 36 mm.

The rear is after a photo, the top after a small picture in GL.iNet's manual.
The width includes the two folding antennas, 6 mm each.
"""

from shapes import *

W, H = 130 * MM, 36 * MM
SIDE = 24
K = (W - 2 * SIDE) / 1472


def rear(dev):
    def X(px):
        return SIDE + (px - 300) * K

    def Y(px):
        return (px - 831) * K

    defs = [gradient(f"{dev}-body", "#5b6975", "#343a40"), gradient(f"{dev}-antenna", "#3d434a", "#2a2e33")]
    out = []
    for name, x, slope in (("left", 0, 1), ("right", W - SIDE, -1)):
        low, high = (x, x + SIDE) if slope > 0 else (x + SIDE, x)
        out.append(path(f"M{n(low)} -196 Q{n(low)} -204 {n(low + slope * 8)} -204 L{n(high - slope * 6)} -204 Q{n(high)} -202 {n(high)} -194 "
                        f"L{n(high)} 128 L{n(low + slope * 10)} 128 Q{n(low)} 128 {n(low)} 116 Z",
                        id=f"{dev}-antenna-{name}", fill=f"url(#{dev}-antenna)", stroke="#17181a", stroke_width=1.2))
    r = W - SIDE
    for x in (X(400), X(1590)):
        out.append(rect(x, H - 8, 24, 8, rx=2, fill="#17181a"))
    out.append(path(f"M{SIDE} 32 L{SIDE + 24} 9 Q{SIDE + 36} 0 {SIDE + 56} 0 L{r - 56} 0 Q{r - 36} 0 {r - 24} 9 L{r} 32 "
                    f"L{r} 114 Q{r} 120 {r - 8} 126 L{r - 18} 134 Q{r - 24} 138 {r - 34} 138 L{SIDE + 34} 138 "
                    f"Q{SIDE + 24} 138 {SIDE + 18} 134 L{SIDE + 8} 126 Q{SIDE} 120 {SIDE} 114 Z",
                    id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1.5))
    out.append(path(f"M{SIDE} 79 L{n(X(440))} 82 M{n(X(1632))} 82 L{r} 79", stroke="#17181a", stroke_width=1.2, fill="none"))
    out.append(rect(X(441), Y(933), 1190 * K, 305 * K, rx=27, fill="#2f3337", stroke="#17181a", stroke_width=1.5))
    ink = "#aeb3b9"

    def both(px, y, first, second, size=8.5):
        return text(X(px), Y(y), first, size, ink) + text(X(px), Y(y + 27), second, size - 1.5, ink)

    out.append(port(dev, "pd", (X(565), Y(1055), 121 * K, 105 * K), [both(623, 1080, "PD", "5V/9V/12V"), socket(X(625), Y(1138))]))
    out.append(rect(X(848), Y(1014), 374 * K, 153 * K, fill="#e6dfd2", stroke="#17181a"))
    out.append(rect(X(907), Y(947), 82 * K, 60 * K, rx=2.5, fill="#2f86b5"))
    for name, px, tone in (("wan", 948, "#17181a"), ("lan", 1120, ink)):
        cx = X(px)
        out.append(port(dev, name, (cx - 27, Y(1014), 54, 153 * K),
                        [text(cx, Y(978), name.upper(), 9, tone), text(cx, Y(1003), "2.5G", 7.5, tone), *jack(cx, Y(1014) + 5, "up")]))
    out.append(port(dev, "data", (X(1380), Y(1065), 125 * K, 105 * K), [both(1443, 1090, "DATA", "USB 3.0"), socket(X(1443), Y(1148))]))
    return View((-4, -208, W + 8, 208 + H + 4), defs, out)


def socket(cx, cy, w=37, h=13):
    return (rect(cx - w / 2, cy - h / 2, w, h, rx=h / 2, fill="#0b0c0e", stroke="#8d9298", stroke_width=1.5)
            + rect(cx - w / 2 + 8, cy - 1.3, w - 16, 2.6, fill="#8d9298"))


def top(dev):
    k = W / 173

    def X(px):
        return (px - 630) * k

    def Y(px):
        return (px - 85) * k * 364 / 354.7

    d = 91 * MM
    defs = [gradient(f"{dev}-lid", "#5a6167", "#474e53"), gradient(f"{dev}-antenna", "#70767b", "#4a5055")]
    out = [rect(x, Y(89), SIDE - 2, Y(199) - Y(89), rx=9, id=f"{dev}-antenna-{name}", fill=f"url(#{dev}-antenna)", stroke="#17181a", stroke_width=1.2)
           for name, x in (("left", 0), ("right", W - SIDE + 2))]
    a, b = SIDE, W - SIDE
    out.append(poly([(a + 24, 0), (b - 24, 0), (b, 16), (b, d - 16), (b - 24, d), (a + 24, d), (a, d - 16), (a, 16)],
                    id=f"{dev}-case", fill=f"url(#{dev}-lid)", stroke="#17181a", stroke_width=1.5, stroke_linejoin="round"))
    out.append(rect(X(663), Y(108), 106 * k, Y(182) - Y(108), rx=14, fill="#0f1011", stroke="#2a2d31"))
    out.append(rect(X(677), Y(115), 80 * k, Y(174.5) - Y(115), id=f"{dev}-screen", fill="#2d2d2e"))
    return View((-4, -4, W + 8, d + 8), defs, out)


VIEWS = {"rear": rear, "top": top}
