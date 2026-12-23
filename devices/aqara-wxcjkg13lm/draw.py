"""Aqara Opple wireless switch WXCJKG13LM, triple rocker, 86 x 86 x 15 mm.

Front after the Zigbee2MQTT picture, side after a photo by HomeKit News.
"""

from shapes import *

S = 86 * MM


def front(dev):
    defs = [gradient(f"{dev}-frame", "#fbfbfb", "#eceded")]
    out = [rect(0, 0, S, S, rx=7, id=f"{dev}-case", fill=f"url(#{dev}-frame)", stroke="#b9bcc0", stroke_width=1.5),
           rect(35, 36, 274, 269, rx=5, fill="#e9eaeb", stroke="#c3c6c9", stroke_width=1.5)]
    keys = rect(43, 44, 258, 254, rx=2, fill="#fbfbfb", stroke="#7d8085", stroke_width=1.2)
    keys += "".join(path(f"M43 {y}H301", stroke="#7d8085", stroke_width=1.6, fill="none") for y in (129, 213))
    keys += "".join(circle(x, y, 8.8, fill="none", stroke="#b4b7bb", stroke_width=1.8)
                    for x in (109, 235) for y in (87, 171, 256))
    out.append(el("g", keys, id=f"{dev}-rockers"))
    out.append(led(72, 66, "#55585d", f"{dev}-led", r=2))
    out.append(text(172, 330, "Aqara | OPPLE", 17, "#a9acb1"))
    return View((-4, -4, S + 8, S + 8), defs, out)


def left(dev):
    # Seen from the left: the wall is on the left, the rockers on the right.
    out = [rect(0, 0, 34, S, rx=5, id=f"{dev}-case", fill="#f1f2f3", stroke="#b9bcc0", stroke_width=1.5),
           rect(34, 36, 7, 269, rx=1.5, fill="#e4e6e8", stroke="#b9bcc0", stroke_width=1),
           rect(42, 44, 18, 254, rx=2, id=f"{dev}-rockers", fill="#fbfbfb", stroke="#9a9da2", stroke_width=1.2),
           path("M10 1V343", stroke="#d2d4d7", stroke_width=1.2, fill="none")]
    out += [path(f"M42 {y}H60", stroke="#9a9da2", stroke_width=1.2, fill="none") for y in (129, 213)]
    return View((-4, -4, 68, S + 8), [], out)


VIEWS = {"front": front, "left": left}
