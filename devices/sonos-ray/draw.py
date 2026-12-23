"""Sonos Ray, 557 x 93 x 70 mm.

After Sonos' pictures, which look down on the device a little; only the upright faces are drawn.
"""

from shapes import *

W, H = 557 * MM, 70 * MM
K = W / 1600


def front(dev):
    defs = [gradient(f"{dev}-body", "#242526", "#191a1b")]
    out = [rect(0, 0, W, H, rx=H * 0.48, id=f"{dev}-case", fill="#2c2d2e", stroke="#0b0c0e", stroke_width=1.5),
           rect(8, 8, W - 16, H - 16, rx=H * 0.45, id=f"{dev}-grille", fill=f"url(#{dev}-body)", stroke="#101112", stroke_width=1.5),
           rect(W / 2 - 8, 28, 16, 4, rx=2, id=f"{dev}-led", fill="#e8eaed"),
           text(W / 2, H * 0.55, "SONOS", 40, "#4a4c4e", font_weight="bold", letter_spacing=3)]
    return View((-4, -4, W + 8, H + 8), defs, out)


def rear(dev):
    k = 522 * MM / 1562  # the rear face is narrower than the front

    def X(px):
        return W / 2 + (px - 800) * k

    def Y(px):
        return H - (938 - px) * H / 191

    defs = [gradient(f"{dev}-body", "#232425", "#1b1c1d")]
    out = [rect(0, 0, W, H, rx=H * 0.48, id=f"{dev}-case", fill="#333435", stroke="#0b0c0e", stroke_width=1.5),
           rect(X(19), 6, 1562 * k, H - 6, rx=H * 0.46, fill=f"url(#{dev}-body)", stroke="#0e0f10", stroke_width=1.5)]
    out.append(el("g", "".join(circle(X(px), Y(847), 16, fill="#0b0c0e", stroke="#3f4244", stroke_width=2) + circle(X(px), Y(847), 8, fill="#6b7076") for px in (475, 1125)), id=f"{dev}-threads"))
    a, b, t = X(600), X(1000), Y(842)
    out.append(path(f"M{n(a)} {H + 1} V{n(t + 45)} Q{n(a + 4)} {n(t)} {n(a + 50)} {n(t)} H{n(b - 50)} Q{n(b - 4)} {n(t)} {n(b)} {n(t + 45)} V{H + 1} Z", id=f"{dev}-recess", fill="#0c0d0e"))
    out.append(path(f"M{n(a + 12)} {n(Y(921))} V{n(t + 45)} Q{n(a + 14)} {n(t + 4)} {n(a + 54)} {n(t + 4)} H{n(b - 54)} Q{n(b - 14)} {n(t + 4)} {n(b - 12)} {n(t + 45)} V{n(Y(921))} Z", fill="#262728"))
    y, r = Y(878), 28.5 * k

    def ring(px):
        return circle(X(px), y, r, fill="#212223", stroke="#101112", stroke_width=1.5)

    x = X(655)
    out.append(el("g", ring(655) + "".join(circle(x + s * 6, y, 5, fill="none", stroke="#8d9298", stroke_width=2) for s in (-1, 1)), id=f"{dev}-button-join"))
    x = X(752)
    out.append(port(dev, "power", (x - r, y - r, 2 * r, 2 * r), [ring(752), rect(x - 34, y - 20, 68, 34, rx=17, fill="#08090a"),
                                                                 circle(x - 16, y - 3, 4.5, fill="#aeb3b9"), circle(x + 16, y - 3, 4.5, fill="#aeb3b9")]))
    x = X(849)
    out.append(port(dev, "optical", (x - r, y - r, 2 * r, 2 * r), [ring(849), rect(x - 20, y - 20, 40, 40, fill="#1b1c1d", stroke="#4a4d52", stroke_width=1.5),
                                                                   poly([(x + p, y + q) for p, q in ((-10, -13), (10, -13), (13, -9), (13, 12), (-13, 12), (-13, -9))], fill="#08090a", stroke="#6b7076")]))
    x = X(945)
    out.append(port(dev, "ethernet", (x - r, y - r, 2 * r, 2 * r), [ring(945), *jack(x, y - 18, "down")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"front": front, "rear": rear}
