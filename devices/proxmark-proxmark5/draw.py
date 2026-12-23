"""Proxmark5, about 127 x 66 mm.

After the maker's straight picture. The size is derived from the pitch of the
10-pin header (2.54 mm) in the picture of the opened case.
"""

from shapes import *

K = 127 * MM / 1150
W, D = 1150 * K, 594 * K
ORANGE = "#f7941d"


def P(*points):
    return [((x - 25) * K, (y - 25) * K) for x, y in points]


def top(dev):
    out = [poly(P((52, 25), (394, 25), (407, 38), (407, 347), (330, 392), (330, 604), (318, 619), (85, 619), (25, 563), (25, 52)),
                id=f"{dev}-case", fill="#2a2c2f", stroke="#0b0c0e", stroke_width=1.2, stroke_linejoin="round"),
           poly(P((430, 25), (1145, 25), (1175, 55), (1175, 575), (1130, 619), (350, 619), (336, 604), (336, 402), (420, 354), (420, 36)),
                id=f"{dev}-antenna", fill="#303236", stroke="#0b0c0e", stroke_width=1.2, stroke_linejoin="round"),
           poly(P((407, 38), (420, 36), (420, 354), (336, 402), (336, 604), (330, 604), (330, 392), (407, 347)), fill="#0b0c0e"),
           poly(P((68, 64), (289, 64), (293, 68), (293, 575), (289, 580), (100, 580), (63, 545), (63, 68)), fill="#0f1113", stroke=ORANGE, stroke_width=2.4, stroke_linejoin="round"),
           poly(P((214, 212), (254, 190), (254, 548), (214, 548)), fill=ORANGE)]
    for i in range(7):
        y = 60 + i * 44
        out.append(poly(P((314, y), (326, y), (371, y + 27), (371, y + 40), (359, y + 40), (314, y + 13)), fill="#0b0c0e"))
    for s, x, y, size, fill, length in (("proxmark5", 147, 546, 37, ORANGE, 450), ("Iceman Edition", 243, 410, 11.5, "#0f1113", 190)):
        (tx, ty), = P((x, y))
        out.append(text(tx, ty, s, size, fill, "start", transform=f"rotate(-90 {n(tx)} {n(ty)})", textLength=length * K, font_weight="bold"))
    return View((-4, -4, W + 8, D + 8), [], out)


VIEWS = {"top": top}
