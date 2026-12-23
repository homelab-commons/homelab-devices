"""Aqara wireless mini switch with gyroscope WXKG12LM.

After a picture taken at an angle; size of the WXKG11LM, 45 x 45 x 12 mm."""

from shapes import *

S = 45 * MM


def front(dev):
    out = [rect(0, 0, S, S, rx=38, id=f"{dev}-case", fill="#fbfbfc", stroke="#b9bcc0", stroke_width=1.2),
           circle(S / 2, 85, 50, id=f"{dev}-button", fill="#fdfdfd", stroke="#cfd2d5", stroke_width=1.8),
           text(S / 2, 156, "Aqara", 17, "#a9acb1")]
    return View((-4, -4, S + 8, S + 8), [], out)


VIEWS = {"front": front}
