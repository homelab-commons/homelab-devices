"""Zyxel GS1900-8HP, 250 x 27 mm.

After Zyxel's product photos.
"""

from shapes import *


def case(dev):
    defs = [gradient(f"{dev}-body", "#4a4d51", "#383a3e")]
    out = [rect(0, 0, 1000, 108, rx=3, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#17181a", stroke_width=1.5),
           rect(1, 1, 998, 5, rx=2, fill="#5d6166"), rect(1, 102, 998, 5, rx=2, fill="#232528")]
    return defs, out


def front(dev):
    k = 1000 / 934

    def X(px):
        return px * k

    defs, out = case(dev)
    out.append(text(X(14), 32, "ZYXEL", 20, "#fff", "start", font_weight="bold")
               + text(X(82), 31, "GS1900-8HP", 13, "#fff", "start"))
    out.append(rect(X(186), 21, 121 * k, 12, fill="#d9cf4f")
               + text(X(246.5), 30, "PoE 10/100/1000Base-T Port (1-8)", 7.6, "#1d1f22"))
    leds = []
    for name, y in (("PWR", 46), ("SYS", 66)):
        leds.append(text(X(104), y + 3, name, 8.5, anchor="end")
                    + rect(X(109), y - 4, 11, 8, id=f"{dev}-led-{name.lower()}", fill="#7be04f", stroke="#d5d8dc", stroke_width=0.8))
    for name, key, y in (("LNK/ACT", "link", 46), ("PoE", "poe", 66)):
        leds.append(text(X(167), y + 3, name, 8.5, anchor="end"))
        for i in range(8):
            leds.append(rect(X(176 + i * 17.5) - 5.5, y - 4, 11, 8, id=f"{dev}-led-{key}{i + 1}",
                             fill="#26282b", stroke="#d5d8dc", stroke_width=0.8))
    leds += [text(X(176 + i * 17.5), 84, i + 1, 9.5) for i in range(8)]
    out.append(el("g", "".join(leds), id=f"{dev}-leds"))
    for a in (364, 606):
        out.append(rect(X(a), 22, 221 * k, 52, fill="#c9ccd0", stroke="#17181a"))
    for i in range(8):
        cx = X((395 if i < 4 else 637) + (i % 4) * 52.3)
        out.append(port(dev, f"lan{i + 1}", "1G PoE+", (cx - 27, 24, 54, 48),
                        [text(cx, 17, i + 1, 11), *jack(cx, 31, "down")], label=i + 1))
    out.append(el("g", text(X(887), 47, "RESET", 8.5) + circle(X(887), 60, 8, fill="#1d1f22", stroke="#6b7076"),
                  id=f"{dev}-reset"))
    return View((-4, -4, 1008, 116), defs, out)


def rear(dev):
    defs, out = case(dev)
    out.append(el("g", "".join(screw(x, 87) for x in (39, 499, 961)), id=f"{dev}-screws"))
    cx, cy = 771, 48
    pins = "".join(circle(cx + a, cy + b, 4, fill="#0b0c0e", stroke="#8d9298", stroke_width=0.8) for a in (-6, 6) for b in (-6, 6))
    out.append(port(dev, "power", "54 V DC", (cx - 27, cy - 27, 54, 54),
                    [circle(cx, cy, 25, fill="#b4b8bd", stroke="#17181a"), circle(cx, cy, 20, fill="#1d1f22"), pins,
                     text(cx, 85, "POWER", 9), text(cx, 95, "54VDC", 9)]))
    return View((-4, -4, 1008, 116), defs, out)


VIEWS = {"front": front, "rear": rear}
