"""Shapes shared by the device drawings (standard library only).

All sizes are in drawing units: 4 units = 1 mm, in every file.
"""

from typing import NamedTuple

MM = 4
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"
GOLD = "#d9b45b"


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def attrs(kw):
    return "".join(
        f' {k.rstrip("_").replace("_", "-")}="{n(v) if isinstance(v, (int, float)) else v}"'
        for k, v in kw.items()
    )


def el(tag, body=None, **kw):
    return f"<{tag}{attrs(kw)}/>" if body is None else f"<{tag}{attrs(kw)}>{body}</{tag}>"


def rect(x, y, w, h, **kw):
    return el("rect", x=x, y=y, width=w, height=h, **kw)


def circle(x, y, r, **kw):
    return el("circle", cx=x, cy=y, r=r, **kw)


def path(d, **kw):
    return el("path", d=d, **kw)


def poly(points, **kw):
    return path("M" + " L".join(f"{n(x)} {n(y)}" for x, y in points) + " Z", **kw)


def text(x, y, s, size=8, fill="#e8eaed", anchor="middle", **kw):
    return el("text", s, x=x, y=y, font_family=FONT, font_size=size, fill=fill, text_anchor=anchor, **kw)


def gradient(id_, top, bottom):
    stops = el("stop", offset="0", stop_color=top) + el("stop", offset="1", stop_color=bottom)
    return el("linearGradient", stops, id=id_, x1="0", y1="0", x2="0", y2="1")


# Port data of the device being drawn, by port name; build.py fills it from device.json.
PORTS = {}


def port(dev, name, box, body):
    """A port with its invisible frame. Its data comes from device.json."""
    x, y, w, h = box
    pid = f"{dev}-port-{name}"
    data = PORTS.get(name, {})  # tools/check.py reports a port without data
    mark = rect(x, y, w, h, rx=2.5, id=f"{pid}-mark", fill="none", stroke="none", stroke_width=3)
    title = ", ".join([name, *(v for k, v in data.items() if k != "label")])
    return el("g", el("title", title) + "".join(body) + mark,
              id=pid, class_="port", data_port=name, **{f"data_{k}": v for k, v in data.items()})


def jack(cx, top, tab, leds=None):
    """RJ45 opening, 46 x 38 units; `tab` is the side of the latch."""
    pts = [(-23, 0), (23, 0), (23, 26), (14, 26), (14, 32), (9.5, 32), (9.5, 38),
           (-9.5, 38), (-9.5, 32), (-14, 32), (-14, 26), (-23, 26)]
    up = tab == "up"

    def at(y):
        return top + (38 - y if up else y)

    out = [poly([(cx + x, at(y)) for x, y in pts], fill="#0b0c0e", stroke="#000", stroke_width=0.6)]
    for i in range(8):
        a, b = sorted((at(1.5), at(11)))
        out.append(rect(cx - 15.2 + i * 4.1, a, 1.7, b - a, fill=GOLD))
    if leds:
        for side, colour in zip((-1, 1), leds):
            out.append(rect(cx + side * 19 - 4.5, top + (1 if up else 32), 9, 5, rx=1, fill=colour))
    return out


def screw(x, y, r=7):
    hexagon = [(3.4, 0), (1.7, 3), (-1.7, 3), (-3.4, 0), (-1.7, -3), (1.7, -3)]
    return circle(x, y, r, fill="#8d9298", stroke="#1b1d20") + poly(
        [(x + a * r / 7, y + b * r / 7) for a, b in hexagon], fill="#2a2d31")


def led(x, y, colour="#5dd46a", id_=None, r=2.4):
    kw = {"id": id_} if id_ else {}
    return circle(x, y, r, fill=colour, stroke="#0b0c0e", stroke_width=0.6, **kw)


def usb_a(dev, name, x, y, w=52, h=24, tongue="#2f6fd6"):
    """A USB-A socket."""
    inner = rect(x + 4, y + 3, w - 8, h - 12, fill=tongue)
    return port(dev, name, (x, y, w, h),
                [rect(x, y, w, h, rx=1.5, fill="#0b0c0e", stroke="#b4b8bd", stroke_width=2.5), inner])


def barrel(dev, name, cx, cy, r=12):
    return port(dev, name, (cx - r - 2, cy - r - 2, 2 * r + 4, 2 * r + 4),
                [circle(cx, cy, r, fill="#8d9298", stroke="#17181a"), circle(cx, cy, r * 0.7, fill="#0b0c0e"),
                 circle(cx, cy, r * 0.22, fill=GOLD)])


def usb_c(dev, name, cx, cy, w=36, h=13, upright=False):
    """A USB-C socket, centred on cx, cy."""
    if upright:
        w, h = h, w
    x, y = cx - w / 2, cy - h / 2
    tongue = rect(cx - 1.3, y + 8, 2.6, h - 16, fill="#8d9298") if upright else rect(x + 8, cy - 1.3, w - 16, 2.6, fill="#8d9298")
    return port(dev, name, (x - 1, y - 1, w + 2, h + 2),
                [rect(x, y, w, h, rx=min(w, h) / 2, fill="#0b0c0e", stroke="#8d9298", stroke_width=1.5), tongue])


def audio(dev, name, cx, cy, r=8):
    return port(dev, name, (cx - r - 2, cy - r - 2, 2 * r + 4, 2 * r + 4),
                [circle(cx, cy, r, fill="#17181a", stroke="#6b7076"), circle(cx, cy, r * 0.6, fill="#0b0c0e")])


def sma(dev, name, cx, cy):
    """An antenna socket seen head-on."""
    return port(dev, name, (cx - 16, cy - 16, 32, 32),
                [circle(cx, cy, 14, fill=GOLD, stroke="#7d6427"), circle(cx, cy, 9, fill="#b8923d", stroke="#7d6427"),
                 circle(cx, cy, 5.5, fill="#f0ead9"), circle(cx, cy, 1.6, fill="#6b5420")])


class View(NamedTuple):
    """One side of a device: box = (x, y, width, height), then SVG snippets."""

    box: tuple
    defs: list
    body: list
