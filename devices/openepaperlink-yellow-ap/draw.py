"""OpenEPaperLink Yellow AP in the printed ATC1441 case, 70 x 44 x 19 mm.

After the project's picture, taken at an angle.
"""

from shapes import *

W, H = 70 * MM, 44 * MM


def front(dev):
    c = 14
    outline = [(c, 0), (W - c, 0), (W, c), (W, H - c), (W - c, H), (c, H), (0, H - c), (0, c)]
    face = [(9, 46), (W - 9, 46), (W - 5, 52), (W - 5, H - 12), (W - 12, H - 5), (12, H - 5), (5, H - 12), (5, 52)]
    out = [poly(outline, id=f"{dev}-case", fill="#6d3fc0", stroke="#4a2a87", stroke_width=1.2),
           poly(face, fill="#7a4bd0", stroke="#5b34a3", stroke_width=0.8),
           rect(64, 50, 196, 108, rx=2, fill="#5b34a3", stroke="#4a2a87"),
           rect(76, 58, 176, 92, rx=2, id=f"{dev}-screen", fill="#0b0c0e"),
           text(164, 82, "OpenEpaperLink AP", 15, "#e0452f", font_weight="bold"),
           text(86, 108, "Channel: 11", 10, "#e8eaed", "start"), text(86, 126, "Tag count: 0", 10, "#e8eaed", "start")]
    for i, y in enumerate((76, 132)):
        out.append(el("g", circle(34, y, 9, fill="#4a2a87") + circle(34, y, 6.5, fill="#8a5fdb", stroke="#4a2a87", stroke_width=0.8), id=f"{dev}-button{i + 1}"))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
