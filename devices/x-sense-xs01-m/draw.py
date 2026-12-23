"""X-Sense XS01-M smoke alarm, 78 mm across.

After a product picture with dimensions. Ceiling device: the front is the face seen from below.
"""

from math import cos, pi, sin

from shapes import *

W, D = 78 * MM, 48 * MM
R = W / 2
BODY, EDGE = "#f4f4f2", "#a9acaf"


def front(dev):
    out = [circle(R, R, R, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           circle(R, R, R * 0.88, fill="#fafaf9", stroke="#d3d5d7")]
    dots = []
    for ring in range(7):
        r = R * (0.2 + 0.1 * ring)
        count = 18 + ring * 9
        dots += [circle(R + r * cos(2 * pi * i / count), R + r * sin(2 * pi * i / count), 2.2 - ring * 0.2, fill="#b4b7ba")
                 for i in range(count)]
    out.append(el("g", "".join(dots), id=f"{dev}-vents"))
    out.append(circle(R, R, R * 0.11, id=f"{dev}-button", fill="#c9cbc4", stroke="#85898d", stroke_width=1.5))
    return View((-4, -4, W + 8, W + 8), [], out)


def right(dev):
    kx, ky = D / 235, W / 344

    def p(x, y):
        return f"{n((x - 615) * kx)} {n((y - 1163) * ky)}"

    def grille(x1, y1, x2, y2):
        out = [rect((x1 - 615) * kx, (y1 - 1163) * ky, (x2 - x1) * kx, (y2 - y1) * ky, rx=12, fill="#b4b7ba", stroke=EDGE)]
        cols, rows = int((x2 - x1) * kx // 6), int((y2 - y1) * ky // 6)
        out += [circle((x1 - 615) * kx + 5 + i * 6, (y1 - 1163) * ky + 5 + j * 6, 1.8, fill="#55595d")
                for i in range(cols - 1) for j in range(rows - 1)]
        return "".join(out)

    case = (f"M{p(615, 1262)} Q{p(618, 1200)} {p(668, 1180)} Q{p(735, 1161)} {p(803, 1163)} "
            f"C{p(806, 1205)} {p(825, 1228)} {p(850, 1232)} V{n((1438 - 1163) * ky)} "
            f"C{p(825, 1442)} {p(806, 1465)} {p(803, 1506)} Q{p(735, 1509)} {p(668, 1492)} "
            f"Q{p(618, 1470)} {p(615, 1408)} Z")
    out = [path(case, id=f"{dev}-case", fill=BODY, stroke=EDGE, stroke_width=1.5),
           el("g", grille(672, 1190, 712, 1385) + grille(678, 1442, 716, 1492), id=f"{dev}-vents")]
    out += [circle((777 - 615) * kx, (y - 1163) * ky, 1.5, fill="#85898d") for y in (1411, 1426, 1441)]
    return View((-4, -4, D + 8, W + 8), [], out)


VIEWS = {"front": front, "right": right}
