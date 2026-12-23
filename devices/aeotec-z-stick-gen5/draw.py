"""Aeotec Z-Stick Gen5, 28.5 x 88 x 10 mm with the plug.

After the maker's straight pictures of both faces.
"""

from shapes import *

W, L, PLUG = 28.5 * MM, 88 * MM, 14 * MM
INK = "#6b7076"


def usb_plug(dev, name, cx, y, h):
    """A USB-A plug seen from above, its tip at y."""
    x, w = cx - 24, 48
    holes = "".join(rect(cx + a - 4.5, y + h * 0.42, 9, 9, rx=1, fill="#2a2d31", stroke="#7d8186", stroke_width=0.6) for a in (-11, 11))
    return port(dev, name, (x, y, w, h), [rect(x, y, w, h, rx=1, fill="#c9ccd0", stroke="#6b7076"), holes])


def body(dev, fill):
    a, b = PLUG, L
    return path(f"M0 {a + 22} C0 {a + 7} 24 {a} {W / 2} {a} S{W} {a + 7} {W} {a + 22} V{b - 22} C{W} {b - 7} {W - 24} {b} {W / 2} {b} S0 {b - 7} 0 {b - 22} Z",
                id=f"{dev}-case", fill=fill, stroke="#b4b8bd", stroke_width=1.2)


def top(dev):
    cx, cy, r = W / 2, PLUG + 106.5, 31.5
    x, y = r * 0.515, r * 0.857
    out = [usb_plug(dev, "usb", cx, 0, PLUG + 2), body(dev, "#ececed"),
           path(f"M{n(cx - x)} {n(cy - y)} A{r} {r} 0 1 0 {n(cx + x)} {n(cy - y)}", id=f"{dev}-button",
                fill="none", stroke="#12bfe6", stroke_width=8.5, stroke_linecap="round"),
           text(cx + 6.5, PLUG + 231, "AEOTEC", 18, INK, transform=f"rotate(-90 {n(cx + 6.5)} {PLUG + 231})", textLength=74)]
    return View((-4, -4, W + 8, L + 8), [], out)


def bottom(dev):
    out = [usb_plug(dev, "usb", W / 2, 0, PLUG + 2), body(dev, "#f6f7f8")]
    lines = "".join(text(0, y, s, 7, INK, "start", font_weight="bold" if y == 0 else "normal") for y, s in ((0, "Z-Stick Gen5+"), (11, "Model: ZW090")))
    logo = (rect(0, 0, 51, 41, rx=5, fill="none", stroke="#55585d", stroke_width=1.5)
            + text(25.5, 18, "Z-WAVE", 10, "#55585d", font_weight="bold") + text(25.5, 34, "PLUS", 10, "#55585d", font_weight="bold"))
    out += [el("g", lines, transform="translate(44 258) rotate(-90)"), el("g", logo, transform="translate(34 321) rotate(-90)"),
            circle(99, 303, 3.2, id=f"{dev}-led", fill="#3a3d41")]
    return View((-4, -4, W + 8, L + 8), [], out)


VIEWS = {"top": top, "bottom": bottom}
