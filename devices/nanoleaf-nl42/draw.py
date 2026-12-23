"""Nanoleaf Shapes hexagon panel NL42, 230 x 6 x 200 mm.

After the spec sheet and review pictures.
"""

from shapes import *

W, H = 230 * MM, 200 * MM
HEX = [(W / 4, 0), (3 * W / 4, 0), (W, H / 2), (3 * W / 4, H), (W / 4, H), (0, H / 2)]


def front(dev):
    return View((-8, -8, W + 16, H + 16), [], [poly(HEX, id=f"{dev}-panel", fill="#f4f4f3", stroke="#a9aaac", stroke_width=10, stroke_linejoin="round")])


def rear(dev):
    out = [poly(HEX, id=f"{dev}-panel", fill="#eeeeec", stroke="#a9aaac", stroke_width=4, stroke_linejoin="round")]
    out.append(el("g", circle(W / 2, H / 2, 160, fill="#e4e4e2", stroke="#a9aaac", stroke_width=3)
                  + "".join(circle(W / 2 + s * 125, H / 2, 14, fill="#c9ccd1") for s in (-1, 1))
                  + rect(W / 2 - 90, H / 2 - 120, 180, 240, rx=8, fill="#f8f8f7", stroke="#c9ccd1", stroke_width=2), id=f"{dev}-mounting-plate"))
    for i, angle in enumerate((0, 60, 120, 180, 240, 300), 1):
        # Slots are drawn at the top edge and turned into place about the centre.
        t = f"rotate({angle} {n(W / 2)} {n(H / 2)})"
        slot = [rect(W / 2 - 52, 14, 104, 72, rx=8, fill="#d5d6d4", stroke="#8d9298", stroke_width=2),
                *(rect(W / 2 - 32 + k * 18, 26, 8, 40, fill=GOLD) for k in range(4))]
        out.append(el("g", port(dev, f"linker-{i}", (W / 2 - 54, 12, 108, 76), slot), transform=t))
    return View((-8, -8, W + 16, H + 16), [], out)


VIEWS = {"front": front, "rear": rear}
