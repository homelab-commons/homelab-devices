"""Linkind security keypad ZS130000078.

After a slightly angled product picture; size assumed, about 80 x 132 mm."""

from shapes import *

W, H = 320, 528
INK = "#3a3d40"


def front(dev):
    out = [rect(0, 0, W, H, rx=58, id=f"{dev}-case", fill="#f6f6f5", stroke="#b9bcc0", stroke_width=1.5),
           text(W / 2 - 4, 46, "Linkind", 36, "#8d9298")]
    out += [circle(x, 105, 10, fill="none", stroke="#d3d5d7", stroke_width=2) for x in (92, 156, 220)]
    keys = ["123", "456", "789", "\u00d70\u2713"]
    for row, line in enumerate(keys):
        for col, key in enumerate(line + "\u26e8"):
            x, y = 48 + col * 73, 192 + row * 82
            sos = row == 3 and col == 3
            out.append(circle(x, y, 24, fill="#c8201c" if sos else "#fbfbfb", stroke="#8d9298", stroke_width=1.5))
            out.append(text(x, y + 9, "SOS" if sos else key, 16 if sos else 26, "#ffffff" if sos else INK))
    out += [circle(x, 484, 4, fill=INK) for x in (136, 184)]
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
