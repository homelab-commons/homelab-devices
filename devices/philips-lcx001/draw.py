"""Philips Hue Play gradient lightstrip 55 inch (LCX001): controller, adapter and a shortened strip.

First draft after the maker's picture of the box contents, seen from above.
"""

from shapes import *

S = 17 * MM
DARK = dict(fill="#232427", stroke="#0b0c0e", stroke_width=1.5)


def top(dev):
    y = 90 * MM
    out = [rect(0, 0, 38 * MM, 78 * MM, rx=14, id=f"{dev}-adapter", **DARK),
           rect(50 * MM, 14 * MM, 31 * MM, 49 * MM, rx=10, id=f"{dev}-controller", **DARK),
           text(65.5 * MM, 40 * MM, "PHILIPS", 11, fill="#6b7076"),
           path(f"M0 {y} H{150 * MM} l12 {S / 3} l-12 {S / 3} l12 {S / 3} H0 Z", id=f"{dev}-strip",
                fill="#f4f4f1", stroke="#8d9298", stroke_width=1.5),
           rect(0, y + S - 14, 150 * MM + 3, 14, fill="#232427")]
    return View((-4, -4, 150 * MM + 24, y + S + 8), [], out)


VIEWS = {"top": top}
