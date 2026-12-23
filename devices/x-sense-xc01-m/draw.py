"""X-Sense XC01-M carbon monoxide alarm, 135 x 63 mm.

After the front drawing in the manual."""

from shapes import *

K = 0.832  # drawing units per step of the measured drawing
LINE = {"fill": "none", "stroke": "#a9acaf", "stroke_width": 1.5}


def p(x, y):
    return f"{n((x - 279) * K)} {n((y - 27) * K)}"


def front(dev):
    def stadium(x0, y0, x1, y1, rx, **kw):
        return rect((x0 - 279) * K, (y0 - 27) * K, (x1 - x0) * K, (y1 - y0) * K, rx=rx * K, **kw)
    out = [stadium(279, 27, 929, 330, 150, id=f"{dev}-case", fill="#f4f4f2", stroke="#a9acaf", stroke_width=1.5),
           stadium(338, 41, 872, 315, 137, **LINE), stadium(354, 58, 856, 299, 120, **LINE),
           path(f"M{p(474, 58)} L{p(474, 299)} M{p(736, 58)} L{p(736, 299)}", **LINE),
           stadium(526, 93, 683, 156, 5, id=f"{dev}-screen", fill="#c9ccc6", stroke="#55585d", stroke_width=1),
           text((648 - 279) * K, (140 - 27) * K, "0", 30, "#1b1d1c"),
           stadium(569, 195, 641, 204, 4, id=f"{dev}-led", fill="#d3d5d7", stroke="#55585d", stroke_width=1),
           circle((412 - 279) * K, (178 - 27) * K, 17 * K, fill="#55595d")]
    return View((-4, -4, 548, 260), [], out)


VIEWS = {"front": front}
