"""Aqara wireless mini switch WXKG11LM, 45 x 45 x 12 mm.

After the maker's product picture."""

from shapes import *

S = 45 * MM


def front(dev):
    out = [rect(0, 0, S, S, rx=38, id=f"{dev}-case", fill="#fbfbfc", stroke="#b9bcc0", stroke_width=1.2),
           circle(S / 2, 85, 50, id=f"{dev}-button", fill="#fdfdfd", stroke="#cfd2d5", stroke_width=1.8),
           circle(S / 2, 154, 2, fill="#55585d")]
    return View((-4, -4, S + 8, S + 8), [], out)


VIEWS = {"front": front}
