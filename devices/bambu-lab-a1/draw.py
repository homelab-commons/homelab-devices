"""Bambu Lab A1, 465 x 410 x 430 mm.

The front after a straight product picture, the rear after pictures taken at an angle.
"""

from shapes import *

W, H = 465 * MM, 430 * MM
KX, KY = W / 445, H / 421
LIGHT, GREY, DARK = "#d3d4d7", "#a9abb0", "#4a4b50"


def X(px):
    return (px - 228) * KX


def Y(py):
    return (py - 287) * KY


def box(a, b, c, d, **kw):
    return rect(X(a), Y(b), (c - a) * KX, (d - b) * KY, **kw)


def frame(dev):
    edge = {"stroke": "#6b7076", "stroke_width": 2}
    return "".join([box(262, 288, 610, 304, fill=LIGHT, **edge), box(260, 304, 304, 635, fill=GREY, **edge), box(568, 304, 612, 640, fill=GREY, **edge),
                    *(box(a, 287, a + 44, 306, rx=8, fill=DARK) for a in (260, 568)), *(box(a, 633, a + 44, 686, rx=8, fill=DARK) for a in (260, 568))])


def gantry():
    edge = {"stroke": "#6b7076", "stroke_width": 2}
    return "".join([box(236, 354, 640, 376, fill=LIGHT, **edge), box(228, 350, 248, 378, rx=8, fill=DARK), box(230, 376, 243, 417, rx=6, fill="#77797e"), box(240, 403, 277, 418, rx=6, fill=DARK),
                    box(622, 335, 663, 387, rx=10, fill=LIGHT, **edge)])


def front(dev):
    edge = {"stroke": "#6b7076", "stroke_width": 2}
    out = [path(f"M{n(X(655))} {n(Y(385))} C{n(X(652))} {n(Y(500))} {n(X(673))} {n(Y(520))} {n(X(673))} {n(Y(610))} Q{n(X(673))} {n(Y(685))} {n(X(605))} {n(Y(685))}", id=f"{dev}-cable", stroke="#17181a", stroke_width=20, fill="none"),
           el("g", frame(dev), id=f"{dev}-frame"),
           path(f"M{n(X(432))} {n(Y(265))} C{n(X(440))} {n(Y(120))} {n(X(640))} {n(Y(115))} {n(X(651))} {n(Y(336))}", id=f"{dev}-tube", stroke="#55575b", stroke_width=11, fill="none"),
           el("g", gantry() + "".join(circle(X(px), Y(365), 6, fill=DARK) for px in range(266, 620, 23)) + text(X(655), Y(355), "A1", 34, "#3a3c3f"), id=f"{dev}-gantry"),
           el("g", box(424, 261, 438, 310, rx=4, fill=LIGHT, **edge) + box(406, 380, 458, 398, rx=6, fill="#77797e") + box(420, 380, 443, 402, rx=6, fill="#17181a") + box(406, 309, 458, 381, rx=8, fill=LIGHT, **edge)
              + circle(X(437), Y(342), 46, fill="#26282b") + circle(X(437), Y(342), 18, fill="#8d9298") + text(X(432), Y(369), "Bambu Lab", 26, "#55575b"), id=f"{dev}-toolhead"),
           box(302, 695, 562, 708, rx=8, fill="#17181a"),
           box(350, 636, 516, 654, fill="#26282b"),
           box(308, 624, 556, 638, rx=6, fill=LIGHT, **edge),
           box(312, 607, 556, 627, rx=4, id=f"{dev}-bed", fill="#55575b"),
           box(284, 639, 578, 699, rx=24, id=f"{dev}-base", fill=LIGHT, **edge),
           box(525, 680, 537, 683, id=f"{dev}-card-slot", fill="#17181a"),
           path(f"M{n(X(578))} {n(Y(672))} L{n(X(598))} {n(Y(645))}", stroke=GREY, stroke_width=26, fill="none"),
           box(563, 602, 646, 651, rx=14, id=f"{dev}-screen", fill="#17181a", stroke="#c4c6c8", stroke_width=5), box(573, 611, 636, 641, fill="#1b2f3f")]
    return View((-8, Y(150), W + 16, H - Y(150) + 8), [], out)


def rear(dev):
    edge = {"stroke": "#6b7076", "stroke_width": 2}
    mirror = f"translate({n(W)} 0) scale(-1 1)"
    out = [el("g", el("g", gantry(), id=f"{dev}-gantry") + el("g", box(410, 309, 454, 381, rx=8, fill=LIGHT, **edge) + box(406, 381, 458, 398, rx=6, fill="#26282b"), id=f"{dev}-toolhead")
              + el("g", frame(dev), id=f"{dev}-frame") + box(302, 695, 562, 708, rx=8, fill="#17181a") + box(312, 610, 556, 624, id=f"{dev}-bed", fill="#a58a5c") + box(308, 624, 556, 636, fill=LIGHT, **edge)
              + box(284, 639, 578, 699, rx=24, id=f"{dev}-base", fill=LIGHT, **edge), transform=mirror)]
    a, w = W - X(578), 294 * KX
    y = Y(669)
    for name, f in (("socket-left", 0.19), ("socket-right", 0.29)):
        x = a + w * f
        out.append(port(dev, name, (x - 19, y - 24, 38, 48), [rect(x - 17, y - 10, 34, 32, rx=2, fill="#17181a", stroke="#77797c"), rect(x - 8, y - 22, 16, 14, fill="#17181a")]))
    out.append(circle(a + w * 0.55, y, 46, id=f"{dev}-cable-cover", fill="#e3e4e6", stroke="#a9abb0", stroke_width=2))
    out.append(circle(a + w * 0.64, y, 32, id=f"{dev}-bed-cable", fill="#17181a"))
    x = a + w * 0.72
    out.append(rect(x, y - 54, 196, 108, rx=8, id=f"{dev}-inlet-block", fill="#17181a"))
    out.append(port(dev, "power", (x + 8, y - 48, 88, 96), [poly([(x + 12, y - 28), (x + 34, y - 46), (x + 92, y - 46), (x + 92, y + 46), (x + 34, y + 46), (x + 12, y + 28)], fill="#08090a", stroke="#6b7076", stroke_width=2),
                                                         *(rect(x + p, y + q - 4, 22, 8, fill="#c4c6c8") for p, q in ((58, -26), (58, 26), (34, 0)))]))
    out.append(el("g", rect(x + 126, y - 40, 52, 80, rx=4, fill="#26282b", stroke="#4a4d52", stroke_width=2) + path(f"M{n(x + 152)} {n(y - 26)} v16", stroke="#e8eaed", stroke_width=3) + circle(x + 152, y + 18, 8, fill="none", stroke="#e8eaed", stroke_width=3), id=f"{dev}-switch"))
    return View((-8, -8, W + 16, H + 16), [], out)


VIEWS = {"front": front, "rear": rear}
