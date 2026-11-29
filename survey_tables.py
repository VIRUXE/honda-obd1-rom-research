"""Every labelled table of a listing's data area: its bytes, a guess at its shape, and the
instructions that load it.

usage: survey_tables.py <rom.bin> <listing.asm> <lo, hex> <hi, hex> [context lines]
       survey_tables.py <rom.bin> <listing.asm> <lo, hex> <hi, hex> --toml <out.toml> <maps.toml> [<extra.toml>...] [<names.tsv>...]

The listing is one made by `rasm66k dasm`; a table is every `tbl_xxxx` label in [lo, hi), and it
runs to the next label. The first form prints the survey. The second writes an extra file for
make_xdf.py with an item for every table that the maps file and the given extra files do not
already show in full: a curve where the bytes have the shape of one, a block of bytes otherwise.

A names file gives such items their names: lines of address (hex), name, what the breakpoints
are, what the values are, how sure (high, medium, low) and the evidence, separated by tabs, and
optionally a seventh field, the units: `x=<kind>` for the breakpoints and `v=<kind>` for the
values (kinds of make_xdf.py), so that the item shows engineering units and not stored
numbers. `v=flag` makes a one-byte table a switch. An eighth field, a remark, is added to the
description as it is (carry_names.py uses it to say where a carried name came from).

An extra file may hold `[[shape]]` entries for tables whose layout the guess gets wrong or that
hold several things: `address`, `layout` ("pairs", "triplets": breakpoint byte and a byte or a
word; "bytes", "words": plain lists), `count`, and optionally `cols` and `rows` (the names of the
columns and rows of a list), `x` and `value` (kinds of make_xdf.py), `part` (added to the
table's name, for a table shown as several items), `name` and `doc`. `of` gives the address
whose line of the names file names the item, for a piece that the listing put under another
table's label; `crosses = true` lets an item run on into the next table, when the listing has a
label in the middle of it. The part of a table that no shape and no named item shows is still
shown, as bytes.
"""
import re
import sys
import tomllib

import make_xdf

# The RAM variable loaded into A before a curve is looked up says what its breakpoints are. Which
# variable is what differs between firmware types, so the extra files say it: an `[inputs]` table
# of RAM address (hex, as text) = [breakpoint kind of make_xdf.py, what it is].
INPUTS = {}
# address: (name, breakpoints, values, how sure, evidence[, units[, remark]]), from the names files.
NAMES = {}
# The `[[shape]]` entries of the extra files.
SHAPES = []
SURE = {"high": "Identified from the code.", "medium": "Probable: part of this reading is inferred.", "low": "Uncertain: the evidence is weak."}
# Where a named item goes in the tree: the first group one of whose words is in its name.
GROUPS = [
    ("Fuel Corrections", ("open loop enrichment",)),
    ("Limits", ("speed limiter",)),
    ("Firmware and Options", ("fault", "serial", "data link", "debug", "strap", "option", "not a table", "sequence", "start-up values", "enable",
                              "adjuster", "test mode", "specification code", "octave", "crank position")),
    ("Automatic Gearbox", ("lock-up", "shift", "gear", "slip", "d3", "d4", "automatic gearbox", "a/t")),
    ("VTEC", ("vtec",)),
    ("Idle", ("idle", "dashpot")),
    ("Closed Loop", ("closed loop", "o2", "oxygen", "long term", "feedback")),
    ("Ignition Corrections", ("ignition", "dwell", "knock", "retard", "spark")),
    ("Limits", ("rev limit", "fuel cut", "speed limit", "torque reduction", "cylinder cut")),
    ("Outputs", ("fan", "alternator", "a/c", "egr", "purge", "lamp", "fuel pump")),
    ("Fuel Corrections", ("fuel", "enrichment", "injector", "injection", "tip-in", "decel", "lean", "cranking", "after-start", "barometric",
                          "open loop", "full throttle", "map")),
]


def group_of(name):
    words = name.lower()
    return next((group for group, keys in GROUPS if any(re.search(rf"\b{re.escape(k)}\b", words) for k in keys)), "Other Tables")


