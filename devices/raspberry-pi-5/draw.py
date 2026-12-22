"""Raspberry Pi 5, 85 x 56 mm, without a case.

Positions from Raspberry Pi's mechanical drawing.
"""

from shapes import *

BASE = 72  # y of the board's upper face in the side views
METAL = {"fill": "#b4b8bd", "stroke": "#6b7076"}


def pcb(w):
    return rect(0, BASE, w, 5.6, rx=1, fill="#1f7a45", stroke="#12502c")


def front(dev):
    """The long side with power and HDMI."""
    out = [rect(66 * MM, BASE - 60, 17.5 * MM, 60, **METAL), rect(24.5 * MM, BASE - 26, 17 * MM, 26, rx=2, fill="#8d9298", stroke="#5a5e64")]
    pins = "".join(rect(7 * MM + i * 10.16, BASE - 34, 2.6, 24, fill=GOLD) for i in range(20))
    out.append(el("g", rect(6 * MM, BASE - 12, 206, 12, fill="#17181a") + pins, id=f"{dev}-gpio"))
    out.append(pcb(85 * MM))
    out.append(usb_c(dev, "usb-c", "5 V 5 A USB-C", 11.2 * MM, BASE - 6.5))
    for i, mm in enumerate((25.8, 39.2)):
        x = mm * MM
        out.append(port(dev, f"hdmi{i}", "micro HDMI", (x - 14, BASE - 14, 28, 14),
                        [poly([(x - 13, BASE - 13), (x + 13, BASE - 13), (x + 13, BASE - 6), (x + 8, BASE - 1), (x - 8, BASE - 1), (x - 13, BASE - 6)],
                              fill="#0b0c0e", stroke="#c3c7cc", stroke_width=2)]))
    return View((-4, 8, 85 * MM + 8, 74), [], out)


def right(dev):
    """The short side with Ethernet and USB."""
    out = [pcb(56 * MM)]
    ex = 10.2 * MM
    shell = (ex - 32, BASE - 54, 64, 54)
    out.append(port(dev, "lan", "1G", shell, [rect(*shell, **METAL), *jack(ex, BASE - 45, "up", ("#e0a43a", "#5dd46a"))]))
    for pair, mm, tongue, speed in (("usb3", 29.1, "#2f6fd6", "5G USB-A"), ("usb2", 47, "#e8eaed", "480M USB-A")):
        x = mm * MM
        out.append(rect(x - 30, BASE - 64, 60, 64, **METAL))
        for i in range(2):
            out.append(usb_a(dev, f"{pair}-{'ab'[i]}", speed, x - 26, BASE - 60 + i * 31, 52, 25, tongue))
    return View((-4, 4, 56 * MM + 8, 78), [], out)


def top(dev):
    """The component side, GPIO header at the top, Ethernet at the lower right."""
    k = 85 * MM / 368  # the drawing's pixels, read at 110 dpi

    def box(x0, y0, x1, y1):
        return (x0 - 204) * k, (y0 - 206) * k, (x1 - x0) * k, (y1 - y0) * k

    def chip(x0, y0, x1, y1, fill="#17181a", stroke="#0b0c0e", **kw):
        return rect(*box(x0, y0, x1, y1), fill=fill, stroke=stroke, **kw)

    out = [chip(197, 304, 212, 351, "#8d9298", "#5a5e64", id=f"{dev}-microsd"),
           rect(0, 0, 85 * MM, 56 * MM, rx=12, fill="#1f7a45", stroke="#12502c", stroke_width=1.5, id=f"{dev}-case")]
    holes = ""
    for x in (3.5, 61.5):
        for y in (3.5, 52.5):
            holes += circle(x * MM, y * MM, 12, fill="#d9b45b", stroke="#12502c") + circle(x * MM, y * MM, 5.6, fill="#f4f5f7", stroke="#12502c")
    out.append(el("g", holes, id=f"{dev}-holes"))
    chips = [chip(235, 237, 281, 294), chip(316, 258, 379, 301), chip(431, 271, 483, 323), chip(239, 370, 266, 396),
             chip(310, 313, 385, 387, "#b4b8bd", "#6b7076"), chip(318, 326, 377, 374, "#c9ccd1", "#8d9298")]
    out.append(el("g", "".join(chips), id=f"{dev}-chips"))
    gx, gy, gw, gh = box(235, 211, 455, 232)
    pins = "".join(rect(gx + 5 + i * 10.16, gy + 3.5 + j * 9, 4, 4, fill=GOLD) for i in range(20) for j in range(2))
    out.append(port(dev, "gpio", "40-pin GPIO", (gx, gy, gw, gh), [rect(gx, gy, gw, gh, fill="#17181a", stroke="#0b0c0e"), pins]))
    # Flat cables and small headers on the board.
    for name, kind, spot in (("pcie", "PCIe 2.0 x1 FFC", (210, 296, 222, 341)), ("cam-disp-left", "MIPI CSI/DSI FFC", (409, 379, 421, 446)),
                             ("cam-disp-right", "MIPI CSI/DSI FFC", (436, 379, 448, 446)), ("fan", "4-pin fan", (487, 211, 499, 237)),
                             ("poe", "PoE header", (460, 397, 481, 418)), ("uart", "3-pin UART", (333, 425, 356, 440)),
                             ("battery", "RTC battery", (278, 422, 295, 434))):
        b = box(*spot)
        out.append(port(dev, name, kind, b, [rect(*b, fill="#e8e2d0", stroke="#6b7076"), rect(b[0] + 3, b[1] + 3, b[2] - 6, b[3] - 6, fill="#4a4d52")]))
    # The sockets that belong to the side views, from above.
    socks = [chip(234, 423, 271, 455, "#c3c7cc", "#6b7076"), chip(302, 419, 330, 456, "#c3c7cc", "#6b7076"),
             chip(360, 419, 388, 456, "#c3c7cc", "#6b7076"), chip(511, 214, 585, 276, "#c3c7cc", "#6b7076"),
             chip(511, 293, 585, 354, "#c3c7cc", "#6b7076"), chip(493, 370, 585, 440, "#c3c7cc", "#6b7076")]
    out.append(el("g", "".join(socks), id=f"{dev}-sockets"))
    return View((-10, -4, 364, 238), [], out)


VIEWS = {"top": top, "front": front, "right": right}
