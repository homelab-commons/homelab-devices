#!/usr/bin/env python3
"""Write the sources of the website and build it with Zensical.

Usage: python3 tools/website.py [--sources]

Result: _site/out, English at the root and German under de/. Zensical has to
be installed (see .github/workflows/site.yml for the version); --sources
only writes the pages. Everything comes from devices/*/device.json and the
SVGs next to them. German versions of texts in the records are in
site/de.json; without one, the English text is shown.
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from html import escape
from urllib.parse import urlencode

import build

REPO = os.environ.get("GITHUB_REPOSITORY", "homelab-commons/homelab-devices")
OWNER, _, PROJECT = REPO.partition("/")
BASE = f"/{PROJECT}/"
URL = f"https://{OWNER}.github.io{BASE}"
GITHUB = f"https://github.com/{REPO}"
SITE = build.ROOT / "site"
OUT = build.ROOT / "_site"

TEXT = {
    "en": {
        "title": "Homelab device drawings",
        "lead": "To-scale SVG drawings of network and home lab devices. Every port can be addressed on its own, for patch plans, diagrams and documentation.",
        "request": "Request a device", "report": "Report an error", "new_type": "Suggest a new device type", "stars": "stars", "contribute": "Contribute", "how": "How to use",
        "search": "Search", "placeholder": "Manufacturer, model or port type …",
        "maker": "Manufacturer", "type": "Device type", "speed": "Fastest port", "status": "Status", "sort": "Sort by",
        "all": "All", "from": "{} or faster", "pse": "supplies PoE", "pd": "powered over PoE", "pd_passive": "powered over passive PoE",
        "sort_model": "Model", "sort_speed": "Fastest port", "reset": "Reset filters",
        "one": "% device", "many": "% devices", "none": "No device matches.",
        "sheet": "All views (SVG)", "data": "Data (JSON)", "back": "All devices", "views": "Views", "ports": "Ports",
        "facts": "Data", "size": "Size (W × D × H)", "weight": "Weight", "part": "Part number", "budget": "PoE budget",
        "power": "Maximum power", "netbox": "NetBox slug", "download": "Download SVG", "report_view": "Report an error in this view",
        "port": "Port", "label": "Label", "kind": "Type", "rate": "Speed", "supply": "Voltage", "poe": "PoE", "note": "Notes",
        "hint": "Point at a port or a row to see where it is.", "open": "Open points", "missing": "Not drawn yet",
        "estimated": "Estimated", "sources": "Sources", "basis": "Drawn after", "not_drawn": "not drawn",
        "overview": "Accuracy of all views", "over_lead": "Which sides of each device are drawn, and how far the drawings can be trusted. Select a mark to see the view.",
        "accuracy": "Accuracy", "side": "Side", "device": "Device", "other": "Other", "side_missing": "missing",
        "empty": "Empty: this side is not drawn.",
        "supplies": "supplies", "powered": "powered", "passive": "passive", "nolink": "no link",
    },
    "de": {
        "title": "Homelab-Geräte als Zeichnung",
        "lead": "Maßstäbliche SVG-Zeichnungen von Netzwerk- und Homelab-Geräten. Jeder Port ist einzeln ansprechbar, für Patchpläne, Netzpläne und Dokumentation.",
        "request": "Neues Gerät anfragen", "report": "Fehler melden", "new_type": "Neuen Gerätetyp vorschlagen", "stars": "Sterne", "contribute": "Mitmachen", "how": "Verwendung",
        "search": "Suche", "placeholder": "Hersteller, Modell oder Portart …",
        "maker": "Hersteller", "type": "Gerätetyp", "speed": "Schnellster Port", "status": "Status", "sort": "Sortieren nach",
        "all": "Alle", "from": "ab {}", "pse": "liefert PoE", "pd": "wird per PoE versorgt", "pd_passive": "wird per passivem PoE versorgt",
        "sort_model": "Modell", "sort_speed": "Schnellster Port", "reset": "Filter zurücksetzen",
        "one": "% Gerät", "many": "% Geräte", "none": "Kein Gerät passt zu den Filtern.",
        "sheet": "Alle Ansichten (SVG)", "data": "Daten (JSON)", "back": "Alle Geräte", "views": "Ansichten", "ports": "Ports",
        "facts": "Daten", "size": "Größe (B × T × H)", "weight": "Gewicht", "part": "Teilenummer", "budget": "PoE-Budget",
        "power": "Maximale Leistung", "netbox": "NetBox-Slug", "download": "SVG laden", "report_view": "Fehler in dieser Ansicht melden",
        "port": "Port", "label": "Aufdruck", "kind": "Art", "rate": "Speed", "supply": "Spannung", "poe": "PoE", "note": "Hinweise",
        "hint": "Zeig auf einen Port oder eine Zeile, um die Stelle zu sehen.", "open": "Offene Punkte", "missing": "Noch nicht gezeichnet",
        "estimated": "Geschätzt", "sources": "Quellen", "basis": "Gezeichnet nach", "not_drawn": "nicht gezeichnet",
        "overview": "Genauigkeit aller Ansichten", "over_lead": "Welche Seiten jedes Geräts gezeichnet sind und wie genau die Zeichnungen sind. Ein Klick auf das Zeichen öffnet die Ansicht.",
        "accuracy": "Genauigkeit", "side": "Seite", "device": "Gerät", "other": "Weitere", "side_missing": "fehlt",
        "empty": "Leer: Diese Seite ist nicht gezeichnet.",
        "supplies": "liefert", "powered": "wird versorgt", "passive": "passiv", "nolink": "kein Link",
    },
}
CATEGORY = {
    "en": {"router": "Router", "switch": "Switch", "access-point": "Access point", "modem": "Modem",
           "computer": "Computer", "single-board-computer": "Single-board computer (SBC)", "kvm": "KVM over IP",
           "smart-home": "Smart home", "audio-video": "Audio and video", "camera": "Camera",
           "printer-scanner": "Printer and scanner", "3d-printer": "3D printer", "power": "Power distribution", "other": "Other"},
    "de": {"router": "Router", "switch": "Switch", "access-point": "Access Point", "modem": "Modem",
           "computer": "Computer", "single-board-computer": "Einplatinencomputer (SBC)", "kvm": "KVM over IP",
           "smart-home": "Smart Home", "audio-video": "Audio und Video", "camera": "Kamera",
           "printer-scanner": "Drucker und Scanner", "3d-printer": "3D-Drucker", "power": "Stromverteilung", "other": "Sonstiges"},
}
STATUS = {
    "en": {"complete": "Complete", "basic": "Ports only", "incomplete": "Incomplete"},
    "de": {"complete": "Vollständig", "basic": "Nur Ports", "incomplete": "Unvollständig"},
}
ACCURACY = {
    "en": {"reviewed": ("Manually reviewed", "A person compared the drawing with the real device."),
           "exact": ("To scale", "Outline and ports follow measurements or a straight-on original."),
           "partial": ("Partly estimated", "Single measures or distances are uncertain."),
           "approximate": ("Approximate", "The distances are estimated."),
           "missing": ("Missing", "A side with ports that is not drawn yet.")},
    "de": {"reviewed": ("Manuell geprüft", "Ein Mensch hat die Zeichnung mit dem echten Gerät verglichen."),
           "exact": ("Maßstäblich", "Umriss und Ports folgen Maßen oder einer geraden Vorlage."),
           "partial": ("Teils geschätzt", "Einzelne Maße oder Abstände sind unsicher."),
           "approximate": ("Angenähert", "Die Abstände sind geschätzt."),
           "missing": ("Fehlt", "Eine Seite mit Ports ist noch nicht gezeichnet.")},
}
SIDES = {
    "en": dict(zip(build.SIDES, ("Front", "Rear", "Left", "Right", "Top", "Bottom"))),
    "de": dict(zip(build.SIDES, ("Vorne", "Hinten", "Links", "Rechts", "Oben", "Unten"))),
}
GERMAN = json.loads((SITE / "de.json").read_text())


class Language:
    """Texts and numbers in one language."""

    def __init__(self, lang):
        self.lang, self.text = lang, TEXT[lang]

    def __getitem__(self, key):
        return escape(self.text[key])

    def record(self, text):
        """A text from a record, as HTML."""
        if self.lang == "en":
            return escape(text)
        return escape(GERMAN[text]) if text in GERMAN else f'<span lang="en">{escape(text)}</span>'

    def number(self, value):
        text = f"{value:g}"
        return text.replace(".", ",") if self.lang == "de" else text

    def speed(self, mbps):
        return f"{self.number(mbps / 1000)} Gbit/s" if mbps >= 1000 else f"{self.number(mbps)} Mbit/s"


def stars():
    """The repository's stars, or None. Asked for here, so that visitors load nothing from GitHub."""
    request = urllib.request.Request(f"https://api.github.com/repos/{REPO}")
    if token := os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=10) as answer:
            return json.load(answer)["stargazers_count"]
    except (OSError, ValueError, KeyError) as error:
        print(f"no star count: {error}", file=sys.stderr)
        return None


