"""Sonos Roam, 62 x 60 x 168 mm, standing.

After Sonos' pictures of the Roam 2, which has the same case; its Bluetooth button is left out.
"""

from shapes import *

W, D, H = 62 * MM, 60 * MM, 168 * MM
K = H / 808  # picture pixels, height


def body(dev, feet):
    defs = ['<linearGradient id="%s-body"><stop offset="0" stop-color="#2e2f30"/><stop offset="0.25" stop-color="#1c1d1e"/><stop offset="0.75" stop-color="#1c1d1e"/><stop offset="1" stop-color="#2e2f30"/></linearGradient>' % dev]
    out = [el("g", "".join(circle(W / 2 + x * MM, py * K, 10, fill="#0f1011", stroke="#2a2c2f") for x in feet for py in (84, 725)), id=f"{dev}-feet"),
           rect(0, 0, W, H, rx=8, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1.5)]
    return defs, out


def seams():
    return path(f"M1 {n(15 * K)} H{W - 1} M1 {n(792 * K)} H{W - 1}", stroke="#3a3c3f", stroke_width=1.2, fill="none")


def front(dev):
    defs, out = body(dev, [-29.3])
    d = "".join(f"M{10 + (3 if i % 2 else 0)} {n(26 * K + i * 6)} H{W - 10}" for i in range(int(756 * K / 6)))
    out += [seams(), path(d, id=f"{dev}-grille", stroke="#0b0c0e", stroke_width=3.4, stroke_linecap="round", stroke_dasharray="0.1 6", fill="none")]
    out.append(circle(W / 2, 48 * K, 1.8, id=f"{dev}-led", fill="#e8eaed"))
    y = 157 * K
    out.append(text(W / 2, y, "SONOS", 32, "#e8eaed", font_weight="bold", letter_spacing=3, transform=f"rotate(90 {n(W / 2)} {n(y)}) translate(0 11)"))
    return View((-12, -4, W + 24, H + 8), defs, out)


def rear(dev):
    defs, out = body(dev, [15.5, 29.3])
    c = W / 2
    out += [out.pop(0), seams()]
    out.append(rect(c - 6, 470 * K, 12, 72 * K, rx=5, id=f"{dev}-button-power", fill="#28292b", stroke="#08090a", stroke_width=1.5))
    out.append(path(f"M{n(c - 3)} {n(447 * K)} a5 5 0 1 0 6 0 M{n(c)} {n(444 * K)} v6", stroke="#77797c", stroke_width=1.3, fill="none"))
    out.append(usb_c(dev, "usb-c", c, 592 * K, 36, 11, upright=True))
    return View((-12, -4, W + 24, H + 8), defs, out)


def top(dev):
    def P(px, py):
        return f"{n((px - 204) * W / 492)} {n((py - 205) * D / 476)}"

    pts = [(520, 205), (560, 238), (590, 290), (625, 350), (650, 400), (672, 440), (690, 475), (696, 500), (696, 525), (696, 600), (640, 681), (450, 681)]
    left = [(900 - x, y) for x, y in reversed(pts[:-1])] + [(450, 205)]
    curve = " ".join(f"C{P(*q[0])} {P(*q[1])} {P(*q[2])}" for q in (s[i:i + 3] for s in (pts, left) for i in range(0, 12, 3)))
    ink = {"stroke": "#77797c", "stroke_width": 2, "fill": "none"}

    def at(px, py):
        return (px - 204) * W / 492, (py - 205) * D / 476

    out = [el("g", "".join(circle(*at(px, py), 10, fill="#0f1011") for px, py in ((327, 270), (220, 457))), id=f"{dev}-feet"),
           path(f"M{P(450, 205)} {curve} Z", id=f"{dev}-case", fill="#1e1f20", stroke="#0b0c0e", stroke_width=1.5),
           circle(*at(450, 284), 1.8, id=f"{dev}-led", fill="#e8eaed")]
    x, y = at(450, 350)
    out.append(el("g", rect(x - 3, y - 8, 6, 12, rx=3, **ink) + path(f"M{n(x - 6)} {n(y)} q6 12 12 0 M{n(x)} {n(y + 6)} v5", **ink), id=f"{dev}-button-microphone"))
    for px, name, d in ((312, "volume-down", "m-10 0 h20"), (450, "play", "m-11 -9 l9 9 l-9 9 m14 -18 v18 m7 -18 v18"), (587, "volume-up", "m-9 0 h18 m-9 -9 v18")):
        out.append(path(f"M{P(px, 545)} {d}", id=f"{dev}-button-{name}", **ink))
    return View((-8, -4, W + 16, D + 8), [], out)


VIEWS = {"front": front, "rear": rear, "top": top}
