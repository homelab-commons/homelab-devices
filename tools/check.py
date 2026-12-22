#!/usr/bin/env python3
"""Check the records and every SVG of the collection.

Usage: python3 tools/check.py [--deny FILE]

--deny FILE: words that must not appear anywhere, one per line, for example
the host names of your own network. Keep that file outside the repository.
"""

import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import build

ROLES = {"ports", "face", "side", "mount", "variant", "icon"}
SIDES = {"front", "rear", "left", "right", "top", "bottom"}
PRIVATE = {
    "an IPv4 address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "a MAC address": r"\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b",
}


def check_record(record):
    for key in ("maker", "model", "size_mm", "netbox", "views", "missing", "notes", "sources"):
        if key not in record:
            yield f"field {key} is missing"
            return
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
    if not record["sources"]:
        yield "no sources"
    for source in record["sources"]:
        if not source.get("url") and not source.get("note"):
            yield f"source without url or note: {source['what']}"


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
        if not e.get("data-speed"):
            yield f"{pid} has no data-speed"
        mark = ids.get(f"{pid}-mark")
        if mark is None or mark.get("stroke") != "none" or mark.get("fill") != "none":
            yield f"{pid} has no invisible mark"


def check_private(deny):
    patterns = PRIVATE | {f"the denied word {w!r}": rf"(?<![a-z0-9]){re.escape(w)}(?![a-z0-9])" for w in deny}
    for f in sorted(build.ROOT.rglob("*")):
        if f.is_file() and ".git" not in f.parts and "__pycache__" not in f.parts:
            content = f.read_text()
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
