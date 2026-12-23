"""GreenWave Reality PowerNode 6, about 415 x 72 mm.

After pictures taken at an angle; the scale comes from the Schuko sockets.
"""

from shapes import *

W, D, PITCH = 415 * MM, 72 * MM, 46.5 * MM
EDGE = "#b4b8bd"


def schuko(dev, name, cx, cy, turn=0):
    """A Schuko socket, 44 mm wide, earth clips at the top and bottom."""
    out = [circle(cx, cy, 88, fill="#dfe1e4", stroke="#aeb3b9", stroke_width=1.2), circle(cx, cy, 78, fill="#eef0f1", stroke="#c9ccd0")]
    out += [rect(cx + a, cy - 10, 16, 20, rx=1, fill="#d0d3d8", stroke="#b4b8bd", stroke_width=0.8) for a in (-86, 70)]
    out += [rect(cx - 8, cy + a, 16, 22, rx=2, fill="#a9adb2", stroke="#6b7076", stroke_width=0.8) for a in (-85, 63)]
    out += [circle(cx + a, cy, 11, fill="#2a2d31", stroke="#8d9298") for a in (-38, 38)]
    return port(dev, name, (cx - 88, cy - 88, 176, 176), [el("g", "".join(out), transform=f"rotate({turn} {n(cx)} {n(cy)})")])


def top(dev):
    first = 2.5 * PITCH
    out = [rect(-70, D / 2 - 14, 60, 28, fill="#e6e8eb", stroke=EDGE), rect(-34, D / 2 - 20, 40, 40, rx=5, fill="#e6e8eb", stroke=EDGE),
           rect(0, 0, W, D, rx=44, fill="#e6e8eb", stroke=EDGE, stroke_width=1.5),
           rect(6, 6, W - 12, D - 12, rx=38, id=f"{dev}-case", fill="#fafafa", stroke="#d0d3d8"),
           text(50, D - 46, "green<tspan fill='#3a3d41'>WAVE</tspan>", 24, "#5fae2e", "start", font_weight="bold")]
    for i in range(6):
        out.append(schuko(dev, f"output{i + 1}", first + i * PITCH, D / 2, -45))
    x, y = W - 82, D - 84
    out += [circle(x, y, 29, id=f"{dev}-button", fill="#f4f5f7", stroke=EDGE, stroke_width=1.5),
            path(f"M{x - 7} {y - 8} A11 11 0 1 0 {x + 7} {y - 8} M{x} {y - 15} V{y - 3}", fill="none", stroke="#35c98a", stroke_width=3, stroke_linecap="round"),
            circle(W - 40, 44, 12, id=f"{dev}-colour-wheel", fill="#26345c", stroke=EDGE)]
    return View((-74, -4, W + 78, D + 8), [], out)


VIEWS = {"top": top}
