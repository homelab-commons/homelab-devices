"""Ulanzi TC001, 200.58 x 70.25 x 31.86 mm.

After photos taken from slightly above; the outline follows the maker's size.
"""

from shapes import *

W, H = 200.58 * MM, 70.25 * MM
PITCH = 5.15 * MM
DIGITS = {"1": "26227", "2": "71747", "3": "71717", "4": "55711", ":": "02020"}


def front(dev):
    out = [rect(0, 0, W, H, rx=36, id=f"{dev}-case", fill="#e6e4df", stroke="#a9a7a1", stroke_width=1.5),
           rect(6, 6, W - 12, H - 12, rx=30, id=f"{dev}-screen", fill="#0b0c0e", stroke="#000")]
    # A time in a 3 x 5 font on the 32 x 8 matrix.
    x0, y0 = W / 2 - 16 * PITCH, H / 2 - 4 * PITCH
    out.append(rect(x0, y0, 32 * PITCH, 8 * PITCH, id=f"{dev}-matrix", fill="#101113"))
    lit, col = "", 7
    for ch in "12:34":
        for row, bits in enumerate(DIGITS[ch]):
            lit += "".join(rect(x0 + (col + i) * PITCH + 1, y0 + (row + 2) * PITCH + 1, PITCH - 2, PITCH - 2, rx=2, fill="#e8eaed")
                           for i in range(3) if int(bits) >> (2 - i) & 1)
        col += 4
    out.append(el("g", lit, id=f"{dev}-reading"))
    return View((-4, -4, W + 8, H + 8), [], out)


def rear(dev):
    defs = [gradient(f"{dev}-body", "#eceef2", "#d9dbe2")]
    out = [rect(0, 0, W, H, rx=36, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#a9acb5", stroke_width=1.5),
           rect(8, H * 0.05, W - 16, H * 0.79, rx=22, id=f"{dev}-panel", fill="#cfd2da", stroke="#b4b8c2", stroke_width=2)]
    slots = "".join(rect(44 + i * 12 + (j % 2) * 6, H * 0.19 + j * 14.4, 4, 8, rx=2, fill="#8f939e") for j in range(10) for i in range(60))
    out.append(el("g", slots, id=f"{dev}-grille"))
    y = H * 0.915
    out.append(circle(W / 2 - 45, y, 2.8, id=f"{dev}-led", fill="#17181a"))
    out.append(usb_c(dev, "usb-c", W / 2, y, 34, 11.5))
    out.append(circle(W / 2 + 41, y, 2, id=f"{dev}-reset", fill="#5a5e68"))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
