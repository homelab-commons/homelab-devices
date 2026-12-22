#!/usr/bin/env python3
"""Draw every device from devices/<slug>/draw.py and device.json.

Writes devices/<slug>/<slug>-<view>.svg, one <slug>-sheet.svg per device,
preview.svg and the device table in README.md.

Usage: python3 tools/build.py          write the files
       python3 tools/build.py --check  only report files that are out of date
"""

import json
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import shapes  # noqa: E402
from shapes import MM, el, n, rect, text  # noqa: E402

GAP = 40
INK = "#59636e"
# The first four are NetBox's lists; NetBox has none for USB, HDMI, antennas and so on.
PORT_LISTS = ("interfaces", "power-ports", "power-outlets", "console-ports", "other-ports")
SIDES = ("front", "rear", "left", "right", "top", "bottom")
# How far a view can be trusted, with its mark in the README.
ACCURACY = {"exact": "●", "partial": "◐", "approximate": "○"}


def port_specs(record):
    """Every port of a device by name, in the order of the lists."""
    return {p["name"]: p for key in PORT_LISTS for p in record.get(key, [])}


def speed(mbps):
    return f"{mbps / 1000:g}G" if mbps >= 1000 else f"{mbps:g}M"


def voltage(spec):
    low, high = spec["voltage_min"], spec["voltage_max"]
    return f"{low:g}{f'-{high:g}' if high != low else ''} V {spec['supply'].upper()}"


def port_data(spec):
    """The data-* attributes of a port."""
    data = {}
    if "label" in spec:
        data["label"] = spec["label"]
    data["type"] = spec.get("type")
    if "speed_mbps" in spec:
        data["speed"] = speed(spec["speed_mbps"])
    if {"supply", "voltage_min", "voltage_max"} <= set(spec):
        data["voltage"] = voltage(spec)
    if "poe_mode" in spec:
        kind = spec["poe_type"].split("-")[-1].removeprefix("ieee") if "poe_type" in spec else "other"
        data["poe"] = f"{spec['poe_mode']} {kind}"
    return data


def load():
    """Yield (record, {view: View}) for every device, sorted by slug."""
    for file in sorted(ROOT.glob("devices/*/device.json")):
        slug = file.parent.name
        record = json.loads(file.read_text()) | {"slug": slug}
        draw = runpy.run_path(str(file.parent / "draw.py"))["VIEWS"]
        if set(draw) != set(record["views"]):
            sys.exit(f"{slug}: device.json has {sorted(record['views'])}, draw.py has {sorted(draw)}")
        shapes.PORTS.clear()
        shapes.PORTS.update({name: port_data(spec) for name, spec in port_specs(record).items()})
        yield record, {view: draw[view](f"{slug}-{view}") for view in record["views"]}


def name(record):
    return f"{record['manufacturer']} {record['model']}"


def document(title, box, content):
    x, y, w, h = box
    # Width and height in mm: the real size, equal scale in every editor.
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{n(x)} {n(y)} {n(w)} {n(h)}" '
            f'width="{n(w / MM)}mm" height="{n(h / MM)}mm" role="img" aria-label="{title}">')
    return "\n".join([head, f"<title>{title}</title>", *content, "</svg>"]) + "\n"


def nested(view, x, y):
    """A view as an inner SVG. Its ids start with the file name, so they stay unique."""
    bx, by, w, h = view.box
    return el("svg", el("defs", "".join(view.defs)) + "".join(view.body), x=x, y=y, width=w, height=h,
              viewBox=f"{n(bx)} {n(by)} {n(w)} {n(h)}")


def row(record, views, x=0, y=0):
    """All views of a device side by side on one ground line, with captions."""
    height = max(v.box[3] for v in views.values())
    out, left = [], x
    for key, view in views.items():
        w, h = view.box[2:]
        cell = max(w, 7 * len(record["views"][key]["title"]))
        out.append(nested(view, left + (cell - w) / 2, y + height - h))
        out.append(text(left + cell / 2, y + height + 20, record["views"][key]["title"], 13, INK))
        left += cell + GAP
    return out, left - GAP - x, height + 30


