"""Sipeed NanoKVM Go+, about 45 x 40 x 15 mm.

After Sipeed's three-view drawing of the NanoKVM Go, scaled to a width of 45 mm.
"""

from shapes import *

W = 45 * MM
K = W / 418
D, H = 354 * K, 150 * K


def X(px):
    return (px - 130) * K


def front(dev):
    def Y(px):
        return (px - 610) * K

    defs = [gradient(f"{dev}-body", "#3a3c3f", "#26282a")]
    out = [path(f"M{n(X(138.5))} {n(Y(623))} Q{n(X(150))} 0 {n(X(176))} 0 H{n(X(502))} Q{n(X(528))} 0 {n(X(539.5))} {n(Y(623))} Z",
                fill="#101112", stroke="#0b0c0e"),
           rect(0, Y(622), W, 138 * K, rx=3, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1)]
    ink = "#d5d8dc"
    x, y = X(262), Y(717)
    bolt = [(1, 0), (0.2, 6), (4.6, 6), (-3.8, 17.5), (-1.2, 9.6), (-6.4, 9.6)]
    out.append(usb_c(dev, "power", X(263), Y(676), 36, 14))
    out.append(poly([(x + a * 0.9, y + b * 0.9) for a, b in bolt], fill=ink))
    out.append(usb_c(dev, "data", X(415), Y(675), 36, 14))
    out.append(rect(X(406), Y(718.5), 18 * K, 14 * K, rx=1.2, fill="none", stroke=ink, stroke_width=1.2)
               + rect(X(410), Y(735), 10 * K, 1.2, fill=ink) + rect(X(415) - 0.6, Y(732), 1.2, 1.5, fill=ink))
    out.append(circle(X(339), Y(711), 2.5, id=f"{dev}-hole", fill="#0b0c0e", stroke="#6b7076", stroke_width=0.6))
    return View((-4, -4, W + 8, H + 8), defs, out)


def top(dev):
    defs = []
    out = [rect(0, 0, W, D, rx=35, id=f"{dev}-case", fill="#2f3133", stroke="#0b0c0e", stroke_width=1),
           rect(8.5 * K, 8.5 * K, W - 17 * K, D - 17 * K, rx=31, fill="#0d0e0f", stroke="#4a4d52", stroke_width=0.8),
           rect(X(175), (125 - 80) * K, 328 * K, 264 * K, rx=15, id=f"{dev}-screen", fill="#17191b", stroke="#26282b", stroke_width=0.8)]
    return View((-4, -4, W + 8, D + 8), defs, out)


VIEWS = {"front": front, "top": top}
