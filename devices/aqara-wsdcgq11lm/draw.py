"""Aqara temperature and humidity sensor WSDCGQ11LM, 36 x 36 x 9 mm.

After the line drawing in the manual and a product picture taken at an angle."""

from shapes import *

S = 36 * MM
INK = "#8d9298"


def front(dev):
    out = [rect(0, 0, S, S, rx=34, id=f"{dev}-case", fill="#fbfbfb", stroke="#b9bcc0", stroke_width=1.2),
           path("M67 70V47a5 5 0 0 1 10 0V70a10 10 0 1 1-10 0Z", fill="none", stroke=INK, stroke_width=2.4),
           circle(72, 78, 5, fill=INK), path("M72 78V55", stroke=INK, stroke_width=3, fill="none")]
    out += [path(f"M80 {y}h5", stroke=INK, stroke_width=1.6, fill="none") for y in (48, 54, 60)]
    out.append(circle(S / 2, 114, 1.8, fill="#5fd0c8"))
    return View((-4, -4, S + 8, S + 8), [], out)


VIEWS = {"front": front}
