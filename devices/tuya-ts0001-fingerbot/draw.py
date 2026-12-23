"""Tuya Zigbee Fingerbot Plus TS0001_fingerbot, a cube of 34.5 mm with a push arm.

After a straight photo from above by SmartHomeScene.
"""

from shapes import *


def top(dev):
    edge = {"stroke": "#a9acb1", "stroke_width": 1.2}
    button = circle(69, 69, 27, fill="none", **edge) + rect(56.5, 57, 25, 24, rx=10, fill="none", **edge)
    out = [rect(49, 130, 35, 54, rx=4, id=f"{dev}-arm", fill="#ececee", **edge),
           rect(0, 0, 138, 138, rx=9, id=f"{dev}-case", fill="#f6f7f8", **edge),
           path("M5 8 H81 M24 8 V1 M81 8 V1", fill="none", **edge),
           el("g", button, id=f"{dev}-button")]
    return View((-4, -4, 146, 192), [], out)


VIEWS = {"top": top}
