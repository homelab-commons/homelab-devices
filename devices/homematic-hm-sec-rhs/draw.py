"""HomeMatic HM-Sec-RHS window handle sensor, 32 x 16 x 120 mm.

After the maker's product pictures, without the window handle.
"""

from shapes import *

W, H, D = 32 * MM, 120 * MM, 16 * MM
BODY, EDGE = "#f3f3f1", "#a9acaf"


def front(dev):
    kx, ky = W / 137, H / 529

    def p(x, y):
        return f"{n((x - 235) * kx)} {n((y - 40) * ky)}"

    def box(x1, y1, x2, y2, **kw):
        return rect((x1 - 235) * kx, (y1 - 40) * ky, (x2 - x1) * kx, (y2 - y1) * ky, **kw)

    def at(x, y):
        return (x - 235) * kx, (y - 40) * ky

    cx, cy = at(304, 194)
    out = [box(235, 40, 372, 343, rx=4, id=f"{dev}-plate", fill=BODY, stroke=EDGE),
           box(254, 540, 353, 569, rx=3, fill=BODY, stroke=EDGE),
           box(235, 343, 371, 562, rx=5, id=f"{dev}-case", fill=BODY, stroke=EDGE),
           circle(*at(304, 101), 22 * kx, fill="#fff", stroke=EDGE),
           circle(*at(304, 289), 21 * kx, fill="#fff", stroke=EDGE),
           circle(cx, cy, 29 * kx, fill=BODY, stroke=EDGE),
           rect(cx - 15 * kx, cy - 15 * kx, 30 * kx, 30 * kx, fill="#fff", stroke=EDGE, transform=f"rotate(35 {n(cx)} {n(cy)})"),
           text(*at(304, 158), "R", 10, "#9a9da0"), text(*at(304, 243), "L", 10, "#9a9da0"),
           path(f"M{p(235, 457)} H{n(137 * kx)} M{p(235, 495)} H{n(137 * kx)} M{p(337, 370)} Q{p(352, 410)} {p(352, 457)}",
                fill="none", stroke=EDGE),
           box(352, 459, 368, 467, fill="#17181a")]
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    kx, ky = D / 70, H / 529

    def p(x, y):
        return f"{n((x - 876) * kx)} {n((y - 40) * ky)}"

    out = [path(f"M{p(935, 40)} H{n(70 * kx)} V{n(525 * ky)} H{p(882, 0).split()[0]} Q{p(876, 564)} {p(876, 555)} V{n(315 * ky)} "
                f"Q{p(877, 310)} {p(886, 309)} H{p(933, 0).split()[0]} Z", id=f"{dev}-case", fill=BODY, stroke=EDGE),
           path(f"M{p(877, 457)} H{n(70 * kx)} M{p(877, 495)} H{n(70 * kx)}", fill="none", stroke=EDGE),
           rect(4 * kx, 420 * ky, 6 * kx, 7 * ky, fill="#17181a")]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"front": front, "right": right}
