"""Make the table pages of the GitHub wiki from the maps, extra, auto and names files.

usage: python -B wiki_tables.py <wiki clone>

The wiki is its own git repository (git clone https://github.com/VIRUXE/honda-obd1-rom-research.wiki.git);
this script writes into a clone of it, and the clone is committed and pushed from there. It makes,
for each firmware type, one page per table ("P30 Fuel Map (Low Cam)"), one index page per category
("P30 Fuel") and one index page for the type ("P30 type tables"). Every line comes from the
definition files. Pages it made before (named "P30 ..." or "P28 ...") are removed first, so a
table that was renamed leaves no page behind. The other pages of the wiki are written by hand in
the wiki and are not touched.
"""
import os
import re
import sys
import tomllib
from collections import Counter, defaultdict

if len(sys.argv) != 2:
    sys.exit(__doc__)
src = os.path.dirname(os.path.abspath(__file__))
out_dir = sys.argv[1]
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
    return {"title": title, "type_id": type_id, "rom": rom_name, "area": area, "sources": [maps, *extras, auto, names_path] + ([emu_path] if emu_path else []),
            "emu": bool(emu_path), "items": items, "cats": cats, "other": other_label}


def slug(text):
    """A wiki page name: GitHub turns spaces into hyphens, and some characters do not survive in a file name."""
    return re.sub(r"-+", "-", re.sub(r"[^A-Za-z0-9()+,.]+", "-", text)).strip("-")


def link(title):
    return f"[[{title}|{slug(title)}]]"


def write(name, lines):
    with open(os.path.join(out_dir, slug(name) + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")


types = [
    build("obd1-p30", "P30 type tables", "P28-230.bin (ROM number 230)", "`0x6000` to `0x7649`",
          "obd1-p30.maps.toml", ["obd1-p30.extra.toml"], "obd1-p30.auto.toml", "obd1-p30.names.tsv", "obd1-p30.emu.toml", "P28 type tables"),
    build("obd1-p28", "P28 type tables", "304stock.bin (ROM number 304)", "`0x60E5` to `0x77A7`",
          "obd1-p28.maps.toml", ["obd1-p28.extra.toml"], "obd1-p28.auto.toml", "obd1-p28.names.tsv", "obd1-p28.emu.toml", "P30 type tables"),
]
for old in os.listdir(out_dir):
    if old.startswith(("P30-", "P28-")) and old.endswith(".md"):
        os.remove(os.path.join(out_dir, old))

names_by_type = {ty["title"][:3]: {i[2] for i in ty["items"]} for ty in types}
count = 0
for ty in types:
    short, other = ty["title"][:3], ty["other"][:3]
    by_cat = defaultdict(list)
    for i in ty["items"]:
        by_cat[i[0]].append(i)
    levels = Counter(i[5].split(",")[0] for i in ty["items"])
    index = [f"Every item of `{ty['type_id']}.xdf`, which opens `{ty['rom']}` in TunerPro (calibration area {ty['area']}), "
             "one page per table, grouped as TunerPro groups them.", "",
             f"{len(ty['items'])} items. How sure the names are: "
             + ", ".join(f"{n} {k.lower()}" for k, n in sorted(levels.items(), key=lambda kv: -kv[1])) + ". "
             "See [[Reading a table page|Reading-a-table-page]] for what each line of a table page means.", "",
             "| Category | Tables |", "|---|---|"]
    for c in ty["cats"]:
        cat_title = f"{short} {c}"
        index.append(f"| {link(cat_title)} | {len(by_cat[c])} |")
        entries = sorted(by_cat[c], key=lambda i: i[1])
        cat = [f"The {len(entries)} tables of the category \"{c}\" in `{ty['type_id']}.xdf`. All categories: {link(ty['title'])}.", "",
               "| Address | Table | Units | How sure |", "|---|---|---|---|"]
        for _, a, name, shape, units, conf, doc, evidence, note in entries:
            page = f"{short} {name}"
            cat.append(f"| `0x{a:04X}` | {link(page)} | {md(units)} | {conf} |")
            lines = [f"**{ty['type_id']}.xdf**, category {link(cat_title)}. Address `0x{a:04X}` in `{ty['rom']}`.", "",
                     "| | |", "|---|---|", f"| Shape | {md(shape)} |", f"| Units | {md(units)} |", f"| How sure | {conf} |", ""]
            if doc:
                lines += [md(doc), ""]
            if evidence:
                lines += ["## In the code", "", md(evidence), ""]
            if note:
                lines += ["## In the emulator", "", md(note), ""]
            if name in names_by_type[other]:
                lines += [f"The same table in the other firmware type: {link(f'{other} {name}')}.", ""]
            write(page, lines)
            count += 1
        write(cat_title, cat)
    index += ["", f"The other firmware type: {link(ty['other'])}."]
    write(ty["title"], index)
print(count, "table pages")