def badge(t, count):
    """The usual GitHub star badge, drawn here."""
    # GitHub's own icons (Octicons, MIT).
    mark, star = ((SITE / "icons" / f"{name}.svg").read_text().strip() for name in ("mark-github", "star"))
    number = ""
    if count is not None:
        short = f"{t.number(round(count / 1000, 1))}k" if count >= 1000 else str(count)
        number = f'<span class="dl-stars" title="{count} {t["stars"]}">{star}{short}</span>'
    return f'<a class="dl-button dl-badge" href="{GITHUB}"><span>{mark}GitHub</span>{number}</a>'


def issue(template, **fields):
    """The address of an issue form with fields filled in."""
    return escape(f"{GITHUB}/issues/new?{urlencode({'template': f'{template}.yml', **fields})}")


def report(record, view=None):
    name = build.name(record)
    return issue("correction", title=f"Correction: {name}", device=name, **({"place": view} if view else {}))


def poe(t, spec):
    """How a port takes part in PoE, or an empty text."""
    if "poe_mode" not in spec:
        return ""
    standard = spec["poe_type"].split("-")[-1].replace("ieee", "IEEE ") if "poe_type" in spec else t["passive"]
    watts = f", {t.number(spec['poe_draw_w'])} W" if "poe_draw_w" in spec else ""
    return f"{t['supplies' if spec['poe_mode'] == 'pse' else 'powered']} ({standard}{watts})"


