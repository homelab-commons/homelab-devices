"""IKEA KAJPLATS E27 470 lm bulb with opal glass, 60 x 110 mm.

After IKEA's straight product picture.
"""

from shapes import *

W, H = 60 * MM, 110 * MM
KX, KY = W / 383, H / 730


def X(px):
    return (px - 170) * KX


def Y(px):
    return (px - 35) * KY


def P(x, y):
    return f"{n(X(x))} {n(Y(y))}"


def front(dev):
    c = 361.5
    glass = (f"M{P(c, 35)} C{P(468, 35)} {P(553, 118)} {P(553, 223)} C{P(553, 278)} {P(538, 312)} {P(520, 340)} "
             f"H{X(203):.2f} C{P(185, 312)} {P(170, 278)} {P(170, 223)} C{P(170, 118)} {P(255, 35)} {P(c, 35)} Z")
    collar = f"M{P(203, 340)} H{X(520):.2f} C{P(482, 400)} {P(468, 455)} {P(454, 552)} H{X(269):.2f} C{P(255, 455)} {P(241, 400)} {P(203, 340)} Z"
    out = [path(glass, id=f"{dev}-glass", fill="#f7f7f4", stroke="#b9bcbf", stroke_width=1.5),
           path(collar, id=f"{dev}-case", fill="#eef0f0", stroke="#b9bcbf", stroke_width=1.5),
           rect(X(326), Y(481), 77 * KX, 29 * KY, fill="#aeb1b4"),
           text(X(364.5), Y(503), "IKEA", 6.5, "#fff", font_weight="bold"),
           rect(X(276), Y(552), 171 * KX, 150 * KY, id=f"{dev}-base", fill="#b9bcc0", stroke="#6b7076")]
    out += [path(f"M{P(272, y + 14)} L{P(451, y)}", stroke="#6b7076", stroke_width=3, stroke_linecap="round")
            for y in (570, 603, 636, 669)]
    out.append(path(f"M{P(280, 702)} H{X(443):.2f} L{P(400, 741)} Q{P(398, 765)} {P(c, 765)} Q{P(325, 765)} {P(323, 741)} Z",
                    fill="#e6e7e5", stroke="#8d9298"))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
