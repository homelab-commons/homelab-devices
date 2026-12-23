"""Excellux temperature and humidity sensor with probe ZG-105NTH.

After the Zigbee2MQTT picture; size assumed, about 25 x 71 mm."""

from shapes import *

def front(dev):
    out = [path("M50 280V326", stroke="#b9bcc0", stroke_width=11, fill="none"),
           path("M50 280V326", stroke="#f4f4f3", stroke_width=9, fill="none"),
           rect(0, 0, 100, 284, rx=30, id=f"{dev}-case", fill="#fbfbfb", stroke="#b9bcc0", stroke_width=1.2),
           rect(7, 7, 86, 270, rx=24, fill="none", stroke="#e1e3e5", stroke_width=1.2),
           circle(50, 238, 2.4, fill="#55585d")]
    return View((-4, -4, 108, 334), [], out)


VIEWS = {"front": front}
