#!/usr/bin/env python3
"""Check the records and every SVG of the collection.

Usage: python3 tools/check.py [--deny FILE]

--deny FILE: words that must not appear anywhere, one per line, for example
the host names of your own network. Keep that file outside the repository.
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import build

ROLES = {"ports", "face", "side", "mount", "variant", "icon"}
CATEGORIES = {"router", "switch", "access-point", "modem", "computer", "single-board-computer", "kvm", "smart-home",
              "audio-video", "camera", "printer-scanner", "3d-printer", "power", "other"}
SIDES = set(build.SIDES)
# The type lists of the NetBox Device Type Library.
NETBOX = json.loads((Path(__file__).parent / "netbox-types.json").read_text())
OTHER_TYPES = {"usb-a", "usb-b", "usb-c", "hdmi", "micro-hdmi", "displayport", "audio-3.5mm",
               "sma", "rp-sma", "header", "ffc", "other"}
SPEC_FIELDS = {"name", "label", "type", "connector", "description", "drawn", "speed_mbps", "supply",
               "voltage_min", "voltage_max", "amperage", "maximum_draw", "power_port",
               "poe_mode", "poe_type", "poe_draw_w"}
PRIVATE = {
    "an IPv4 address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "a MAC address": r"\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b",
}


def check_record(record):
    for key in ("manufacturer", "model", "category", "size_mm", "netbox", "views", "missing", "notes", "sources"):
        if key not in record:
            yield f"field {key} is missing"
            return
    if record["category"] not in CATEGORIES:
        yield f"unknown category {record['category']}"
    for view, info in record["views"].items():
        roles = set(info["roles"])
        if not roles or roles - ROLES:
            yield f"{view}: unknown or no role {sorted(roles)}"
        if not roles & {"mount", "icon"} and view.split("-")[0] not in SIDES:
            yield f"{view}: a view is named after its side"
        if info["ports"] and not roles & {"ports", "variant", "mount"}:
            yield f"{view}: has ports but not the role 'ports'"
        if "ports" in roles and not info["ports"]:
            yield f"{view}: has the role 'ports' but none listed"
        if not info["basis"]:
            yield f"{view}: basis is empty"
        if info.get("accuracy") not in build.ACCURACY:
            yield f"{view}: accuracy must be one of {', '.join(build.ACCURACY)}"
        elif info["accuracy"] not in ("reviewed", "exact") and not info["estimated"]:
            yield f"{view}: accuracy is {info['accuracy']}, but estimated does not say why"
    for side in record.get("missing_sides", []):
        if side not in SIDES or side in record["views"]:
            yield f"missing_sides: {side} is no side or is drawn"
    yield from check_specs(record)
    if not record["sources"]:
        yield "no sources"
    for source in record["sources"]:
        if not source.get("url") and not source.get("note"):
            yield f"source without url or note: {source['what']}"


def check_specs(record):
    """Problems in the port data."""
    names = [p.get("name") for key in build.PORT_LISTS for p in record.get(key, [])]
    yield from (f"port {n} is listed {c} times" for n, c in Counter(names).items() if c > 1)
    drawn = {p for info in record["views"].values() for p in info["ports"]}
    yield from (f"port {n} is drawn but has no data" for n in sorted(drawn - set(names)))
    if ("weight" in record) != (record.get("weight_unit") in {"kg", "g", "lb", "oz"}):
        yield "weight and weight_unit belong together"
    for key in build.PORT_LISTS:
        allowed = NETBOX.get(key, OTHER_TYPES)
        for spec in record.get(key, []):
            where = f"{key}/{spec.get('name')}"
            if spec.get("type") not in allowed:
                yield f"{where}: unknown type {spec.get('type')}"
            if set(spec) - SPEC_FIELDS:
                yield f"{where}: unknown fields {sorted(set(spec) - SPEC_FIELDS)}"
            if (spec.get("name") in drawn) == (spec.get("drawn") is False):
                yield f"{where}: 'drawn' does not match the views"
            for field in ("speed_mbps", "voltage_min", "voltage_max", "amperage", "maximum_draw", "poe_draw_w"):
                if field in spec and not (type(spec[field]) in (int, float) and spec[field] > 0):
                    yield f"{where}: {field} is not a positive number"
                    return
            volts = {"supply", "voltage_min", "voltage_max"} & set(spec)
            if volts and (len(volts) < 3 or spec["supply"] not in ("ac", "dc") or spec["voltage_min"] > spec["voltage_max"]):
                yield f"{where}: needs supply (ac or dc) and voltage_min <= voltage_max"
            if key in ("power-ports", "power-outlets") and not volts:
                yield f"{where}: has no voltage"
            for field in ("poe_mode", "poe_type"):
                if field in spec and spec[field] not in NETBOX[field]:
                    yield f"{where}: unknown {field} {spec[field]}"
            if "poe_type" in spec and "poe_mode" not in spec:
                yield f"{where}: poe_type without poe_mode"
            if "power_port" in spec and spec["power_port"] not in [p["name"] for p in record.get("power-ports", [])]:
                yield f"{where}: power_port {spec['power_port']} does not exist"


def check_svg(content, prefixes):
    """Problems in one SVG; ids must start with one of the prefixes."""
    try:
        root = ET.fromstring(content)
    except ET.ParseError as e:
        yield f"not well-formed: {e}"
        return
    ids = [e.get("id") for e in root.iter() if e.get("id")]
    yield from (f"id {i} appears {c} times" for i, c in Counter(ids).items() if c > 1)
    yield from (f"id {i} does not start with the file name" for i in ids if not i.startswith(tuple(prefixes)))
    yield from (f"url(#{r}) points nowhere" for r in set(re.findall(r"url\(#([^)]+)\)", content)) - set(ids))
    for e in root.iter():
        if e.tag.split("}")[-1] in ("image", "script", "foreignObject", "style"):
            yield f"element <{e.tag.split('}')[-1]}> is not allowed"
    x, y, w, h = map(float, root.get("viewBox").split())
    for key, units in (("width", w), ("height", h)):
        if abs(float(root.get(key).removesuffix("mm")) * build.MM - units) > 0.05:
            yield f"{key} does not match 4 units = 1 mm"


def check_ports(content, prefix, names):
    root = ET.fromstring(content)
    ids = {e.get("id"): e for e in root.iter() if e.get("id")}
    drawn = [e for e in root.iter() if e.get("data-port")]
    if [e.get("data-port") for e in drawn] != names:
        yield f"ports drawn {[e.get('data-port') for e in drawn]}, listed {names}"
    for e in drawn:
        pid = f"{prefix}-port-{e.get('data-port')}"
        if e.get("id") != pid:
            yield f"port id {e.get('id')} should be {pid}"
        if not e.get("data-type"):
            yield f"{pid} has no data-type"
        mark = ids.get(f"{pid}-mark")
        if mark is None or mark.get("stroke") != "none" or mark.get("fill") != "none":
            yield f"{pid} has no invisible mark"


def check_private(deny):
    patterns = PRIVATE | {f"the denied word {w!r}": rf"(?<![a-z0-9]){re.escape(w)}(?![a-z0-9])" for w in deny}
    for f in sorted(build.ROOT.rglob("*")):
        skip = {".git", "__pycache__", "_site"} & set(f.parts) or f.suffix == ".woff2"
        if f.is_file() and not skip:
            # Numbers in an outline can look like an address.
            content = re.sub(r'\sd="[^"]*"', "", f.read_text())
            for what, pattern in patterns.items():
                if re.search(pattern, content, re.I) or re.search(pattern, str(f.relative_to(build.ROOT)), re.I):
                    yield f"{f.relative_to(build.ROOT)}: contains {what}"


def main():
    deny = []
    if "--deny" in sys.argv:
        deny = Path(sys.argv[sys.argv.index("--deny") + 1]).read_text().split()
    problems, count, slugs = [], 0, []
    for record, views in build.load():
        slug = record["slug"]
        slugs.append(slug)
        problems += [f"{slug}: {p}" for p in check_record(record)]
        for view in [*views, "sheet"]:
            stem = f"{slug}-{view}"
            file = build.ROOT / "devices" / slug / f"{stem}.svg"
            count += 1
            if not file.exists():
                problems.append(f"{stem}: file is missing, run tools/build.py")
                continue
            content = file.read_text()
            found = list(check_svg(content, [f"{slug}-"] if view == "sheet" else [f"{stem}-"]))
            if view != "sheet" and not any("well-formed" in p for p in found):
                found += check_ports(content, stem, record["views"][view]["ports"])
            problems += [f"{stem}: {p}" for p in found]
    count += 1
    problems += [f"preview: {p}" for p in check_svg((build.ROOT / "preview.svg").read_text(), [f"{s}-" for s in slugs])]
    problems += [f"out of date, run tools/build.py: {f.relative_to(build.ROOT)}" for f in build.stale(build.outputs())]
    problems += check_private(deny)
    print("\n".join(problems) or f"ok: {len(slugs)} devices, {count} SVGs")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
