"""Ricoh ScanSnap iX1600, closed, 292 x 161 x 152 mm.

The outline and the rear follow the drawing in the maker's manual.
"""

from shapes import *

W, H = 292 * MM, 152 * MM
K = W / 260


def X(px):
    return (px - 1.7) * K


def Y(px):
    return (px - 1) * H / 136.5


def outline(dev):
    pts = [(20, 1), (243, 1), (247, 10), (251, 13), (261.7, 34), (250, 135), (247, 137.5), (16, 137.5), (13, 135), (1.7, 34), (12, 13), (16, 10)]
    return poly([(X(a), Y(b)) for a, b in pts], id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#8d9298", stroke_width=2, stroke_linejoin="round")


def edge(points, **kw):
    kw = {"stroke": "#a3a8ad", "stroke_width": 2, "fill": "none", **kw}
    return path("M" + " L".join(f"{n(X(a))} {n(Y(b))}" for a, b in points), **kw)


def front(dev):
    defs = [gradient(f"{dev}-body", "#fbfbfc", "#d9dcdf")]
    c = X(131.7)
    out = [outline(dev), path(f"M{n(X(5))} {n(Y(62))} Q{n(c)} {n(Y(86))} {n(X(258.4))} {n(Y(62))}", id=f"{dev}-lid", fill="none", stroke="#8d9298", stroke_width=3),
           text(c, Y(38), "ScanSnap", 32, "#a3a8ad", font_style="italic", font_weight="bold")]
    out.append(poly([(X(28), Y(100)), (X(235), Y(100)), (X(235), Y(111)), (X(28), Y(111))], id=f"{dev}-slot", fill="#aeb3b9", stroke="#8d9298", stroke_width=1.5))
    out += [rect(X(p), Y(102), 26 * K, 16, fill="#4a4d52") for p in (90, 147)]
    out.append(poly([(X(a), Y(b)) for a, b in ((30, 111), (54, 111), (72, 117), (191, 117), (209, 111), (233, 111), (233, 137), (30, 137))],
                    id=f"{dev}-tray", fill="#eceef0", stroke="#8d9298", stroke_width=1.8, stroke_linejoin="round"))
    out.append(edge([(73, 137), (73, 124), (103, 124), (103, 120), (160, 120), (160, 124), (190, 124), (190, 137)]))
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    defs = [gradient(f"{dev}-body", "#fbfbfc", "#dcdfe2")]
    out = [outline(dev), edge([(20, 2), (8, 28), (9, 60), (19, 137)]), edge([(243, 2), (255.4, 28), (254.4, 60), (244.4, 137)])]
    out += [edge([(a, y), (263.4 - a, y)]) for a, y in ((11, 24), (9, 57), (10, 69.5))]
    slots = "".join(rect(X(23), Y(y), 218 * K, 8, rx=2, fill="#5a5e64") for y in (127, 131))
    out.append(el("g", slots, id=f"{dev}-vents"))
    out.append(rect(X(233), Y(126.4), 14, 10, rx=2, id=f"{dev}-lock", fill="#0b0c0e", stroke="#8d9298"))
    # The USB 3 type B socket behind its sliding cover, shown open.
    x, y, w, h = X(116), Y(105), 15.5 * K, 16.5 * K
    cx, cy = x + w / 2, y + h / 2
    socket = [(-13, 20), (-13, -6), (-9, -10), (-9, -20), (9, -20), (9, -10), (13, -6), (13, 20)]
    out.append(port(dev, "usb-b", (x, y, w, h), [rect(x, y, w, h, rx=5, fill="#c9ccd0", stroke="#8d9298", stroke_width=1.8),
                                                 poly([(cx + a, cy + b) for a, b in socket], fill="#0b0c0e", stroke="#8d9298", stroke_width=2),
                                                 rect(cx - 7, cy - 1, 14, 14, fill="#2f6fd6"), rect(cx - 5, cy - 16, 10, 4, fill="#2f6fd6")]))
    x, y, w, h = X(157), Y(108), 17 * K, 14 * K
    out.append(port(dev, "power", (x, y, w, h), [rect(x, y, w, h, rx=h / 2, fill="#c9ccd0", stroke="#8d9298", stroke_width=1.8),
                                                 circle(x + w / 2, y + h / 2, 17, fill="#17181a"), circle(x + w / 2, y + h / 2, 4, fill="#c9ccd0")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
