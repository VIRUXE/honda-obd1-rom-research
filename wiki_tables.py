"""Make the reference pages of the wiki from the maps, extra, auto and names files.

usage: python -B wiki_tables.py [<source folder> [<wiki folder>]]   (default: this folder, docs/wiki)

For each firmware type: an index page (P30-type-tables.md, P28-type-tables.md) and one page per
category of the definition (P30-Fuel.md, P30-Idle.md, ...), each item under a heading of its own,
and the reference part of _Sidebar.md. Nothing is written by hand: every line comes from those
files. Old pages of a type are removed first, so a category that is gone leaves no page behind.
"""
import os
import re
import sys
import tomllib
from collections import Counter, defaultdict

here = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else here
out_dir = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "docs", "wiki")
sys.path.insert(0, src)
sys.dont_write_bytecode = True
import make_xdf  # noqa: E402

SURE = {"Identified from the code.": "High", "Probable: part of this reading is inferred.": "Medium", "Uncertain: the evidence is weak.": "Low"}


def names_file(path):
    rows = {}
    for line in open(path, encoding="utf-8"):
        f = line.rstrip("\n").split("\t")
        if len(f) >= 6 and re.fullmatch(r"[0-9A-Fa-f]{4}", f[0]):
            rows[int(f[0], 16)] = f
    return rows


