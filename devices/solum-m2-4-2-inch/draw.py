"""SoluM M2 4.2 inch electronic shelf label ST-GR42, 103.5 x 87.5 x 14.5 mm, two CR2450 version.

After straight photos from OpenEPaperLink."""

from shapes import *

W, H = 414, 350
LINE = {"stroke": "#55585d", "stroke_width": 1.2}


def box(b, origin, s, **kw):
    x0, y0, x1, y1 = b
    k = MM / s
    return rect((x0 - origin[0]) * k, (y0 - origin[1]) * k, (x1 - x0) * k, (y1 - y0) * k, **{"rx": 3, **LINE, **kw})


def front(dev):
    def b(*p, **kw):
        return box(p, (454, 173), 7.25, **kw)
    out = [rect(0, 0, W, H, rx=12, id=f"{dev}-case", fill="#17181a", **LINE),
           b(512, 226, 1150, 720, fill="#26282b"),
           b(521, 241, 1135, 705, rx=1, id=f"{dev}-screen", fill="#c9ccc6"),
           text(207, 160, "21.5 \u00b0C", 36, "#1b1d1c")]
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    def b(p, **kw):
        return box(p, (80, 70), 10.62, **{"fill": "#1f2124", **kw})
    out = [rect(0, 0, W, H, rx=12, id=f"{dev}-case", fill="#17181a", **LINE),
           b((86, 96, 312, 436)), b((916, 72, 1146, 422)),
           b((330, 105, 920, 415), id=f"{dev}-battery-cover", fill="#101113"),
           b((86, 790, 262, 990)), b((990, 778, 1170, 990)),
           b((752, 485, 1130, 764)),
           b((528, 492, 888, 746), rx=4, fill="#fbfbfa", id=f"{dev}-label"),
           b((960, 520, 1090, 712), fill="#35603c")]
    k = MM / 10.62
    out += [circle((x - 80) * k, (y - 70) * k, 7, fill="#0b0c0e", stroke="#55585d") for x, y in ((158, 892), (1092, 880))]
    out += [circle((x - 80) * k, 195 * k, 100 * k, fill="#17181a", **LINE) for x in (475, 765)]
    out.append(text((708 - 80) * k, (726 - 70) * k, "SoluM", 11, "#26282b"))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front, "rear": rear}
