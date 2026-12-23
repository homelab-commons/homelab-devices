"""Aqara water leak sensor SJCGQ11LM, a disc of 50 mm, 15 mm high.

Top after the Zigbee2MQTT picture, side after the drawing in Aqara's manual.
"""

from shapes import *


def top(dev):
    defs = [gradient(f"{dev}-body", "#fefefe", "#e4e6e8")]
    drop = path("M98 81 Q112 101 112 112 Q112 125 98 125 Q84 125 84 112 Q84 101 98 81 Z", fill="#d8dadc")
    hole = path("M98 90 Q105 101 105 106 Q105 113 98 113 Q91 113 91 106 Q91 101 98 90 Z", fill="#fbfbfb")
    out = [circle(100, 100, 100, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#b9bcc0", stroke_width=1.5),
           el("g", drop + hole, transform="translate(2 0)", id=f"{dev}-button")]
    return View((-4, -4, 208, 208), defs, out)


def front(dev):
    out = [path("M11 51 Q22 52 24 60 H176 Q178 52 189 51 Z", fill="#d8dadd", stroke="#9a9da2", stroke_width=1),
           path("M0 51 V40 C0 6 38 0 100 0 S200 6 200 40 V51 Z", id=f"{dev}-case", fill="#f6f7f8", stroke="#9a9da2", stroke_width=1.5),
           circle(21, 56, 2.5, fill=GOLD), circle(179, 56, 2.5, fill=GOLD)]
    return View((-4, -4, 208, 68), [], out)


VIEWS = {"top": top, "front": front}
