"""Aqara Cube T1 Pro, a 45 mm cube.

After the Zigbee2MQTT picture taken at an angle."""

from shapes import *

S = 45 * MM
EDGE = {"stroke": "#c4c7ca", "stroke_width": 1.2}


def face(dev, dots, extra=()):
    out = [rect(0, 0, S, S, rx=18, id=f"{dev}-case", fill="#fbfbfb", **EDGE),
           rect(5, 5, S - 10, S - 10, rx=14, fill="none", stroke="#dfe1e3", stroke_width=1.2)]
    out += [circle(x, y, 3.2, fill="#c4c7ca") for x, y in dots]
    return View((-4, -4, S + 8, S + 8), [], out + list(extra))


def front(dev):
    return face(dev, [], [text(S / 2, S / 2 + 7, "Aqara", 22, "#b4b7bb")])


def top(dev):
    return face(dev, [(16, 122), (24, 112), (25, 124), (34, 126), (22, 134)])


def right(dev):
    return face(dev, [(50, 20), (41, 31), (32, 42)])


VIEWS = {"front": front, "top": top, "right": right}