def facts(record):
    """What the gallery filters by."""
    specs = build.port_specs(record).values()
    return {
        "speed": max((p.get("speed_mbps", 0) for p in record.get("interfaces", [])), default=0),
        "poe": sorted({p["poe_mode"] for p in specs if "poe_mode" in p}),
        # Without a standard the input is passive, and a standard PoE switch does not fit.
        "passive": any(p.get("poe_mode") == "pd" and "poe_type" not in p for p in specs),
        "status": build.status(record),
    }


def words(t, record):
    """What the search looks in."""
    specs = build.port_specs(record).values()
    return " ".join([build.name(record), record["slug"], record.get("part_number", ""), CATEGORY[t.lang][record["category"]],
                     *(p["type"] for p in specs), *(p.get("label", "") for p in specs)]).lower()


def attributes(data):
    return " ".join(f'data-{k}="{escape(str(v))}"' for k, v in data.items())


def card(t, record):
    slug, f = record["slug"], facts(record)
    name = build.name(record)
    tags = [t.speed(f["speed"])] if f["speed"] else []
    tags += [t["pd_passive" if mode == "pd" and f["passive"] else mode] for mode in f["poe"]]
    if f["status"] != "complete":
        tags.append(STATUS[t.lang][f["status"]])
    data = {"maker": record["manufacturer"], "model": record["model"], "type": record["category"],
            "speed": f["speed"], "poe": " ".join(f["poe"]), "status": f["status"], "search": words(t, record)}
    return f'''<article class="dl-card" {attributes(data)}>
<h2><a href="devices/{slug}/">{escape(name)}</a></h2>
<p>{escape(CATEGORY[t.lang][record["category"]])}</p>
<div class="dl-stage"><img src="assets/devices/{slug}/{slug}-{build.face(record)}.svg" alt="" loading="lazy"></div>
<div class="dl-tags">{"".join(f'<span class="dl-tag">{tag}</span>' for tag in tags)}</div>
<div class="dl-links"><a href="assets/devices/{slug}/{slug}-sheet.svg" download>SVG</a><a href="assets/devices/{slug}/device.json" download>JSON</a><a href="{report(record)}">{t["report"]}</a></div>
</article>'''