# Added to the name of a table of which a named item already shows a part under the same name.
WHOLE = " (Whole Entry)"


def kind_of(breakpoints):
    """The breakpoint kind of make_xdf.py for a names file's description of the breakpoints."""
    words = breakpoints.lower()
    if "temperature" in words:
        return "temp"
    if "linear rpm" in words:
        return "rpm-linear"
    if "rpm" in words or "engine speed" in words:
        return "rpm-code"
    if "map code" in words or "manifold" in words:
        return "map-code"
    if "road speed" in words or "km/h" in words:
        return "kmh"
    return "raw"


def units_of(address):
    """{"x": kind, "v": kind} from the units field of the names file; either may be missing."""
    more = NAMES.get(address, ())[5:]
    found = dict(part.split("=", 1) for part in more[0].split()) if more and more[0] else {}
    for key, kind in found.items():
        known = make_xdf.BREAKPOINTS if key == "x" else {**make_xdf.VALUES, "flag": None} if key == "v" else {}
        if kind not in known:
            sys.exit(f"{address:04X}: unknown unit `{key}={kind}`")
    return found


def as_stored(doc, kind):
    """The description, saying so when the values are shown as stored."""
    return doc + ("" if kind not in (None, "raw8", "raw16") or "as stored" in doc else " Values shown as stored.")


def named(address, kind, placeholder, doc):
    """(category, name, doc, breakpoint kind or None, value kind or None) of an item, from the names files when they have it."""
    if address not in NAMES:
        return f"Unmapped {kind}", placeholder, doc, None, None
    name, breakpoints, values, sure = NAMES[address][:4]
    units = units_of(address)
    # The evidence stays in the names file: it is a trace of the code, of no use in a tuning program.
    remark = NAMES[address][6] if len(NAMES[address]) > 6 else ""
    parts = [f"Values: {values}." if values not in ("", "-") else "", f"Breakpoints: {breakpoints}." if breakpoints not in ("", "-") else "",
             SURE[sure], remark]
    x = units.get("x") or (kind_of(breakpoints) if breakpoints not in ("", "-", "unknown") else None)
    return group_of(name), name, " ".join(p for p in parts if p), x, units.get("v")


def parse(listing_path, lo, hi):
    lines = open(listing_path, encoding="utf-8", errors="replace").read().splitlines()
    code = [line for line in lines if re.search(r";\s[0-9A-F]{4}\s[01]\s", line) and " DB " not in line and " DW " not in line]
    labels = sorted({int(m, 16) for line in lines for m in re.findall(r"^tbl_([0-9a-f]{4}):", line) if lo <= int(m, 16) < hi})
    return code, list(zip(labels, labels[1:] + [hi]))


def short(line):
    m = re.match(r"^(\S+:)?\s*(.*?)\s*;\s([0-9A-F]{4})\s", line)
    return (int(m.group(3), 16), re.sub(r"\s+", " ", m.group(2))) if m else (0, line.strip())


def curve(data):
    """(bytes per entry, entries) when the bytes are breakpoints falling from FF to 00, each followed by a value."""
    for step in (2, 3):
        if len(data) >= 2 * step and len(data) % step == 0:
            xs = data[::step]
            if xs[0] == 0xFF and xs[-1] == 0 and all(a > b for a, b in zip(xs, xs[1:])):
                return step, len(xs)
    return None


def curves(data):
    """The data as one curve, or as several of the same size back to back: [(offset, step, entries)]."""
    for parts in (1, 2, 3, 4):
        if len(data) % parts == 0:
            size = len(data) // parts
            found = [curve(data[k * size:(k + 1) * size]) for k in range(parts)]
            if all(found):
                return [(k * size, *found[k]) for k in range(parts)]
    return []


def references(code, start):
    return [k for k, line in enumerate(code) if re.search(rf"tbl_{start:04x}\b", line)]


def ram_loaded(instruction):
    m = re.match(r"LB A, (?:off\()?([0-9a-f]+)h\)?$", instruction)
    return int(m.group(1), 16) if m else None


