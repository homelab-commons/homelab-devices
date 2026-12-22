"""Telekom Glasfaser-Modem 2, 115 x 115 x 30 mm.

After the drawings in Telekom's manual; the colour is from the product photo.
The T logo on the lid is left out.
"""

from shapes import *


def rear(dev):
    k = 115 * MM / 465

    def X(px):
        return (px - 430) * k

    def Y(px):
        return (px - 778) * k

    defs = [gradient(f"{dev}-body", "#3a3c40", "#222326")]
    line = "#5a5e64"
    out = [poly([(X(a), Y(b)) for a, b in ((432, 782), (892, 782), (895, 814), (888, 838), (872, 856), (856, 868), (842, 882),
                                           (832, 900), (493, 900), (483, 882), (469, 868), (453, 856), (437, 838), (430, 814))],
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke=line, stroke_width=1.5, stroke_linejoin="round"),
           path(f"M{n(X(430))} {n(Y(814))} H{n(X(516))} M{n(X(808))} {n(Y(814))} H{n(X(895))} "
                f"M{n(X(453))} {n(Y(856))} H{n(X(498))} M{n(X(469))} {n(Y(868))} H{n(X(503))} M{n(X(483))} {n(Y(882))} H{n(X(511))} "
                f"M{n(X(827))} {n(Y(856))} H{n(X(872))} M{n(X(822))} {n(Y(868))} H{n(X(856))} M{n(X(814))} {n(Y(882))} H{n(X(842))}",
                stroke=line, fill="none"),
           rect(X(516), Y(800), 292 * k, 88 * k, rx=12, fill="#2a2b2f", stroke=line)]
    for label, x in (("Power", 561), ("Reset", 606), ("Link", 664), ("Fiber", 742)):
        out.append(text(X(x), Y(816), label, 10, "#c9ccd1"))
    px, py = X(543), Y(821)
    out.append(port(dev, "power", "12 V DC", (px, py, 36, 44),
                    [rect(px, py, 36, 44, fill="#17181a", stroke=line), circle(px + 18, py + 25, 13, fill="#0b0c0e", stroke="#6b7076"),
                     circle(px + 18, py + 25, 3, fill="#c9ccd1")]))
    out.append(circle(X(606), Y(838), 9, fill="#3a3c40", stroke=line, id=f"{dev}-reset") + circle(X(606), Y(838), 3.5, fill="#0b0c0e"))
    shell = (X(634), Y(821), 61 * k, 47 * k)
    out.append(port(dev, "link", "2.5G", shell, [rect(*shell, fill="#7396cf", stroke="#4a6594"), *jack(X(664.5), Y(824.5), "down")]))
    fx, fy = X(715), Y(824)
    out.append(port(dev, "fiber", "LC/APC fibre", (fx, fy, 53, 46),
                    [rect(fx, fy, 53, 46, rx=1.5, fill="#3d8b4d", stroke="#2a6236"), rect(fx + 13, fy + 13, 30, 20, fill="#17181a"),
                     circle(fx + 27, fy + 23, 4.5, fill="#e8eaed")]))
    out += [rect(X(500), Y(900), 30, 4, fill=line), rect(X(795), Y(900), 30, 4, fill=line)]
    return View((-4, -4, 468, 132), defs, out)


def top(dev):
    w = 115 * MM
    defs = [gradient(f"{dev}-lid", "#3f4145", "#2a2b2e")]
    # Slightly bulging sides with large round corners.
    a, b = 96, w - 96
    lid = (f"M{a} 3 C{a + 90} -1 {b - 90} -1 {b} 3 C{w - 30} 6 {w - 6} 30 {w - 3} {a} C{w + 1} {a + 90} {w + 1} {b - 90} {w - 3} {b} "
           f"C{w - 6} {w - 30} {w - 30} {w - 6} {b} {w - 3} C{b - 90} {w + 1} {a + 90} {w + 1} {a} {w - 3} "
           f"C30 {w - 6} 6 {w - 30} 3 {b} C-1 {b - 90} -1 {a + 90} 3 {a} C6 30 30 6 {a} 3 Z")
    out = [path(lid, id=f"{dev}-case", fill=f"url(#{dev}-lid)", stroke="#17181a", stroke_width=1.5),
           led(w / 2, 58, "#5dd46a", f"{dev}-led", 3.5)]
    return View((-4, -4, w + 8, w + 8), defs, out)


VIEWS = {"top": top, "rear": rear}