def select(t, key, options, first=None):
    rows = "".join(f'<option value="{escape(str(v))}">{escape(label)}</option>' for v, label in options)
    label = {"poe": "PoE"}.get(key, t.text.get(key, key))
    return f'<label>{escape(label)}<select name="{key}"><option value="">{escape(first or t.text["all"])}</option>{rows}</select></label>'


def filters(t, selects):
    return f'''<form class="dl-filters" role="search">
<label class="dl-search">{t["search"]}<input type="search" name="q" autocomplete="off" placeholder="{t["placeholder"]}"></label>
{"".join(selects)}
</form>'''


def bar(t, records):
    return f'<div class="dl-bar"><span class="dl-count" role="status" data-one="{t["one"]}" data-many="{t["many"]}">{t["many"].replace("%", str(len(records)))}</span><button type="button" class="dl-reset" hidden>{t["reset"]}</button></div>'


def empty(t):
    return f'<div class="dl-empty" hidden><p>{t["none"]}</p><a class="dl-button dl-button--main" href="{issue("device-request")}">{t["request"]}</a></div>'


def select_maker(t, records):
    return select(t, "maker", [(m, m) for m in sorted({r["manufacturer"] for r in records}, key=str.lower)])


def select_type(t, records):
    used = {r["category"] for r in records}
    return select(t, "type", [(k, v) for k, v in CATEGORY[t.lang].items() if k in used])


def gallery(t, records, count):
    records = sorted(records, key=lambda r: build.name(r).lower())
    found = [facts(r) for r in records]
    speeds = sorted({f["speed"] for f in found if f["speed"]})
    selects = [
        select_maker(t, records),
        select_type(t, records),
        select(t, "speed", [(s, t.text["from"].format(t.speed(s))) for s in speeds]),
        select(t, "poe", [(m, t.text[m]) for m in ("pse", "pd") if any(m in f["poe"] for f in found)]),
        select(t, "status", [(s, v) for s, v in STATUS[t.lang].items() if any(f["status"] == s for f in found)]),
        select(t, "sort", [("model", t.text["sort_model"]), ("speed", t.text["sort_speed"])], t.text["maker"]),
    ]
    cards = "\n".join(card(t, r) for r in records)
    return f'''---
title: {t.text["title"]}
hide: [navigation, toc, path]
---

<div class="dl-hero">
<h1>{t["title"]}</h1>
<p>{t["lead"]}</p>
<a class="dl-button dl-button--main" href="{issue("device-request")}">{t["request"]}</a>
<a class="dl-button" href="{issue("device-type")}">{t["new_type"]}</a>
<a class="dl-button" href="overview/">{t["accuracy"]}</a>
<a class="dl-button" href="{GITHUB}#using-the-drawings">{t["how"]}</a>
<a class="dl-button" href="{GITHUB}/blob/main/CONTRIBUTING.md">{t["contribute"]}</a>
{badge(t, count)}
</div>
{filters(t, selects)}
{bar(t, records)}
<div class="dl-grid">
{cards}
</div>
{empty(t)}
'''


def mark(level):
    return f'<span class="dl-mark dl-mark--{level}" aria-hidden="true"></span>'


