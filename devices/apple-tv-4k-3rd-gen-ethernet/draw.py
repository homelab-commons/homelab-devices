"""Apple TV 4K (3rd generation, Wi-Fi + Ethernet), 93 x 93 x 31 mm.

After Apple's straight pictures. The logo on the top is not drawn.
"""

from shapes import *

W, H = 93 * MM, 31 * MM
K = W / 467


def X(px):
    return (px - 70) * K


def Y(px):
    return (px - 222) * H / 159


def top(dev):
    r = 82
    defs = [gradient(f"{dev}-body", "#434343", "#171717")]
    out = [path(f"M0 {W / 2} V{r + 14} Q0 0 {r + 14} 0 H{W - r - 14} Q{W} 0 {W} {r + 14} V{W - r - 14} Q{W} {W} {W - r - 14} {W} H{r + 14} Q0 {W} 0 {W - r - 14} Z",
                id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=1)]
    return View((-4, -4, W + 8, W + 8), defs, out)


def rear(dev):
    stops = (("0", "#3a3a3a"), ("0.02", "#050505"), ("0.045", "#050505"), ("0.05", "#4d4d4d"), ("0.2", "#101010"), ("0.8", "#101010"),
             ("0.95", "#8a8a8a"), ("0.955", "#050505"), ("0.98", "#050505"), ("1", "#3a3a3a"))
    defs = [el("linearGradient", "".join(el("stop", offset=o, stop_color=c) for o, c in stops), id=f"{dev}-body")]
    out = [poly([(X(88), Y(364)), (X(519), Y(364)), (X(480), H - 1), (X(440), H), (X(167), H), (X(127), H - 1)], fill="#232323"),
           rect(0, 0, W, Y(365), rx=2.5, id=f"{dev}-case", fill=f"url(#{dev}-body)", stroke="#0b0c0e", stroke_width=0.8)]
    x, y, w, h = X(143), Y(277), 81 * K, 41 * K
    r, cy = h / 2, y + h / 2
    out.append(port(dev, "power", (x, y, w, h),
                    [circle(x + r, cy, r, fill="#333"), circle(x + w - r, cy, r, fill="#333"), rect(x + r, cy - 9, w - h, 18, fill="#333"),
                     *(circle(X(p), Y(297), 7, fill="#8c827b") + circle(X(p), Y(297), 4, fill="#f4f4f4", stroke="#17181a") for p in (161, 206))]))
    lan = (X(270), Y(266), 66 * K, 53 * K)
    out.append(port(dev, "ethernet", lan, [rect(*lan, rx=2, fill="#3a3a3a"), *jack(X(303), Y(266) + 2, "up")]))
    x, y, w, h = X(380), Y(284), 73 * K, 26 * K
    out.append(port(dev, "hdmi", (x, y, w, h),
                    [poly([(x, y), (x + w, y), (x + w, y + 11), (x + w - 10, y + h), (x + 10, y + h), (x, y + 11)], fill="#3a3a3a"),
                     rect(x + 6, y + 8, w - 12, 5, rx=2, fill="#0b0c0e")]))
    return View((-4, -4, W + 8, H + 8), defs, out)


VIEWS = {"top": top, "rear": rear}
