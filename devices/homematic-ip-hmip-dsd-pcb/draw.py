"""Homematic IP doorbell signal sensor HmIP-DSD-PCB, a bare board of 80 x 40 mm, lying flat.

After the board photos in the ELVjournal article."""

from shapes import *

W, H = 320, 160
BOARD = {"fill": "#f1f1ee", "stroke": "#a9acaf", "stroke_width": 1.2}


def board(dev, origin, size):
    """A helper that maps pixels of the photo to the board."""
    kx, ky = W / size[0], H / size[1]

    def at(x, y):
        return (x - origin[0]) * kx, (y - origin[1]) * ky

    def box(x0, y0, x1, y1, **kw):
        a, b = at(x0, y0), at(x1, y1)
        return rect(*a, b[0] - a[0], b[1] - a[1], **kw)

    return at, box


def top(dev):
    at, box = board(dev, (106, 111), (636, 295))
    out = [box(106, 111, 742, 406, rx=3, id=f"{dev}-case", **BOARD)]
    for y in (119, 223):  # battery holders
        out += [box(214, y, 618, y + 96, rx=4, fill="#1f2124"), box(252, y + 22, 580, y + 74, rx=12, fill="#35373b")]
    out += [circle(*at(x, y), 5.5, fill="#fbfbfa", stroke="#8d9298") for x, y in ((133, 133), (133, 380), (636, 133), (636, 380))]
    out += [box(161, 233, 210, 287, rx=2, id=f"{dev}-config-button", fill="#a9764f"), circle(*at(185, 260), 7, fill="#1f2124"),
            circle(*at(178, 324), 7, id=f"{dev}-led", fill="#e8e8e2", stroke="#8d9298"),
            circle(*at(645, 228), 11, fill="#c9ccc6", stroke="#55585d"),
            box(698, 283, 746, 385, rx=2, id=f"{dev}-switch", fill="#b4b8bd", stroke="#55585d"),
            box(744, 308, 800, 332, fill="#1f2124"),
            path("M{} {}V{}Q{} {} {} {}H{}".format(*at(134, 135), at(0, 340)[1], *at(134, 382), *at(200, 382), at(483, 0)[0]),
                 fill="none", stroke="#2a2d31", stroke_width=3)]
    out.append(port(dev, "kl1", (*at(683, 198), 30, 29), [box(683, 198, 742, 252, rx=2, fill="#2a2d31")]
                    + [screw(*at(724, y), 6) for y in (212, 238)]))
    return View((-4, -4, 356, H + 8), [], out)


def bottom(dev):
    at, box = board(dev, (110, 94), (639, 313))
    out = [box(752, 175, 802, 197, fill="#1f2124"), box(110, 94, 749, 407, rx=3, id=f"{dev}-case", **BOARD),
           box(411, 99, 567, 300, rx=2, fill="#3f8f52"), box(422, 122, 556, 289, rx=3, id=f"{dev}-radio-module", fill="#b4b8bd")]
    out += [circle(*at(x, y), 6, fill="#fbfbfa", stroke="#8d9298") for x, y in ((137, 123), (137, 381), (650, 123), (650, 381))]
    out += [box(*p, rx=1, fill="#2a2d31") for p in ((322, 284, 350, 340), (616, 238, 642, 282), (672, 260, 690, 290),
                                                    (692, 260, 706, 290), (672, 298, 690, 328), (692, 298, 706, 328),
                                                    (722, 352, 746, 397))]
    out += [circle(*at(x, 358), 2.6, fill=GOLD) for x in range(408, 490, 16)]
    out.append(port(dev, "in1", (*at(580, 140), 34, 20), [box(x, 145, x + 20, 176, rx=1, fill="#c08a5a") for x in (582, 613)]))
    return View((-4, -4, 356, H + 8), [], out)


VIEWS = {"top": top, "bottom": bottom}