# Zensical rewrites links: they start from the Markdown file, not from the page.
def overview(t, records):
    """Every device with its sides and how accurate each is drawn."""
    texts, sides = ACCURACY[t.lang], SIDES[t.lang]
    rows = []
    for record in sorted(records, key=lambda r: build.name(r).lower()):
        page, views = f"devices/{record['slug']}/", record["views"]

        def link(view, text=""):
            level = views[view]["accuracy"]
            label = f"{t.record(views[view]['title'])}: {texts[level][0]}"
            side = view if view in sides else "other"
            return f'<a href="{page}#view-{view}" data-side="{side}" data-accuracy="{level}" title="{label}" aria-label="{label}">{mark(level)}{text}</a>'

        cells = [link(s) if s in views else f'<em data-side="{s}" data-accuracy="missing">{t["side_missing"]}</em>' if s in record.get("missing_sides", []) else "" for s in sides]
        cells.append("<br>".join(link(v, " " + t.record(views[v]["title"])) for v in build.others(record)))
        data = {"maker": record["manufacturer"], "type": record["category"], "search": words(t, record)}
        rows.append(f'<tr {attributes(data)}><th scope="row"><a href="{page}">{escape(build.name(record))}</a></th>{"".join(f"<td>{c}</td>" for c in cells)}</tr>')
    levels = [v["accuracy"] for r in records for v in r["views"].values()] + ["missing" for r in records for _ in r.get("missing_sides", [])]
    legend = "".join(f"<li>{mark(k)} <strong>{name}</strong> ({levels.count(k)}): {text}</li>" for k, (name, text) in texts.items())
    selects = [
        select_maker(t, records),
        select_type(t, records),
        select(t, "side", [*sides.items(), ("other", t.text["other"])]),
        select(t, "accuracy", [(k, name) for k, (name, _) in texts.items() if k in levels]),
    ]
    head = "".join(f'<th scope="col">{escape(h)}</th>' for h in (t.text["device"], *sides.values(), t.text["other"]))
    return f'''---
title: "{t.text["overview"]}"
hide: [navigation, toc]
---

<p><a href="./">← {t["back"]}</a></p>

# {t["overview"]}

<p>{t["over_lead"]}</p>

<ul class="dl-legend">{legend}</ul>
<p>{t["empty"]}</p>

{filters(t, selects)}
{bar(t, records)}
<div class="dl-scroll"><table class="dl-overview"><thead><tr>{head}</tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table></div>
{empty(t)}
'''


def figure(t, record, view):
    slug, info = record["slug"], record["views"][view]
    file = f"{slug}-{view}.svg"
    svg = (build.ROOT / "devices" / slug / file).read_text()
    svg = " ".join(svg[svg.index("<svg"):].split("\n")).strip()
    title = t.record(info["title"])
    level = info["accuracy"]
    return f'''<figure class="dl-view" id="view-{view}">
<div class="dl-stage">{svg}</div>
<figcaption><strong>{title}</strong><span>{t["basis"]}: {t.record(info["basis"])}</span><a href="../overview/" title="{t["accuracy"]}: {ACCURACY[t.lang][level][1]}">{mark(level)} {ACCURACY[t.lang][level][0]}</a><a href="../assets/devices/{slug}/{file}" download>{t["download"]}</a><a href="{report(record, view)}">{t["report_view"]}</a></figcaption>
</figure>'''


def ports(t, record):
    rows = []
    for spec in build.port_specs(record).values():
        volts = build.voltage(spec) if "voltage_min" in spec else ""
        if "amperage" in spec:
            volts += f", {t.number(spec['amperage'])} A"
        notes = [t.record(spec["description"])] if "description" in spec else []
        if spec.get("drawn") is False:
            notes.append(t["not_drawn"])
        kind = spec["type"] + (f", {spec['connector']}" if "connector" in spec else "")
        cells = [f"<code>{escape(spec['name'])}</code>", escape(spec.get("label", "")), escape(kind),
                 t.speed(spec["speed_mbps"]) if "speed_mbps" in spec else "", escape(volts), poe(t, spec), "; ".join(notes)]
        rows.append(f'<tr data-port="{escape(spec["name"])}">{"".join(f"<td>{c}</td>" for c in cells)}</tr>')
    head = "".join(f"<th>{t[k]}</th>" for k in ("port", "label", "kind", "rate", "supply", "poe", "note"))
    return f"<table><thead><tr>{head}</tr></thead><tbody>\n" + "\n".join(rows) + "\n</tbody></table>"