def sheet(record, views):
    views = {k: v for k, v in views.items() if "icon" not in record["views"][k]["roles"]}
    content, w, h = row(record, views)
    return document(f"{name(record)}, all views", (-10, -10, w + 20, h + 20), content)


def preview(devices, width=3000):
    """Every device at the same scale, without variants."""
    out, x, y, line = [], 0, 0, 0
    for record, views in devices:
        views = {k: v for k, v in views.items() if set(record["views"][k]["roles"]) & {"ports", "face"}}
        _, w, h = row(record, views)
        if x and x + w > width:
            x, y, line = 0, y + line + GAP, 0
        out.append(text(x, y + 24, name(record), 22, "#24292f", "start", font_weight="bold"))
        out += row(record, views, x, y + 44)[0]
        x, line = x + w + 2.5 * GAP, max(line, h + 60)
    box = (-30, -20, width + 60, y + line + 40)
    return document("Preview of all devices, same scale", box, [rect(*box, fill="#f6f8fa"), *out])


def status(record):
    """complete: every side with ports and a face; basic: no face; incomplete: a side or port is missing."""
    if record["missing"]:
        return "incomplete"
    return "complete" if any("face" in v["roles"] for v in record["views"].values()) else "basic"


def others(record):
    """Views that are no plain side: variants and mounted views."""
    return [v for v in record["views"] if v not in SIDES]


def table(devices):
    head = ["Device", *SIDES, "other", "all", "Status"]
    lines = [f"| {' | '.join(head)} |", f"|---|{':-:|' * len(SIDES)}---|---|---|"]
    for record, _ in devices:
        slug, views = record["slug"], record["views"]
        link = lambda v, text: f"[{text}](devices/{slug}/{slug}-{v}.svg)"
        mark = lambda v: ACCURACY[views[v]["accuracy"]]
        sides = [link(s, mark(s)) if s in views else "missing" if s in record.get("missing_sides", []) else "" for s in SIDES]
        extra = ", ".join(link(v, f"{mark(v)} {v}") for v in others(record))
        cells = [f"[{name(record)}](devices/{slug}/device.json)", *sides, extra, link("sheet", "sheet"), status(record)]
        lines.append(f"| {' | '.join(cells)} |")
    return "\n".join(lines)


def outputs():
    devices = list(load())
    files = {ROOT / "preview.svg": preview(devices)}
    for record, views in devices:
        slug = record["slug"]
        folder = ROOT / "devices" / slug
        for key, view in views.items():
            title = f"{name(record)}, {record['views'][key]['title']}"
            files[folder / f"{slug}-{key}.svg"] = document(title, view.box, [el("defs", "".join(view.defs)), *view.body])
        files[folder / f"{slug}-sheet.svg"] = sheet(record, views)
    readme = ROOT / "README.md"
    start, end = "<!-- devices:start -->", "<!-- devices:end -->"
    before, rest = readme.read_text().split(start)
    files[readme] = f"{before}{start}\n{table(devices)}\n{end}{rest.split(end)[1]}"
    return files


def stale(files):
    """Files that differ from the build, and SVGs that no drawing makes."""
    old = [f for f, content in files.items() if not f.exists() or f.read_text() != content]
    return old + [f for f in ROOT.glob("devices/*/*.svg") if f not in files]


if __name__ == "__main__":
    files = outputs()
    changed = stale(files)
    for f in changed:
        print(("out of date: " if "--check" in sys.argv else "wrote " if f in files else "not built by any drawing: ") + str(f.relative_to(ROOT)))
    if "--check" in sys.argv:
        sys.exit(bool(changed))
    for f in changed:
        if f in files:
            f.write_text(files[f])
