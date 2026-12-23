"""SONOFF TX Ultimate T5-86, 86 x 86 x 39 mm, the four gang version.

After SONOFF's front and rear drawing.
"""

from shapes import *

W = 86 * MM
K = W / 335
INK = "#55585d"
LINE = "#8d9298"


def front(dev):
    def X(px):
        return (px - 13) * K

    out = [rect(0, 0, W, W, rx=9, id=f"{dev}-case", fill="#2b2d30", stroke="#141517", stroke_width=2)]
    out += [rect(X(x), 1.5, 1.4, W - 3, fill="#55595f") for x in (97, 180, 264)]
    marks = "".join(rect(X(x) - 0.8, 310 * K, 1.6, 16 * K, rx=0.8, fill="#e8eaed") for x in (55, 141, 224, 305))
    out.append(el("g", marks, id=f"{dev}-leds"))
    return View((-4, -4, W + 8, W + 8), [], out)


def rear(dev):
    def X(px):
        return (px - 526) * K

    def Y(px):
        return (px - 17) * K

    def box(a, b, c, d, **kw):
        return rect(X(a), Y(b), (c - a) * K, (d - b) * K, **kw)

    out = [box(526, 17, 861, 352, rx=9, id=f"{dev}-case", fill="#3a3d41", stroke="#141517", stroke_width=2),
           box(537, 29, 849, 341, rx=3, fill="#e9eaeb", stroke=LINE)]
    out += [circle(X(x), Y(y), 7 * K, fill="#fff", stroke=LINE) for x in (554, 834) for y in (42, 327)]
    for x in (595, 760):
        for y in (53, 295):
            out.append(box(x, y, x + 30, y + 18, rx=2, fill="#c4c7ca", stroke=LINE))
    out += [box(a, b, a + c, b + d, rx=7 * K, fill="#fff", stroke=LINE)
            for a, b, c, d in ((682, 60, 18, 17), (682, 294, 18, 17), (569, 172, 16, 26), (801, 172, 16, 26))]
    case = [(636, 88), (746, 88), (775, 112), (775, 268), (755, 288), (626, 288), (606, 268), (606, 112)]
    out.append(poly([(X(a), Y(b)) for a, b in case], id=f"{dev}-module", fill="#f4f5f4", stroke="#6b7076", stroke_width=1.5))
    for name, x, y, label in (("l4", 623, 130, "L4"), ("l3", 651, 116, "L3"), ("l2", 679, 116, "L2"),
                              ("l1", 707, 116, "L1"), ("l", 735, 116, "L"), ("n", 763, 130, "N")):
        r = 12.5 * K
        out.append(port(dev, name, (X(x) - r, Y(y) - r, 2 * r, 2 * r),
                        [circle(X(x), Y(y), r, fill="#c4c7ca", stroke="#6b7076"), screw(X(x), Y(y), 8.5 * K)]))
        out.append(text(X(x), Y(152 if name in ("l4", "n") else 141), label, 7, INK))
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front, "rear": rear}
