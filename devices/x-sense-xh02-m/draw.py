"""X-Sense XH02-M heat alarm, 111 mm across.

After the line drawings in the maker's manual. Ceiling device: the front is the face seen from below.
"""

from shapes import *

W, D = 111 * MM, 44.1 * MM
R = W / 2
BODY, EDGE = "#f4f4f2", "#8d9298"


def front(dev):
    out = [circle(R, R, R, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           circle(R, R, R * 0.92, fill="none", stroke="#c3c5c7"),
           circle(R, R, R * 0.67, fill="#fafaf9", stroke=EDGE)]
    out += [rect(R - 13 + i * 7.5, R * 0.37, 3.5, 30 if 0 < i < 3 else 22, rx=1.7, fill="#3a3d40") for i in range(4)]
    out.append(circle(R, R, R * 0.36, id=f"{dev}-thermistor", fill="#e6e7e6", stroke=EDGE, stroke_width=1.5))
    for i in range(12):
        out.append(rect(R - 4, R - R * 0.33, 8, 19, rx=3.5, fill="#55595d", transform=f"rotate({i * 30} {n(R)} {n(R)})"))
    out += [circle(R, R, R * 0.13, fill="#fafaf9", stroke=EDGE), circle(R, R, 4, fill="#8d9298"),
            rect(R - 1.5, R * 1.42, 3, 34, rx=1.5, id=f"{dev}-led", fill="#c4453c")]
    return View((-4, -4, W + 8, W + 8), [], out)


def right(dev):
    k = W / 294

    def p(x, y):
        return f"{n((x - 1449) * k)} {n((y - 479) * k)}"

    out = [path(f"M{p(1489, 565)} Q{p(1449, 575)} {p(1449, 626)} Q{p(1449, 677)} {p(1489, 687)} Z",
                id=f"{dev}-thermistor", fill="#e6e7e6", stroke=EDGE),
           path(f"M{p(1459, 590)} H{n(38 * k)} M{p(1452, 608)} H{n(38 * k)} M{p(1450, 626)} H{n(38 * k)} "
                f"M{p(1452, 644)} H{n(38 * k)} M{p(1459, 662)} H{n(38 * k)}", stroke="#55595d", stroke_width=3, fill="none"),
           path(f"M{p(1487, 504)} Q{p(1520, 481)} {p(1559, 479)} H{n(116 * k)} V{n(292 * k)} H{p(1559, 0).split()[0]} "
                f"Q{p(1520, 771)} {p(1487, 748)} Z", id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           path(f"M{p(1559, 479)} V{n(294 * k)}", fill="none", stroke="#c3c5c7")]
    return View((-4, -4, D + 8, W + 8), [], out)


VIEWS = {"front": front, "right": right}