def load_toml(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def unit_of(kind_value, unit):
    return unit or make_xdf.UNITS.get(kind_value, "")


def md(text):
    return text.replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;").replace("*", "\\*").replace("_", "\\_")


def build(type_id, title, rom_name, area, maps, extras, auto, names_path, emu_path, other_label):
    pack, extra = make_xdf.load(os.path.join(src, maps), [os.path.join(src, p) for p in extras + [auto] + ([emu_path] if emu_path else [])])
    hand = set()
    for p in extras:
        data = load_toml(os.path.join(src, p))
        for kind in ("flag", "scalar", "grid", "curve", "block", "param"):
            for item in data.get(kind, []):
                hand.add(item["name"])
    main = {p["name"] for p in load_toml(os.path.join(src, maps))["param"]}
    names = names_file(os.path.join(src, names_path))
    notes = extra.get("emulator", {})
    items = []   # (category, address, name, shape, units, confidence, description, evidence, note)

    for p in pack["param"]:
        rows, cols = p["rows"], p["cols"]
        unit = p.get("unit", "")
        scale, bias = p.get("scale", 1), p.get("bias", 0)
        conv = f"cell x {make_xdf.number(scale)}" + ((" - " if bias < 0 else " + ") + f"{abs(bias):g}" if bias else "")
        if "multiplier" in p:
            conv = f"cell x column multiplier x {make_xdf.number(scale)}"
        ra, ca = p["row_axis"], p["col_axis"]
        def where(axis):
            if "address" in axis:
                return f'{axis["label"]} at 0x{axis["address"]:04X}'
            return f'{axis["label"]}, fixed labels (not stored)'
        axes = f"rows: {where(ra)}; columns: {where(ca)}"
        shape = f"map, {rows} rows x {cols} columns ({axes})"
        units = (unit + " " if unit else "") + f"(shown = {conv})"
        conf = "Main map of the maps file" if p["name"] in main else "Hand-named, read from the code"
        note = notes.get(p["address"])
        items.append((p["category"], p["address"], p["name"], shape, units, conf, p.get("doc", ""), "", note))
        if "multiplier" in p:
            at = make_xdf.multipliers_at(p)
            items.append((p["category"], at, f'{p["name"]} Column Multipliers', f"1 row x {cols} bytes", "factor (x)", conf,
                          f'One multiplier for each column of "{p["name"]}": every cell of the column is multiplied by it.', "", None))
    for title_, axis, count in make_xdf.breakpoint_tables(pack):
        log = axis.get("encoding") == "log-bytes"
        units = "as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000)" if log else \
            f'{axis["label"]}, byte x {make_xdf.number(axis.get("scale", 1))}' + (f' + {make_xdf.number(axis["bias"])}' if axis.get("bias") else "")
        items.append(("Breakpoints", axis["address"], title_, f"{count} bytes, rising", units, "Main map of the maps file",
                      f'The {count} steps of the {axis["label"]} axis of the main maps.', "", None))

    for kind, item in make_xdf.extras(extra):
        a = item["address"]
        doc = item.get("doc", "")
        conf = ""
        for phrase, level in SURE.items():
            if phrase in doc:
                conf = level
                doc = doc.replace(phrase, "").replace("  ", " ").strip()
        if not conf:
            if item["name"] in hand:
                conf = "Hand-named, read from the code"
            elif item["category"] == "Unused Bytes":
                conf = "Filler"
            else:
                conf = "Leftover bytes of a named table"
        if "Carried from the table at" in doc:
            conf += ", carried from the P30 type"
        source = item.get("emulator", a)
        evidence = ""
        if item["name"] not in hand and source in names:
            evidence = names[source][5]
        if kind == "flag":
            shape, units = "switch (00 off, FF on)", "on / off"
        elif kind == "block":
            shape, units = f'{item["length"]} bytes', "as stored"
        else:
            bits = make_xdf.VALUES[item["value"]][0]
            u = unit_of(item["value"], item.get("unit", ""))
            eq = make_xdf.VALUES[item["value"]][1]
            if item["value"] == "temp":
                eq = "temperature byte"
            elif item["value"] == "rpm-code":
                eq = "low-cam rpm code"
            if item["value"] in ("raw8", "raw16"):
                units = "as stored" + (f" ({u})" if u else "")
            else:
                if eq not in ("temperature byte", "low-cam rpm code"):
                    eq = eq.replace("*", " x ").replace("/", " / ").replace("+", " + ").replace("-", " - ").replace("X", "stored")
                    eq = "shown = " + eq
                units = (u + " " if u else "") + f"({eq})"
            if "col_values" in item:
                units = "per column: " + "; ".join(f'{c}: {unit_of(k, "") or ("as stored" if k.startswith("raw") else make_xdf.VALUES[k][1].replace("X", "stored"))}'
                                                   for c, k in zip(item["cols"], item["col_values"]))
            word = "word" if bits == 16 else "byte"
            if kind == "scalar":
                shape = f"one {word}"
            elif kind == "grid":
                shape = f'grid, {len(item["rows"])} x {len(item["cols"])} {word}s'
            else:
                xu = make_xdf.BREAKPOINTS[item["x"]][0]
                xname = {"temp": "temperature byte", "rpm-code": "low-cam rpm code", "rpm-linear": "linear rpm code", "map-code": "MAP code",
                         "kmh": "road speed", "baro": "barometric pressure (MAP code scale)", "volts": "battery voltage", "tps-volts": "throttle position", "tps-rate": "throttle fall per firing",
                         "raw": "as stored"}[item["x"]]
                shape = f'curve, {item["count"]} points of breakpoint byte + {word} (breakpoints: {xname}' + (f", {xu}" if xu != "stored" else "") + ")"
        note = notes.get(a) or notes.get(item.get("emulator"))
        items.append((item["category"], a, item["name"], shape, units, conf, doc, evidence, note))

    order = make_xdf.CATEGORY_ORDER
    cats = sorted({i[0] for i in items}, key=lambda c: (order.index(c) if c in order else 99, c))
    by_cat = defaultdict(list)
    for i in items:
        by_cat[i[0]].append(i)
    short = title.split("-")[0]           # "P30" or "P28"

    def page_of(category):
        return f"{short}-" + re.sub(r"[^A-Za-z0-9]+", "-", category).strip("-")

    def link(page):
        return f"[[{page.replace('-', ' ')}|{page}]]"

    levels = Counter(i[5].split(",")[0] for i in items)
    index = [f"# {title.replace('-', ' ')}", "",
             f"Every item of `{type_id}.xdf`, one page per category as TunerPro groups them. The ROM studied is `{rom_name}`; "
             f"its calibration area is {area}. These pages are made by `wiki_tables.py` from `{maps}`, `{'`, `'.join(extras)}`, `{auto}` "
             f"and `{names_path}`" + (f", with the emulator notes of `{emu_path}`" if emu_path else "")
             + ", so they say what those files say and nothing more.", "",
             "How to read an entry:", "",
             "- **Address**: where the item starts in the ROM image. Words (two bytes) are stored low byte first.",
             "- **Shape**: how the bytes are laid out. A curve is a list of entries, each a breakpoint byte followed by its value; "
             "the breakpoints fall from `FF` to `00`.",
             "- **Units**: what TunerPro shows, and the equation from the stored number. See [[Encodings]].",
             "- **Confidence**: High (identified from the code), Medium (part of the reading is inferred) or Low (the evidence is weak), "
             "from the names file. \"Hand-named\" items were each read from the code. \"Carried from the P30 type\" means the name was "
             "carried over from the paired table of the other ROM; see [[Status and limits|Status-and-limits]].",
             "- **Code**: the trace in the code that the name rests on. Addresses with an `h` are RAM; four-digit addresses are instructions "
             "of the listing." + (" For a carried name the trace is that of the P30-type code it was read from." if type_id == "obd1-p28" else ""),
             ] + (["- **In the emulator**: what changed when the item was changed in the emulator survey, or that the code never read it. "
                   "See [[Emulator method|Emulator-method]]."] if emu_path else
                  ["- No emulator notes yet: the P28-type surveys were started on 2026-11-29 and are not yet read. "
                   "See [[Status and limits|Status-and-limits]]."]) + [
             "",
             f"{len(items)} items. Confidence: " + ", ".join(f"{n} {k}" for k, n in sorted(levels.items(), key=lambda kv: -kv[1])) + ".", "",
             "| Category | Items |", "|---|---|"]
    pages = {}
    for c in cats:
        index.append(f"| [[{c}|{page_of(c)}]] | {len(by_cat[c])} |")
        entries = sorted(by_cat[c], key=lambda i: i[1])
        lines = [f"# {short} type: {c}", "",
                 f"The {len(entries)} items of the category \"{c}\" in `{type_id}.xdf` ({rom_name}). How to read an entry: {link(title)}.", "",
                 "| Address | Item | Units | Confidence |", "|---|---|---|---|"]
        for _, a, name, shape, units, conf, *_ in entries:
            anchor = re.sub(r"[^a-z0-9 -]", "", f"0x{a:04x} {name}".lower()).replace(" ", "-")
            lines.append(f"| `0x{a:04X}` | [{md(name)}](#{anchor}) | {md(units)} | {conf} |")
        lines.append("")
        for _, a, name, shape, units, conf, doc, evidence, note in entries:
            lines += [f"## 0x{a:04X} {md(name)}", "", f"- Shape: {md(shape)}", f"- Units: {md(units)}", f"- Confidence: {conf}", ""]
            if doc:
                lines += [md(doc), ""]
            if evidence:
                lines += [f"Code: {md(evidence)}", ""]
            if note:
                lines += [f"In the emulator: {md(note)}", ""]
        lines.append(f"Back to {link(title)}.")
        pages[page_of(c)] = "\n".join(lines).rstrip() + "\n"
    index += ["", f"The other type: {link(other_label)}. Back to [[Home]]."]
    pages[title] = "\n".join(index).rstrip() + "\n"
    return pages, [(page_of(c), c, len(by_cat[c])) for c in cats]


p30, cats30 = build("obd1-p30", "P30-type-tables", "P28-230.bin (ROM number 230)", "`0x6000` to `0x7649`",
                    "obd1-p30.maps.toml", ["obd1-p30.extra.toml"], "obd1-p30.auto.toml", "obd1-p30.names.tsv", "obd1-p30.emu.toml", "P28-type-tables")
p28, cats28 = build("obd1-p28", "P28-type-tables", "304stock.bin (ROM number 304)", "`0x60E5` to `0x77A7`",
                    "obd1-p28.maps.toml", ["obd1-p28.extra.toml"], "obd1-p28.auto.toml", "obd1-p28.names.tsv", None, "P30-type-tables")
for old in os.listdir(out_dir):
    if old.startswith(("P30-", "P28-")) and old.endswith(".md"):
        os.remove(os.path.join(out_dir, old))
for pages in (p30, p28):
    for name, text in pages.items():
        with open(os.path.join(out_dir, name + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
# The sidebar: the part before "Reference" and from "How it was done" on is kept; the reference is made here.
sidebar = os.path.join(out_dir, "_Sidebar.md")
text = open(sidebar, encoding="utf-8").read()
head = text.split("**Reference**")[0]
tail = "**How it was done**" + text.split("**How it was done**")[1]
ref = ["**Reference**", ""]
for label, title, cats in (("P30 type", "P30-type-tables", cats30), ("P28 type", "P28-type-tables", cats28)):
    ref.append(f"- [[{label}|{title}]]")
    ref += [f"  - [[{c}|{page}]]" for page, c, _ in cats]
with open(sidebar, "w", encoding="utf-8", newline="\n") as f:
    f.write(head + "\n".join(ref) + "\n\n" + tail)
print(len(p30), "P30 pages,", len(p28), "P28 pages")
