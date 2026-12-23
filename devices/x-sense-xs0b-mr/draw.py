"""X-Sense XS0B-MR smoke alarm, 110 mm across.

After a slightly angled product picture. Ceiling device: the front is the face seen from below."""

from shapes import *

from math import cos, pi, sin

R = 55 * MM


def front(dev):
    out = [circle(R, R, R, id=f"{dev}-case", fill="#f4f4f2", stroke="#a9acaf", stroke_width=1.5),
           circle(R, R, R * 0.92, fill="#dcdee0", stroke="#c3c6c9")]
    dots = []
    for ring in range(11):
        r = R * (0.54 + 0.035 * ring)
        count = 66 + ring * 5
        dots += [circle(R + r * cos(2 * pi * i / count), R + r * sin(2 * pi * i / count), 2, fill="#8d9298")
                 for i in range(count)]
    out.append(el("g", "".join(dots), id=f"{dev}-vents"))
    out += [circle(R, R, R * 0.5, fill="#fbfbfa", stroke="#c3c6c9", stroke_width=1.5),
            circle(R, R, R * 0.39, fill="none", stroke="#e2908d", stroke_width=5),
            circle(R, R, R * 0.33, id=f"{dev}-button", fill="#fbfbfb", stroke="#c3c6c9", stroke_width=1.5),
            text(R, R + 7, "X-SENSE", 22, "#6b7076")]
    return View((-4, -4, 2 * R + 8, 2 * R + 8), [], out)


VIEWS = {"front": front}
