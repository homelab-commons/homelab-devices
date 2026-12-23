"""Aqara Motion Sensor P1 RTCGQ14LM, 33.1 x 33.1 x 41.6 mm, on its stand.

After Aqara's product pictures.
"""

from shapes import *

LINE = {"stroke": "#9a9da2", "stroke_width": 1.2}


def front(dev):
    def X(px):
        return (px - 40) * 0.342

    def Y(px):
        return (px - 64) * 0.3375

    def box(a, b, c, d, **kw):
        return rect(X(a), Y(b), X(c) - X(a), Y(d) - Y(b), **{"fill": "#f4f5f6", **LINE, **kw})

    defs = [gradient(f"{dev}-lens", "#c9ccd0", "#eef0f1")]
    stand = box(207, 620, 259, 730, rx=5) + box(192, 578, 275, 628, rx=4) + \
        poly([(X(a), Y(b)) for a, b in ((158, 752), (310, 752), (366, 910), (100, 910))], fill="#f4f5f6", **LINE) + \
        box(186, 715, 242, 830, rx=9) + box(44, 905, 423, 975, rx=6)
    out = [el("g", stand, id=f"{dev}-stand"), box(82, 550, 385, 577, rx=3, fill="#cfd2d5"),
           box(40, 64, 427, 557, rx=14, id=f"{dev}-case"),
           path(f"M0 {n(Y(116))} Q{n(X(233))} {n(Y(135))} {n(X(427))} {n(Y(116))}", fill="none", **LINE),
           box(62, 130, 405, 385, rx=8, fill=f"url(#{dev}-lens)", id=f"{dev}-lens-window"),
           box(142, 100, 181, 120, rx=3.4, id=f"{dev}-light-sensor", fill="#e1e3e5"),
           text(X(165), Y(478), "Aqara", 17, "#9a9da2")]
    return View((-4, -4, n_(X(427)) + 8, Y(975) + 8), defs, out)


def right(dev):
    def X(px):
        return (px - 467) * 0.48

    def Y(px):
        return (px - 5) * 0.4555

    def box(a, b, c, d, **kw):
        return rect(X(a), Y(b), X(c) - X(a), Y(d) - Y(b), **{"fill": "#f4f5f6", **LINE, **kw})

    defs = [gradient(f"{dev}-lens-side", "#c9ccd0", "#eef0f1")]
    stand = box(602, 455, 645, 540, rx=5) + box(590, 385, 655, 458, rx=4) + \
        poly([(X(a), Y(b)) for a, b in ((570, 525), (665, 525), (692, 702), (548, 702))], fill="#f4f5f6", **LINE) + \
        box(470, 700, 765, 733, rx=5)
    out = [el("g", stand, id=f"{dev}-stand"), box(490, 368, 722, 390, rx=3, fill="#cfd2d5"),
           box(467, 5, 743, 370, rx=14, id=f"{dev}-case"),
           path(f"M0 {n(Y(48))} H{n(X(590))} Q{n(X(600))} {n(Y(50))} {n(X(600))} {n(Y(62))} V{n(Y(232))} Q{n(X(600))} {n(Y(248))} {n(X(585))} {n(Y(248))} H0",
                fill="#e6e8ea", **LINE),
           box(483, 55, 590, 240, rx=6, fill=f"url(#{dev}-lens-side)", id=f"{dev}-lens-window")]
    return View((-4, -4, X(765) + 8, Y(733) + 8), defs, out)


def n_(v):
    return round(v, 2)


VIEWS = {"front": front, "right": right}
