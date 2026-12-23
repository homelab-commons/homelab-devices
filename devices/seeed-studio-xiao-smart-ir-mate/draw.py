"""Seeed Studio XIAO Smart IR Mate, 65 mm across, 19 mm high.

After Seeed's straight product pictures.
"""

from shapes import *

D, H = 65 * MM, 19 * MM


def top(dev):
    r, k = D / 2, D / 667
    out = [circle(r, r, r, id=f"{dev}-case", fill="#232427", stroke="#0b0c0e", stroke_width=1.5),
           circle(r, r, r - 6, fill="#141517"),
           circle(r, r, r * 0.905, id=f"{dev}-lid", fill="#0b0c0e", stroke="#3a3d41", stroke_width=1),
           circle(r + 181 * k, r - 114 * k, 1.8, fill="#55595f")]
    return View((-4, -4, D + 8, D + 8), [], out)


def rear(dev):
    kx, ky = D / 860, H / 283

    def X(px):
        return (px - 258) * kx

    def Y(px):
        return (px - 415) * ky

    case = (f"M{n(X(312))} {n(Y(424))} H{n(X(1064))} C{n(X(1105))} {n(Y(428))} {n(X(1118))} {n(Y(455))} {n(X(1118))} {n(Y(500))} "
            f"C{n(X(1118))} {n(Y(610))} {n(X(1000))} {n(Y(698))} {n(X(800))} {n(Y(698))} H{n(X(576))} "
            f"C{n(X(376))} {n(Y(698))} {n(X(258))} {n(Y(610))} {n(X(258))} {n(Y(500))} "
            f"C{n(X(258))} {n(Y(455))} {n(X(271))} {n(Y(428))} {n(X(312))} {n(Y(424))} Z")
    out = [rect(X(318), 0, 740 * kx, 12 * ky, rx=1, fill="#3a3d41"),
           path(case, id=f"{dev}-case", fill="#17181a", stroke="#0b0c0e", stroke_width=1.5),
           path(f"M{n(X(259))} {n(Y(502))} H{n(X(1117))}", stroke="#4a4d52", stroke_width=0.8),
           rect(X(596), Y(420), 161 * kx, 113 * ky, rx=4, fill="#232427", stroke="#0b0c0e"),
           usb_c(dev, "usb-c", X(678), Y(488), w=128 * kx, h=46 * ky)]
    return View((-4, -4, D + 8, H + 8), [], out)


VIEWS = {"top": top, "rear": rear}
