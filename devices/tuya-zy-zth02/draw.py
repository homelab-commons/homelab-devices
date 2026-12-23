"""Tuya temperature and humidity sensor ZY-ZTH02, 25 x 71 x 20 mm.

After the Zigbee2MQTT picture taken at an angle."""

from shapes import *

INK = "#a9acb1"


def front(dev):
    out = [rect(0, 0, 100, 284, rx=30, id=f"{dev}-case", fill="#fbfbfb", stroke="#b9bcc0", stroke_width=1.2),
           path("M43 172V122a7 7 0 0 1 14 0v50a15 15 0 1 1-14 0Z", fill="none", stroke=INK, stroke_width=2.4),
           path("M50 185V142", fill="none", stroke=INK, stroke_width=4), circle(50, 185, 7, fill=INK),
           path("M68 124q10 14 0 17q-10-3 0-17Z", fill="none", stroke=INK, stroke_width=1.8),
           circle(50, 252, 2.4, fill="#d8352c")]
    return View((-4, -4, 108, 292), [], out)


VIEWS = {"front": front}
