"""Teltonika FMC003, 49.6 x 67.2 x 25 mm with the OBD plug at the top.

After the drawings in the data sheet and the quick manual.
"""

from shapes import *

W, D, H = 49.6 * MM, 25 * MM, 67.2 * MM
CASE, EDGE, INK = "#2b2d30", "#0b0c0e", "#d9cfc0"
NECK = 15.3 * MM  # height of the plug


def shell(dev, w, x, pw):
    """Plug and case with the clips along both edges."""
    out = [port(dev, "obd", (x, 0, pw, NECK), [rect(x, 0, pw, NECK + 4, rx=3, fill="#1f2123", stroke=EDGE)]),
           rect(1.5, NECK, w - 3, H - NECK, rx=6, id=f"{dev}-case", fill=CASE, stroke=EDGE, stroke_width=1.2)]
    for y in (207, 228, 249, 269, 285):
        out += [rect(a, (y - 162) * 2.036 - 5, 6, 10, rx=1, fill="#3a3d41", stroke=EDGE, stroke_width=0.7) for a in (0, w - 6)]
    return out


def front(dev):
    out = shell(dev, W, 18, 162)
    x, y = 14, NECK
    out += [text(x, y + 22, "TELTONIKA", 11, INK, "start", font_weight="bold", font_style="italic"),
            text(x, y + 54, "FMC003", 25, INK, "start", font_weight="bold"),
            text(x, y + 67, "LTE/GNSS Terminal", 6.5, INK, "start"), text(x, y + 77, "Power supply: 10 - 30 V", 6.5, INK, "start")]
    for i, s in enumerate(("Navigate LED", "USB", "Status LED")):
        out.append(text(W - 28 - (i * 9), H - 32 + i * 11, s, 6, INK, "end")
                   + rect(W - 24 - i * 9, H - 37 + i * 11, 0.8, 30 - i * 11, fill=INK))
    return View((-4, -4, W + 8, H + 8), [], out)


def right(dev):
    out = shell(dev, D, 16, 68)
    k = 2.0
    out.append(poly([((a - 293) * k, (b - 162) * k) for a, b in ((299, 234), (323, 231), (323, 288), (299, 288))], fill="#26282b", stroke=EDGE, stroke_width=0.8))
    for i in range(5):
        y = (258 - 162 + i * 6) * k
        out.append(path(f"M{(305 - 293) * k} {y} l30 -20", stroke=EDGE, stroke_width=4))
    return View((-4, -4, D + 8, H + 8), [], out)


def top(dev):
    k = W / 304
    cx, cy = W / 2, (413 - 337) * k

    def trapeze(g):
        return [(cx - 113 * k + g, cy - 50 * k + g), (cx + 113 * k - g, cy - 50 * k + g), (cx + 131 * k - g, cy + 62 * k - g), (cx - 131 * k + g, cy + 62 * k - g)]

    pins = "".join(rect(cx + (i * 25.6 - 95.5) * k, y * k, 11 * k, 5 * k, fill=GOLD) for i in range(8) for y in (51.5, 107.5))
    bars = "".join(rect(x * k, 77 * k, 72 * k, 10 * k, rx=5 * k, fill="#2b2d30") for x in (59, 171))
    out = [rect(0, 0, W, D, rx=14, id=f"{dev}-case", fill=CASE, stroke=EDGE, stroke_width=1.2),
           port(dev, "obd", (cx - 86, cy - 41, 172, 82),
                [poly(trapeze(0), fill="#3a3d41", stroke="#3a3d41", stroke_width=8, stroke_linejoin="round"), rect(cx - 20, cy - 43, 40, 12, rx=3, fill="#3a3d41"),
                 poly(trapeze(8), fill=EDGE, stroke=EDGE, stroke_width=8, stroke_linejoin="round"), bars, pins])]
    return View((-4, -4, W + 8, D + 8), [], out)


VIEWS = {"front": front, "right": right, "top": top}
