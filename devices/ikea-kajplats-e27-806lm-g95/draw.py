"""IKEA KAJPLATS E27 806 lm G95 bulb with clear glass, 95 x 138 mm.

After IKEA's straight product picture.
"""

from shapes import *

W, H = 95 * MM, 138 * MM
K = W / 479


def X(px):
    return (px - 136.5) * K


def Y(px):
    return (px - 40) * H / 702


def P(x, y):
    return f"{n(X(x))} {n(Y(y))}"


def front(dev):
    glass = (f"M{P(376, 40)} C{P(508, 40)} {P(615.5, 147)} {P(615.5, 279)} C{P(615.5, 385)} {P(548, 462)} {P(490, 500)} "
             f"C{P(464, 517)} {P(462, 530)} {P(462, 560)} V{n(Y(567))} Q{P(462, 588)} {P(440, 590)} H{n(X(312))} "
             f"Q{P(290, 588)} {P(290, 567)} V{n(Y(560))} C{P(290, 530)} {P(288, 517)} {P(262, 500)} "
             f"C{P(204, 462)} {P(136.5, 385)} {P(136.5, 279)} C{P(136.5, 147)} {P(244, 40)} {P(376, 40)} Z")
    out = [path(glass, id=f"{dev}-glass", fill="#f4f3ee", stroke="#aeb1b4", stroke_width=1.5)]
    fil = "".join(path(f"M{P(a, 120)} L{P(b, 470)}", stroke="#f0c25a", stroke_width=4, stroke_linecap="round")
                  for a, b in ((323, 298), (357, 348), (392, 403), (424, 450)))
    out.append(el("g", fil, id=f"{dev}-filaments"))
    out += [path(f"M{P(357, 590)} V{n(Y(410))} L{P(323, 120)} H{n(X(424))} L{P(393, 410)} V{n(Y(590))}", fill="none", stroke="#aeb1b4", stroke_width=1.2),
            rect(X(341), Y(534), 66 * K, 26 * H / 702, rx=6, fill="#55585d"),
            text(X(374), Y(552), "IKEA", 6.5, "#fff", font_weight="bold"),
            rect(X(308), Y(588), 132 * K, 124 * H / 700, id=f"{dev}-base", fill="#8d9298", stroke="#55595f")]
    out += [path(f"M{P(308, y + 11)} L{P(440, y)}", stroke="#55595f", stroke_width=3, stroke_linecap="round")
            for y in (602, 624, 646, 668, 690)]
    out.append(path(f"M{P(312, 712)} H{n(X(436))} L{P(404, 727)} Q{P(400, 742)} {P(374, 742)} Q{P(348, 742)} {P(344, 727)} Z",
                    fill="#e6e7e5", stroke="#8d9298"))
    return View((-4, -4, W + 8, H + 8), [], out)


VIEWS = {"front": front}
