"""Aqara vibration sensor DJT11LM, 36 x 36 x 9 mm.

After the line drawing in the manual and a product picture."""

from shapes import *

S = 36 * MM


def front(dev):
    out = [rect(0, 0, S, S, rx=34, id=f"{dev}-case", fill="#fbfbfb", stroke="#b9bcc0", stroke_width=1.2)]
    out += [path(f"M{x} 49q-4 6 0 11t0 11t0 11t0 11", fill="none", stroke="#a9acb1", stroke_width=2) for x in (56, 65, 79, 88)]
    out.append(circle(S / 2, 114, 1.8, fill="#55585d"))
    return View((-4, -4, S + 8, S + 8), [], out)


VIEWS = {"front": front}
