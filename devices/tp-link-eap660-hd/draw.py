"""TP-Link Omada EAP660 HD (v1), 243 mm across.

After the drawings in TP-Link's installation guide. The sockets sit in the wall
of a recess, so the underside shows them edge-on.
"""

import math

from shapes import *

R = 243 * MM / 2
LINE = "#aeb3b9"


def ring(r, **kw):
    return circle(R, R, r, fill="none", **kw)


def top(dev):
    defs = [gradient(f"{dev}-lid", "#ffffff", "#eceef1")]
    k = R / 405
    out = [circle(R, R, R, id=f"{dev}-case", fill=f"url(#{dev}-lid)", stroke=LINE, stroke_width=1.5),
           ring(R - 5, stroke="#d9dde2", stroke_width=2),
           circle(R, R, 146 * k, fill="#f4f5f7", stroke="#c9ced4", stroke_width=2),
           text(R, R + 14, "tp-link", 44, "#8d9298", font_weight="bold"),
           rect(R - 9, 836, 18, 5, rx=2.5, id=f"{dev}-led", fill="#4fb3ef")]
    return View((-4, -4, 2 * R + 8, 2 * R + 8), defs, out)


def bottom(dev):
    k = R / 420

    def X(px):
        return R + (px - 480) * k

    def Y(px):
        return R + (px - 503) * k

    def pts(*pairs):
        return [(X(a), Y(b)) for a, b in pairs]

    defs = [gradient(f"{dev}-body", "#ffffff", "#eceef1")]
    out = [circle(R, R, R, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=LINE, stroke_width=1.5),
           ring(R - 6, stroke="#d1d5da", stroke_width=6)]
    # 100 slots; the ones above the recess are short.
    slots = ""
    for i in range(100):
        a = math.radians(i * 3.6 + 1.8)
        inner = 370 if abs(i * 3.6 + 1.8 - 180) > 161 else 326
        along, across = (math.sin(a), -math.cos(a)), (math.cos(a), math.sin(a))
        corners = [(r * k, w * k) for r, w in ((409, -4.8), (409, 4.8), (inner, 2.5), (inner, -2.5))]
        slots += poly([(R + r * along[0] + w * across[0], R + r * along[1] + w * across[1]) for r, w in corners], fill="#59636e")
    out.append(el("g", slots, id=f"{dev}-vents"))
    out.append(ring(300 * k, stroke="#c3c7cc", stroke_width=4))
    out += [ring(r * k, stroke="#d1d5da", stroke_width=2) for r in (231, 200)]
    hub = "".join(rect(X(x), Y(y), w * k, h * k, rx=3, fill="#e3e6ea", stroke=LINE)
                  for x, y, w, h in ((308, 474, 40, 56), (612, 474, 40, 56), (448, 635, 57, 40)))
    out.append(hub + circle(R, R, 157 * k, fill="#f4f5f7", stroke=LINE))
    out.append(el("g", "".join(circle(X(x), Y(y), 9 * k, fill="#d1d5da", stroke="#8d9298")
                               for x, y in ((293, 309), (682, 309), (293, 709), (682, 709))), id=f"{dev}-screws"))
    # The recess with the cable outlet at the top.
    a, b = pts((343, 166), (615, 166))
    side = pts((601, 205), (594, 369), (361, 369), (354, 205))
    out.append(path(f"M{n(a[0])} {n(a[1])} Q{n(R)} {n(Y(107))} {n(b[0])} {n(b[1])} "
                    + " ".join(f"L{n(x)} {n(y)}" for x, y in side) + " Z",
                    id=f"{dev}-recess", fill="#e9ebee", stroke="#8d9298", stroke_width=1.5, stroke_linejoin="round"))
    out.append(rect(X(362), Y(361), 232 * k, 8 * k, fill="#c9ced4"))

    def label(px, s, size=9):
        x, y = X(px), Y(346)
        return text(x, y, s, size, "#59636e", transform=f"rotate(180 {n(x)} {n(y)})")

    out.append(port(dev, "eth", (X(376), Y(341), 54 * k, 29 * k),
                    [label(403, "2.5G ETH(PoE)", 8), rect(X(380), Y(362), 45 * k, 6 * k, rx=2, fill="#0b0c0e")]))
    out.append(port(dev, "dc", (X(500), Y(341), 44 * k, 29 * k),
                    [label(522, "12V 2A", 8), rect(X(506), Y(362), 33 * k, 6 * k, rx=3, fill="#0b0c0e")]))
    out.append(el("g", label(573, "RESET", 8) + rect(X(568), Y(363.5), 10 * k, 3 * k, rx=1.5, fill="#2a2d31"), id=f"{dev}-reset"))
    return View((-4, -4, 2 * R + 8, 2 * R + 8), defs, out)


VIEWS = {"top": top, "bottom": bottom}