def input_of(code, k):
    """What is in A when the table loaded by instruction k is looked up, when it is a known input.

    A load of a RAM byte between instruction k and the next call wins; otherwise the nearest
    one in the ten instructions before k. Loads from registers are passed over.
    """
    for j in range(k + 1, min(len(code), k + 8)):
        instruction = short(code[j])[1]
        if instruction.startswith(("VCAL", "CAL")):
            break
        if ram_loaded(instruction) is not None:
            return INPUTS.get(ram_loaded(instruction))
    for j in range(k - 1, max(-1, k - 11), -1):
        if ram_loaded(short(code[j])[1]) is not None:
            return INPUTS.get(ram_loaded(short(code[j])[1]))
    return None


def width_for(length):
    for width in (16, 10, 8, 12, 14, 6, 7, 5, 4, 3, 2):
        if length > width and length % width == 0:
            return width
    return length if length <= 32 else 1


def text(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def value_kind(unit, bits):
    """The value kind for an item: the names file's unit when it is of the item's width, else as stored."""
    if unit and unit != "flag" and make_xdf.VALUES[unit][0] == bits:
        return unit
    return "raw8" if bits == 8 else "raw16"


def shaped(shape, table_start, used, partly):
    """The item of one `[[shape]]` entry, and the bytes it takes."""
    address, layout, count = shape["address"], shape["layout"], shape["count"]
    source = shape.get("of", address if address in NAMES else table_start)
    category, name, doc, x, unit = named(source, "Data", f"Data {address:04X}", "Read by the code.")
    if "name" in shape:
        name = shape["name"]
        category = group_of(name)
    elif "part" in shape:
        name = f'{name} ({shape["part"]})'
    elif partly and source in NAMES:
        name += WHOLE
    if name in used:
        sys.exit(f"shape at {address:04X}: a second item named `{name}`")
    used.add(name)
    doc = (shape["doc"] + " " + doc) if "doc" in shape and source in NAMES else shape.get("doc", doc)
    if layout not in ("pairs", "triplets", "bytes", "words", "wordpairs"):
        sys.exit(f"shape at {address:04X}: unknown layout `{layout}`")
    bits = 8 if layout in ("pairs", "bytes") else 16
    if layout == "wordpairs":
        # Entries of a breakpoint word and a value word: a curve whose breakpoints are a 16-bit
        # value kind (`x`, one of make_xdf.VALUES), shown on the axis in that kind's unit.
        value = shape.get("value") or "raw16"
        head = [f"category = {text(shape.get('category', category))}", f"name = {text(name)}", f"doc = {text(as_stored(doc, value))}", f"address = 0x{address:04X}"]
        if address != source:
            head.append(f"emulator = 0x{source:04X}")
        extra = [f'x_unit = {text(shape["x_unit"])}'] if "x_unit" in shape else []
        item = ["[[curve]]", *head, f"count = {count}", 'x = "raw"', f'x_value = "{shape["x"]}"', *extra, f'value = "{value}"', ""]
        return item, range(address, address + count * 4)
    value = shape.get("value") or value_kind(unit, bits)
    head = [f"category = {text(shape.get('category', category))}", f"name = {text(name)}", f"doc = {text(as_stored(doc, value))}", f"address = 0x{address:04X}"]
    if address != source:
        head.append(f"emulator = 0x{source:04X}")   # where make_xdf.py finds what the emulator showed for the whole table
    if layout in ("pairs", "triplets"):
        size = count * (1 + bits // 8)
        item = ["[[curve]]", *head, f"count = {count}", f'x = "{shape.get("x", x or "raw")}"', f'value = "{value}"', ""]
    else:
        size = count * bits // 8
        col_names = shape.get("cols") or ([str(c + 1) for c in range(count)] if count <= 16 else None)
        if col_names is None:
            sys.exit(f"shape at {address:04X}: a list of {count} needs `cols`")
        if count % len(col_names):
            sys.exit(f"shape at {address:04X}: {count} values do not fill rows of {len(col_names)}")
        rows = count // len(col_names)
        # Without names, rows are records ("Point n") when the columns name fields, or index ranges
        # ("0-7") when the columns are positions ("+0", "+1", ...).
        width = len(col_names)
        positional = all(c.startswith("+") or c.isdigit() for c in col_names)
        row_names = shape.get("rows") or (([f"{r * width}-{r * width + width - 1}" for r in range(rows)] if positional
                                           else [f"Point {r + 1}" for r in range(rows)]) if rows > 1 else ["Value"])
        if len(row_names) != rows:
            sys.exit(f"shape at {address:04X}: {len(row_names)} row names for {rows} rows")
        item = ["[[grid]]", *head, "rows = [" + ", ".join(text(r) for r in row_names) + "]", "cols = [" + ", ".join(text(c) for c in col_names) + "]",
                f'value = "{value}"'] + ([f'output = "{shape["output"]}"'] if "output" in shape else []) + [""]
    return item, range(address, address + size)


def auto(rom, code, tables, shown):
    out = ["# Made by survey_tables.py: every table of the data area that the maps file and the named extra",
           "# files do not show in full. Do not edit; run the script again.", ""]
    used = set()
    for start, end in tables:
        if all(a in shown for a in range(start, end)):
            continue
        data = rom[start:end]
        refs = references(code, start)
        read_at = ", ".join(f"0x{short(code[k])[0]:04X}" for k in refs[:4]) or "no instruction of the listing"
        partly = " Part of it is also shown by a named item." if any(a in shown for a in range(start, end)) else ""

        shapes = sorted((s for s in SHAPES if start <= s["address"] < end), key=lambda s: s["address"])
        if shapes:
            taken = set()
            for shape in shapes:
                item, span = shaped(shape, start, used, bool(partly))
                if any(a in taken or a in shown for a in span) or (not shape.get("crosses") and any(not start <= a < end for a in span)):
                    sys.exit(f'shape at {shape["address"]:04X}: it overlaps another item or leaves its table')
                out += item
                taken.update(span)
                shown.update(a for a in span if a >= end)   # the next table sees what ran on into it as shown
            # What neither a shape nor a named item shows, in runs.
            runs = []
            for a in (a for a in range(start, end) if a not in taken and a not in shown):
                if runs and runs[-1][-1] == a - 1:
                    runs[-1].append(a)
                else:
                    runs.append([a])
            # A long run that only fits rows of two or three bytes is shown in rows of 16 and a rest.
            runs = [part for run in runs for part in ([run[:len(run) // 16 * 16], run[len(run) // 16 * 16:]]
                                                         if len(run) > 32 and width_for(len(run)) < 8 else [run]) if part]
            for run in runs:
                where = f"{run[0]:04X}" if len(run) == 1 else f"{run[0]:04X} to {run[-1]:04X}"
                filler = all(rom[a] == rom[run[0]] for a in run) and rom[run[0]] in (0x00, 0xFF)
                if filler:
                    name, doc = f"Unused Bytes {where}", f"Filler, all {rom[run[0]]:02X}h: the layout found for the table at 0x{start:04X} does not read these bytes."
                else:
                    name = f'{named(start, "Data", f"Data {start:04X}", "")[1]}: Bytes {where}'
                    doc = "The part of this table that its layout does not account for, as stored."
                out += ["[[block]]", f'category = "{"Unused Bytes" if filler else "Unmapped Data"}"', f"name = {text(name)}", f"doc = {text(doc)}",
                        f"address = 0x{run[0]:04X}", f"length = {len(run)}", f"width = {width_for(len(run))}", ""]
            continue

        rest = [a for a in range(start, end) if a not in shown]
        if partly and all(rom[a] == rom[rest[0]] for a in rest) and rom[rest[0]] in (0x00, 0xFF) and rest == list(range(rest[0], rest[-1] + 1)):
            # A named item shows the table and only filler is left over.
            where = f"{rest[0]:04X}" if len(rest) == 1 else f"{rest[0]:04X} to {rest[-1]:04X}"
            out += ["[[block]]", 'category = "Unused Bytes"', f"name = {text(f'Unused Bytes {where}')}",
                    f"doc = {text(f'Filler, all {rom[rest[0]]:02X}h, after what the named item at 0x{start:04X} shows.')}",
                    f"address = 0x{rest[0]:04X}", f"length = {len(rest)}", f"width = {width_for(len(rest))}", ""]
            continue

        found = curves(data)
        if found:
            known = next((i for i in (input_of(code, k) for k in refs) if i), None)
            for n, (offset, step, entries) in enumerate(found):
                part = f" part {n + 1}" if len(found) > 1 else ""
                by = f" by {known[1]}" if known else ""
                doc = f"Read by the code at {read_at}. Values as stored." + (
                    f" The breakpoints are taken to be {known[1]} from the code before the read; that was not confirmed." if known
                    else " What the breakpoints stand for was not worked out; they are shown as stored.") + partly
                category, name, doc, x, unit = named(start + offset, "Curves", f"Curve {start:04X}{part}{by}", doc)
                name += WHOLE if partly and start + offset in NAMES else ""
                used.add(name)
                value = value_kind(unit, 8 if step == 2 else 16)
                out += ["[[curve]]", f"category = {text(category)}", f"name = {text(name)}", f"doc = {text(as_stored(doc, value))}",
                        f"address = 0x{start + offset:04X}", f"count = {entries}", f'x = "{x or (known[0] if known else "raw")}"',
                        f'value = "{value}"', ""]
        else:
            name = f"Byte {start:04X}" if len(data) == 1 else f"Data {start:04X} ({len(data)} bytes)"
            category, name, doc, _, unit = named(start, "Data", name, f"Read by the code at {read_at}. Shown as stored; what it stands for was not worked out." + partly)
            name += WHOLE if partly and start in NAMES else ""
            used.add(name)
            if unit == "flag":
                if len(data) != 1:
                    sys.exit(f"{start:04X}: only a one-byte table can be a switch")
                out += ["[[flag]]", f"category = {text(category)}", f"name = {text(name)}", f"doc = {text(doc)}", f"address = 0x{start:04X}", ""]
                continue
            out += ["[[block]]", f"category = {text(category)}", f"name = {text(name)}", f"doc = {text(as_stored(doc, None))}",
                    f"address = 0x{start:04X}", f"length = {len(data)}", f"width = {width_for(len(data))}", ""]
    return "\n".join(out)


if __name__ == "__main__":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    rom = open(sys.argv[1], "rb").read()
    code, tables = parse(sys.argv[2], int(sys.argv[3], 16), int(sys.argv[4], 16))
    if len(sys.argv) > 6 and sys.argv[5] == "--toml":
        tomls = [a for a in sys.argv[8:] if not a.endswith(".tsv")]
        for path in (a for a in sys.argv[8:] if a.endswith(".tsv")):
            for line in open(path, encoding="utf-8"):
                if line.strip():
                    address, *rest = [field.strip() for field in line.rstrip("\n").split("\t")]
                    NAMES[int(address, 16)] = tuple(rest)
        pack, extra = make_xdf.load(sys.argv[7], tomls)
        for path in tomls:
            with open(path, "rb") as f:
                loaded = tomllib.load(f)
            INPUTS.update({int(k, 16): tuple(v) for k, v in loaded.get("inputs", {}).items()})
            # A shape at an address an earlier file already shapes is left out: the hand-made extra
            # file, given first, overrides a shape carried from the other firmware type.
            taken = {s["address"] for s in SHAPES}
            SHAPES.extend(s for s in loaded.get("shape", []) if s["address"] not in taken)
        with open(sys.argv[6], "w", encoding="utf-8", newline="\n") as f:
            f.write(auto(rom, code, tables, make_xdf.covered(pack, extra)))
    else:
        context = int(sys.argv[5]) if len(sys.argv) > 5 else 3
        for start, end in tables:
            data = rom[start:end]
            found = curves(data)
            shape = " ".join(f"{'pairs' if step == 2 else 'triplets'} x{entries}" for _, step, entries in found)
            print(f"== {start:04X} len {len(data)} {shape}")
            print("   " + " ".join(f"{b:02x}" for b in data[:48]) + (" ..." if len(data) > 48 else ""))
            for k in references(code, start):
                for j in range(max(0, k - context), min(len(code), k + context + 1)):
                    address, instruction = short(code[j])
                    print(("   > " if j == k else "     ") + f"{address:04X} {instruction}")
                print("     --")
