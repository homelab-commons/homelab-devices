"""Aqara Presence Sensor FP2, 64 x 64 x 29.5 mm.

After photos of a unit; the USB-C socket sits in the recess behind the swivel base.
"""

from shapes import *

W = 64 * MM
C = W / 2
LINE = "#b9bdbd"


def front(dev):
    k = W / 356
    defs = [gradient(f"{dev}-body", "#f7f8f8", "#e4e7e7")]
    out = [circle(C, C, C, id=f"{dev}-case", fill="#dfe2e2", stroke=LINE), circle(C, C, C - 7, fill=f"url(#{dev}-body)"),
           path(f"M{n(C - 18 * k)} 1.5 V{n(31 * k)} A{n(18 * k)} {n(18 * k)} 0 0 0 {n(C + 18 * k)} {n(31 * k)} V1.5 Q{n(C)} -0.5 {n(C - 18 * k)} 1.5 Z",
                id=f"{dev}-window", fill="#ccd8da", stroke="#b3bfc1", stroke_width=0.8),
           text(C, C + 8, "Aqara", 24, "#c5c9c9")]
    return View((-4, -4, W + 8, W + 8), defs, out)


def back(dev):
    r = C - 4
    out = [circle(C, C, C, id=f"{dev}-case", fill="#f1f3f3", stroke=LINE), circle(C, C, r, fill="#dfe3e2", stroke=LINE, stroke_width=0.8)]
    out.append(el("g", "".join(circle(C + sx * 0.6 * C, C + sy * 0.57 * C, 11, fill="#d5dad9", stroke=LINE, stroke_width=0.8) for sx in (-1, 1) for sy in (-1, 1)), id=f"{dev}-pads"))
    return out


def rear(dev):
    out = back(dev)
    y, w, h = C - 0.5 * C, 66, 0.5 * C + 0.84 * C
    x = C - w
    out.append(path(f"M{x} {n(y)} H{x + 2 * w} V{n(y + h - 26)} Q{x + 2 * w - 4} {n(y + h)} {n(C)} {n(y + h)} Q{x + 4} {n(y + h)} {x} {n(y + h - 26)} Z",
                    id=f"{dev}-recess", fill="#c3c9c7", stroke="#9aa09f"))
    out.append(rect(C - 46, y - 24, 92, 26, rx=3, id=f"{dev}-hinge", fill="#cfd5d4", stroke="#9aa09f"))
    out.append(usb_c(dev, "usb-c", C, y + 12, 36, 9))
    return View((-4, -4, W + 8, W + 8), [], out)


def closed(dev):
    out = back(dev)
    out.append(path(f"M{n(C - 60)} {n(C + 80)} V{n(C + 96)} Q{n(C)} {n(C + 126)} {n(C + 60)} {n(C + 96)} V{n(C + 80)} Z", id=f"{dev}-cable-notch", fill="#6b7271"))
    k = C / 170
    out.append(el("g", circle(C, C, 139 * k, fill="#d3d8d7", stroke=LINE) + circle(C, C, 104 * k, fill="#e4e8e8", stroke="#8f9594", stroke_width=1.5)
                  + circle(C, C, 9 * k, fill="#5a605f") + text(C, C - 28, "Aqara", 9, "#8f9594"), id=f"{dev}-base"))
    return View((-4, -4, W + 8, W + 8), [], out)


VIEWS = {"front": front, "rear": rear, "rear-closed": closed}
