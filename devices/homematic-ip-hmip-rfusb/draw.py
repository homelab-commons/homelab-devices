"""Homematic IP HmIP-RFUSB, 28 x 84 x 11.5 mm without the plug.

After ELV's pictures of the case parts (straight) and of the stick (at an angle).
"""

from shapes import *

W, L, PLUG = 28 * MM, 84 * MM, 14 * MM


def usb_plug(dev, name, cx, y, h):
    """A USB-A plug seen from above, its tip at y."""
    x, w = cx - 24, 48
    holes = "".join(rect(cx + a - 4.5, y + h * 0.42, 9, 9, rx=1, fill="#2a2d31", stroke="#7d8186", stroke_width=0.6) for a in (-11, 11))
    return port(dev, name, (x, y, w, h), [rect(x, y, w, h, rx=1, fill="#c9ccd0", stroke="#6b7076"), holes])


def top(dev):
    y0, end, cy, r = PLUG, PLUG + 64.3 * MM, PLUG + 70.5 * MM, 13.5 * MM
    out = [usb_plug(dev, "usb", W / 2, 0, PLUG + 2),
           rect(1.5, end - 46, W - 3, 46, fill="#c4c7ca"), circle(W / 2, cy, r, fill="#e9eaeb", stroke="#b4b8bd"),
           path(f"M4 {y0} H{W - 4} Q{W} {y0} {W} {y0 + 4} V{n(end)} H{n(W - 1.5)} A57 57 0 0 0 1.5 {n(end)} H0 V{y0 + 4} Q0 {y0} 4 {y0} Z",
                id=f"{dev}-case", fill="#f2f3f3", stroke="#b4b8bd", stroke_width=1.2),
           circle(W / 2, cy, 40, fill="#dfe1e3", stroke="#c9ccd0"), circle(W / 2, cy + 3, 30, fill="#e9eaeb"),
           circle(W / 2, y0 + 53.5 * MM - 6, 4.2, id=f"{dev}-led", fill="#dfe1e3", stroke="#aeb3b9")]
    return View((-4, -4, W + 8, PLUG + L + 8), [], out)


VIEWS = {"top": top}
