"""SoluM M2 1.54 inch electronic shelf label ST-GM16XX2, 43 x 36 x 12 mm.

After the dimension drawing in SoluM's manual; colour after a photo from OpenEPaperLink.
"""

from shapes import *

W, H = 172, 144
LINE = {"stroke": "#9a9da2", "stroke_width": 1.2}


def box(b, **kw):
    return rect(*b, **{"rx": 3, "fill": "#f4f4f2", **LINE, **kw})


def front(dev):
    out = [box((0, 0, W, H), rx=8, id=f"{dev}-case"), box((5, 5, W - 10, H - 10), rx=5, fill="#e8e8e5"),
           box((14.5, 8.5, 17.5, 127), rx=1, fill="#fbfbfa", id=f"{dev}-address-label"),
           box((42, 16, 112, 112), rx=1, fill="#c9ccc6", id=f"{dev}-screen"),
           text(98.0, H / 2 + 9, "21.5 \u00b0C", 26, "#1b1d1c")]
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    lx, ly, lw, lh = (58, 11, 54, 14)
    out = [box((0, 0, W, H), rx=8, id=f"{dev}-case"), box((17, 13, 140, 128), fill="#ebebe8"),
           box((24, 30, 122, 98), rx=5, fill="#fbfbfa", id=f"{dev}-label"),
           box((lx, ly, lw, lh), id=f"{dev}-latch"),
           poly([(lx + lw / 2 - 6, ly), (lx + lw / 2 + 6, ly), (lx + lw / 2 + 3, ly + 9), (lx + lw / 2 - 3, ly + 9)], fill="#c9cbc8", **LINE),
           box((W - 9, 102, 9, 26), rx=1, fill="#dcdcd9")]
    out += [path(f"M{x} 16V138", fill="none", **LINE) for x in ()]
    out.append(text(W / 2, 116, "SoluM", 14, "#4a4d51"))
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    # Seen from the right: the screen face is on the left.
    out = [path(f"M23 10 H40 V16 H48 V{H - 8} H40 V{H - 3} H23 Z", fill="#e6e6e3", **LINE),
           path(f"M6 0 H17 Q23 0 23 6 V{H - 6} Q23 {H} 17 {H} H6 Q0 {H - 1} 0 {H - 7} V7 Q0 1 6 0 Z", id=f"{dev}-case", fill="#f4f4f2", **LINE)]
    return View((-4, -4, 56, H + 8), [], out)


VIEWS = {"front": front, "rear": rear, "right": right}
