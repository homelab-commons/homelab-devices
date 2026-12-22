"""Philips Hue Bridge v2, 91 x 91 x 25 mm.

The lid is after a photo; the port edge shows the right order (power, LAN) but
its look and distances are simplified.
"""

from shapes import *

SIZE, LINE = 363, "#aeb3b9"


def top(dev):
    w, blue = SIZE, "#2f7bff"
    defs = [gradient(f"{dev}-lid", "#ffffff", "#e8eaed")]
    out = [rect(0, 0, w, w, rx=72, id=f"{dev}-case", fill=f"url(#{dev}-lid)", stroke=LINE, stroke_width=1.5),
           circle(w / 2, 190, 70, fill="none", stroke=blue, stroke_width=5, id=f"{dev}-button"),
           text(w / 2, 197, "PHILIPS", 20, "#b4b8bd", font_weight="bold")]
    out.append(el("g", "".join(circle(x, 64, 6, fill=blue) + circle(x, 42, 7, fill="none", stroke="#c3c7cc", stroke_width=1.5)
                               for x in (118, w / 2, 245)), id=f"{dev}-leds"))
    return View((-4, -4, w + 8, w + 8), defs, out)


def rear(dev):
    w = SIZE
    defs = [gradient(f"{dev}-edge", "#f4f5f7", "#d5d8dc")]
    out = [rect(0, 0, w, 100, rx=14, fill=f"url(#{dev}-edge)", stroke=LINE, stroke_width=1.5, id=f"{dev}-case"),
           barrel(dev, "power", "5 V DC", 135, 50, 14)]
    shell = (208, 22, 58, 52)
    out.append(port(dev, "lan", "100M", shell, [rect(*shell, fill="#c3c7cc", stroke="#6b7076"), *jack(237, 29, "up")]))
    return View((-4, -4, w + 8, 108), defs, out)


VIEWS = {"top": top, "rear": rear}
