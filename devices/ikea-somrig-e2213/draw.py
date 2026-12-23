"""IKEA SOMRIG shortcut button (E2213), about 43 x 75 mm.

First draft after IKEA's picture of the button in a hand.
"""

from shapes import *

W, H = 43 * MM, 75 * MM


def front(dev):
    body = (f"M{W * .5} 0 C{W * .93} 0 {W} {H * .03} {W} {H * .14} L{W * .94} {H * .84} "
            f"C{W * .93} {H * .97} {W * .82} {H} {W * .5} {H} C{W * .18} {H} {W * .07} {H * .97} {W * .06} {H * .84} "
            f"L0 {H * .14} C0 {H * .03} {W * .07} 0 {W * .5} 0 Z")
    out = [path(body, id=f"{dev}-case", fill="#f1f1ed", stroke="#b9bcbf", stroke_width=1.5),
           circle(W / 2, H * .14, W * .14, fill="#e6e8ea", stroke="#c4c7ca"),
           circle(W / 2, H * .14, 4, fill="#8d9298")]
    out += [circle(W / 2 + x, H * .865, 4, fill="#b4b8bd") for x in (-8, 8)]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