def listing(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def device(t, record):
    slug, size = record["slug"], record["size_mm"]
    draw = max((p.get("maximum_draw", 0) for p in record.get("power-ports", [])), default=0)
    data = [
        (t["type"], escape(CATEGORY[t.lang][record["category"]])),
        (t["part"], escape(record.get("part_number", ""))),
        (t["size"], " × ".join(t.number(size[k]) if size[k] else "?" for k in ("width", "depth", "height")) + " mm"),
        (t["weight"], f"{t.number(record['weight'])} {record['weight_unit']}" if "weight" in record else ""),
        (t["power"], f"{t.number(draw)} W" if draw else ""),
        (t["budget"], f"{t.number(record['poe_budget_w'])} W" if "poe_budget_w" in record else ""),
        (t["netbox"], f"<code>{escape(record['netbox'])}</code>" if record["netbox"] else ""),
        (t["status"], STATUS[t.lang][build.status(record)]),
    ]
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in data if v)
    parts = [f'''---
title: "{build.name(record)}"
hide: [navigation]
---

<p><a href="../">← {t["back"]}</a></p>

# {build.name(record)}

<p>
<a class="dl-button dl-button--main" href="../assets/devices/{slug}/{slug}-sheet.svg" download>{t["sheet"]}</a>
<a class="dl-button" href="../assets/devices/{slug}/device.json" download>{t["data"]}</a>
<a class="dl-button" href="{report(record)}">{t["report"]}</a>
</p>

## {t["views"]}

<p>{t["hint"]}</p>
''']
    parts += [figure(t, record, v) + "\n" for v in record["views"]]
    parts.append(f'## {t["ports"]}\n\n{ports(t, record)}\n\n## {t["facts"]}\n\n<table><tbody>{rows}</tbody></table>\n')
    estimated = [f"{t.record(v['title'])}: {', '.join(map(t.record, v['estimated']))}" for v in record["views"].values() if v["estimated"]]
    points = [(t["missing"], [t.record(x) for x in record["missing"]]), (t["note"], [t.record(x) for x in record["notes"]]), (t["estimated"], estimated)]
    if any(items for _, items in points):
        parts.append(f'## {t["open"]}\n')
        parts += [f"<p><strong>{head}</strong></p>\n{listing(items)}\n" for head, items in points if items]
    sources = []
    for s in record["sources"]:
        what = f'<a href="{escape(s["url"])}" lang="en">{escape(s["what"])}</a>' if s["url"] else f'<span lang="en">{escape(s["what"])}</span>'
        note = f" ({t.record(s['note'])})" if s.get("note") else ""
        sources.append(f"{what}: {t.record(s['used_for'])}{note}")
    parts.append(f'## {t["sources"]}\n\n{listing(sources)}\n')
    return "\n".join(parts)


def version(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()[:8]


def sources():
    records = [record for record, _ in build.load()]
    count = stars()
    shutil.rmtree(OUT, ignore_errors=True)
    for lang in ("en", "de"):
        t, docs = Language(lang), OUT / lang
        for part in ("fonts", "stylesheets", "javascripts"):
            shutil.copytree(SITE / part, docs / "assets" / part)
        for record in records:
            slug = record["slug"]
            target = docs / "assets" / "devices" / slug
            target.mkdir(parents=True)
            for file in (build.ROOT / "devices" / slug).iterdir():
                if file.suffix in (".svg", ".json"):
                    shutil.copy(file, target)
            page = docs / "devices" / f"{slug}.md"
            page.parent.mkdir(exist_ok=True)
            page.write_text(device(t, record))
        if count is not None and lang == "en":
            # The workflow compares it to see whether a new build is due.
            (docs / "assets" / "stars.txt").write_text(f"{count}\n")
        (docs / "index.md").write_text(gallery(t, records, count))
        (docs / "overview.md").write_text(overview(t, records))
        config = (SITE / f"zensical.{lang}.toml").read_text()
        # Browsers keep these files for a while: a new version needs a new address.
        config = re.sub(r"assets/[\w/]+\.(?:css|js)", lambda m: f"{m[0]}?v={version(SITE / m[0].removeprefix('assets/'))}", config)
        for key, value in {"@URL@": URL, "@BASE@": BASE, "@REPO@": REPO}.items():
            config = config.replace(key, value)
        (OUT / f"zensical.{lang}.toml").write_text(config)


def main():
    sources()
    if "--sources" not in sys.argv:
        # English owns the root, so it is built first.
        for lang in ("en", "de"):
            subprocess.run(["zensical", "build", "--clean", "--strict", "-f", f"zensical.{lang}.toml"], cwd=OUT, check=True)


if __name__ == "__main__":
    main()
