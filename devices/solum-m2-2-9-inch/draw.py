"""SoluM M2 2.9 inch electronic shelf label ST-GM29XX2N, 84 x 41 x 12 mm.

After the dimension drawing in SoluM's manual; colour after a photo from OpenEPaperLink.
"""

from shapes import *

W, H = 336, 164
LINE = {"stroke": "#9a9da2", "stroke_width": 1.2}


def box(b, **kw):
    return rect(*b, **{"rx": 3, "fill": "#f4f4f2", **LINE, **kw})


def front(dev):
    out = [box((0, 0, W, H), rx=8, id=f"{dev}-case"), box((5, 5, W - 10, H - 10), rx=5, fill="#e8e8e5"),
           box((14, 19, 16, 126), rx=1, fill="#fbfbfa", id=f"{dev}-address-label"),
           box((44, 19, 276, 124), rx=1, fill="#c9ccc6", id=f"{dev}-screen"),
           text(182.0, H / 2 + 9, "21.5 \u00b0C", 26, "#1b1d1c")]
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    lx, ly, lw, lh = (126, 10, 82, 15)
    out = [box((0, 0, W, H), rx=8, id=f"{dev}-case"), box((30, 12, 278, 149), fill="#ebebe8"),
           box((96, 32, 144, 104), rx=5, fill="#fbfbfa", id=f"{dev}-label"),
           box((lx, ly, lw, lh), id=f"{dev}-latch"),
           poly([(lx + lw / 2 - 6, ly), (lx + lw / 2 + 6, ly), (lx + lw / 2 + 3, ly + 9), (lx + lw / 2 - 3, ly + 9)], fill="#c9cbc8", **LINE),
           box((W - 9, 113, 9, 28), rx=1, fill="#dcdcd9")]
    out += [path(f"M{x} 15V158", fill="none", **LINE) for x in (59, 71, 280)]
    out.append(text(W / 2, 124, "SoluM", 14, "#4a4d51"))
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    # Seen from the right: the screen face is on the left.
    out = [path(f"M23 10 H40 V16 H48 V{H - 8} H40 V{H - 3} H23 Z", fill="#e6e6e3", **LINE),
           path(f"M6 0 H17 Q23 0 23 6 V{H - 6} Q23 {H} 17 {H} H6 Q0 {H - 1} 0 {H - 7} V7 Q0 1 6 0 Z", id=f"{dev}-case", fill="#f4f4f2", **LINE)]
    return View((-4, -4, 56, H + 8), [], out)


VIEWS = {"front": front, "rear": rear, "right": right}
