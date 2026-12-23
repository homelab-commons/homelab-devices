"""Fibaro The Button FGPB-101, 46 mm across, 34 mm high.

Size from the manual, profile after a slightly angled picture."""

from shapes import *

LINE = {"stroke": "#b9bcc0", "stroke_width": 1.2}


def top(dev):
    out = [circle(92, 92, 92, id=f"{dev}-case", fill="#f4f4f3", **LINE),
           circle(92, 92, 70, fill="#fbfbfb", stroke="#e1e3e5", stroke_width=1.2)]
    return View((-4, -4, 192, 192), [], out)


def front(dev):
    out = [path("M31 96H153L164 120Q158 136 92 136T20 120Z", fill="#f4f4f3", **LINE),
           rect(40, 72, 104, 26, fill="#d8dadd", **LINE),
           path("M0 46C0 18 40 0 92 0S184 18 184 46C184 68 144 80 92 80S0 68 0 46Z", id=f"{dev}-case", fill="#fbfbfb", **LINE)]
    return View((-4, -4, 192, 144), [], out)


VIEWS = {"top": top, "front": front}
