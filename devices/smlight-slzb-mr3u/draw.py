"""SMLIGHT SLZB-MR3U, 160 x 24 x 28 mm, without its antennas.

After SMLIGHT's render of the MR series. The antenna sockets sit opposite each
other at the end away from the Ethernet port, as on photos of the SLZB-MR1.
USB-C and USB-A are missing: no source shows where they are.
"""

from shapes import *


def front(dev):
    """The long side with the Ethernet end at the viewer's left."""
    defs = [gradient(f"{dev}-body", "#2f3135", "#1b1c1f")]
    out = [poly([(4, 0), (240, 0), (262, 16), (636, 16), (640, 20), (640, 112), (0, 112), (0, 6)], id=f"{dev}-case",
                fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.5, stroke_linejoin="round")]
    slots = "".join(f"M{x} 8 V64 " for x in range(150, 246, 13)) + "".join(f"M{x} 22 V64 " for x in range(270, 560, 13))
    slots += "".join(f"M{x + i * 14} 82 V100 " for x, c in ((160, 4), (264, 3), (372, 4), (500, 2)) for i in range(c))
    out.append(path(slots, stroke="#0b0c0e", stroke_width=5, fill="none", stroke_linecap="round", id=f"{dev}-vents"))
    out.append(sma(dev, "antenna1", 606, 58, "RP-SMA"))
    return View((-4, -4, 648, 120), defs, out)


def left(dev):
    """The Ethernet end; the antenna sockets stick out at the far end."""
    defs = [gradient(f"{dev}-end", "#34373b", "#232528")]
    out = [rect(-24, 47, 26, 22, rx=2, fill=GOLD, stroke="#7d6427", id=f"{dev}-antenna1"),
           rect(94, 47, 26, 22, rx=2, fill=GOLD, stroke="#7d6427", id=f"{dev}-antenna2"),
           poly([(6, 0), (90, 0), (96, 8), (96, 112), (0, 112), (0, 8)], fill=f"url(#{dev}-end)", stroke="#0b0c0e",
                stroke_width=1.5, stroke_linejoin="round", id=f"{dev}-case")]
    shell = (16, 14, 64, 60)
    out.append(port(dev, "lan", "100M PoE", shell,
                    [rect(*shell, fill="#c3c7cc", stroke="#0b0c0e"), *jack(48, 26, "up", ("#e0b43a", "#5dd46a"))]))
    return View((-28, -4, 152, 120), defs, out)


VIEWS = {"front": front, "left": left}
