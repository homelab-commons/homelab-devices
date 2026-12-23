"""Ulanzi TC002, 205 mm wide.

After a straight photo; the case is 70 mm high in it, 81 mm with the knob.
"""

from shapes import *

W, H, TOP = 205 * MM, 70.2 * MM, 10.7 * MM
K = W / 1115
PITCH = 20.2 * K
DIGITS = {"1": "26227", "2": "71747", "3": "71717", "4": "55711"}


def front(dev):
    out = [rect(123 * K, -TOP, 143 * K, TOP + 2, rx=8, id=f"{dev}-knob", fill="#c0312b", stroke="#7d1f1b", stroke_width=1.5),
           rect(346 * K, -24 * K, 636 * K, 18 * K, rx=9 * K, id=f"{dev}-top-bar", fill="#17181a"),
           rect(368 * K, -8 * K, 590 * K, 9 * K, fill="#0b0c0e"),
           rect(0, 0, W, H, rx=12, id=f"{dev}-case", fill="#e6e4df", stroke="#a9a7a1", stroke_width=1.5),
           rect(7, 7, W - 14, H - 14, rx=6, id=f"{dev}-screen", fill="#0b0c0e", stroke="#000")]
    # A time on the 52 x 16 matrix, each point of the 3 x 5 font two pixels wide.
    x0, y0 = W / 2 - 26 * PITCH, 26 * K
    out.append(rect(x0, y0, 52 * PITCH, 16 * PITCH, id=f"{dev}-matrix", fill="#101113"))
    lit = set()
    for col, ch in zip((11, 19, 29, 37), "1234"):
        lit |= {(col + 2 * i + a, 3 + 2 * r + b) for r, bits in enumerate(DIGITS[ch]) for i in range(3) if int(bits) >> (2 - i) & 1 for a in (0, 1) for b in (0, 1)}
    lit |= {(c, r) for c in (26, 27) for r in (5, 6, 9, 10)}
    out.append(el("g", "".join(rect(x0 + c * PITCH + 1, y0 + r * PITCH + 1, PITCH - 2, PITCH - 2, rx=2, fill="#e8eaed") for c, r in sorted(lit)), id=f"{dev}-reading"))
    out.append(text(36 * K, H - 14 * K, "U-Clock TC002", 9, "#6b7076", "start"))
    out.append(text(W - 36 * K, H - 14 * K, "Pixbar", 9, "#6b7076", "end"))
    return View((-4, -TOP - 4, W + 8, H + TOP + 8), [], out)


VIEWS = {"front": front}
