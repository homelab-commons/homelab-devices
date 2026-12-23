"""Sanitas SBF 70 scale, 300 x 300 x 23 mm.

After a product picture taken at an angle.
"""

from shapes import *

S = 300 * MM


def top(dev):
    out = [rect(0, 0, S, S, rx=60, id=f"{dev}-glass", fill="#b7bec4", stroke="#7d848a", stroke_width=4)]
    for name, x in (("left", 50), ("right", S - 170)):
        out.append(rect(x, 340, 120, 520, rx=40, id=f"{dev}-electrode-{name}", fill="#e4e7ea", stroke="#8d9298", stroke_width=3))
    out += [rect(S / 2 - 200, 80, 400, 260, rx=20, id=f"{dev}-display", fill="#17181a"),
            rect(S / 2 - 170, 105, 340, 210, fill="#d9e2dc"),
            text(S / 2, 200, "62.4 kg", 76, "#17181a"), text(S / 2, 290, "26.8 %", 70, "#17181a"),
            text(S / 2, 395, "sanitas", 40, "#3a3d41", font_weight="bold"),
            text(S / 2, 470, "healthcoach", 40, "#3a3d41")]
    return View((-8, -8, S + 16, S + 16), [], out)


VIEWS = {"top": top}
