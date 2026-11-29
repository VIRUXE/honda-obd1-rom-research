"""What the emulator showed for each item, as sentences for the descriptions of a definition.

usage: emu_notes.py <out.emu.toml> <listing.asm> <lo, hex> <hi, hex> --effects <name>=<effects.tsv>... --profile <name>=<pc-summary.csv>...
                    [--read-by <table>=<instruction>...]

The effects files are those of emu_survey.py, one per drive, each given the name the sentences
use for its drive ("warm" is left out of the sentences: a leg without a drive is of the warm
drive). The profiles are what `hondaecu-cli record --pc-summary` wrote for each configuration
tried, named by what was different in it ("normal" for the plain car). The listing is the one
survey_tables.py uses; it says which instructions refer to which table. `--read-by` names, for a
table that no instruction names because it is reached through another table's label plus an
offset (hex addresses), the instruction that reads it, so that its runs count as reads.

Writes an extra file for make_xdf.py: an `[emulator]` table of address = sentence. A sentence
says which outputs changed and where when the item was changed, leaving out what
emu_digest.py leaves out, and, when the code read the item's table only in some of the
configurations or in none, says that. An item the survey could not change gets only the
second part. Nothing is written for an item about which there is nothing to say.
"""
import os
import sys

import emu_coverage
import emu_digest
import survey_tables

# How the survey changed an item of each kind (emu_survey.py).
HOW = {"flag": "With the switch the other way", "block": "With every byte raised by 2"}
VALUES_RAISED = "With its values raised by a quarter"
# What is said of each kind of change: the subject, and the change with its leg. The kinds are
# told in this order, and no more than MOST of them.
PHRASES = {
    "fuel": ("injector time", lambda leg, change: f"{change.replace('%', ' %')} {leg}"),
    "spark": ("spark", lambda leg, change: f"{change.replace('deg', '')}° {leg}"),
    "dwell": ("dwell", lambda leg, change: f"{change.replace('%', ' %')} {leg}"),
    "idle valve": ("idle valve duty", lambda leg, change: f"{change} points {leg}"),
    "cut": ("fuel cut", lambda leg, change: f"{change.strip().replace('>', ' became ')} rpm {leg}"),
    "injections": ("number of injections", lambda leg, change: f"{change.strip().replace('>', ' to ')} {leg}"),
    "resets": ("resets of the program", lambda leg, change: f"{change.strip().replace('>', ' to ')} {leg}"),
}
MOST = 3


def phrase(kind, hits):
    """One kind of change: its two largest legs and how many more there are."""
    if kind.startswith("pin "):
        subject = f"output {kind[4:]} high"
        told = [f"{change.strip().partition(' at ')[0].replace('>', ' to ').replace('%', ' %')} of the time {leg}" for _, leg, change in hits[:2]]
    else:
        subject, tell = PHRASES[kind]
        told = [tell(leg, change) for _, leg, change in hits[:2]]
    return f"{subject} " + " and ".join(told) + (f" (and in {len(hits) - 2} more leg{'s' if len(hits) > 3 else ''})" if len(hits) > 2 else "")


def named_pairs(words):
    return [tuple(word.split("=", 1)) for word in words]


def effects_sentence(key, runs, commons):
    """What changed, over all drives; None when the item was not changed in any, "" when nothing changed."""
    rows = [(name, run[key]) for name, run in runs if key in run]
    if not rows or all(row[6].strip() == "nothing to change" for _, row in rows):
        return None
    by_kind = {}
    for (name, row), common in ((pair, commons[pair[0]]) for pair in rows):
        for kind, hits in emu_digest.real_outputs(row, common).items():
            where = "" if name == "warm" else f" ({name} drive)"
            by_kind.setdefault(kind, []).extend((size, f"at {leg}{where}", change) for size, leg, change in hits)
    if not by_kind:
        drives = [name for name, _ in rows]
        return "changing it changed no output in the " + (", ".join(drives[:-1]) + " and " + drives[-1] if len(drives) > 1 else drives[0]) + \
            (" drives." if len(drives) > 1 else " drive.")
    order = [kind for kind in PHRASES if kind in by_kind] + sorted(kind for kind in by_kind if kind not in PHRASES)
    # The outputs of the board come before the counts when there is room for only some.
    order.sort(key=lambda kind: (kind in ("cut", "injections", "resets"), 0))
    parts = [phrase(kind, sorted(by_kind[kind], reverse=True)) for kind in order[:MOST]]
    more = f"; {len(order) - MOST} more kinds of output changed" if len(order) > MOST else ""
    how = HOW.get(key[1], VALUES_RAISED)
    return f"{how}: " + "; ".join(parts) + more + "."


def coverage_sentence(address, tables, references, read_in, tried, read_by_where=None):
    """What the profiles say about where the table of an address is read; "" when it is read in the plain car or nothing is known."""
    if read_by_where and address in read_by_where:
        where = [name for name, legs in read_by_where[address].items() if legs]
    else:
        start = next((s for s, e in tables if s <= address < e), None)
        if start is None or not references.get(start):
            return ""
        where = [name for name, legs in read_in[start].items() if legs]
    if "normal" in where:
        return ""
    if not where:
        return f"The code never read this table in any of the {tried} configurations tried."
    return "The code read this table only " + ", ".join(dict.fromkeys(where)) + "."


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--effects" not in args or "--profile" not in args or args.index("--effects") != 4:
        sys.exit(__doc__)
    out_path, listing, lo, hi = args[0], args[1], int(args[2], 16), int(args[3], 16)
    effects = named_pairs(args[5:args.index("--profile")])
    end = args.index("--read-by") if "--read-by" in args else len(args)
    profiles = named_pairs(args[args.index("--profile") + 1:end])
    read_by = {int(a, 16): int(b, 16) for a, b in named_pairs(args[end + 1:])}

    runs = [(name, emu_digest.load(path)) for name, path in effects]
    commons = {name: emu_digest.common_outputs(run) for name, run in runs}

    code, tables = survey_tables.parse(listing, lo, hi)
    references = {start: survey_tables.references(code, start) for start, _ in tables}
    found = emu_coverage.coverage(listing, lo, hi, [path for _, path in profiles])
    drive_names = {os.path.basename(path).replace("-pc.csv", "").replace(".csv", ""): name for name, path in profiles}
    read_in = {}
    for start, drives in found.items():
        merged = {}
        for drive, legs in drives.items():
            merged.setdefault(drive_names[drive], []).extend(legs)
        read_in[start] = merged
    # A table reached through another label: its own address, not the listing's table around it.
    read_by_where = {}
    for table, instruction in read_by.items():
        where = {}
        for name, path in profiles:
            with open(path, encoding="utf-8") as f:
                where.setdefault(name, []).extend(line.split(",")[0] for line in f if line.split(",")[1:2] == [f"{instruction:04X}"])
        read_by_where[table] = where

    keys = list(dict.fromkeys(key for _, run in runs for key in run))
    notes = {}
    for key in keys:
        address = int(key[0], 16)
        sentences = [s[0].upper() + s[1:] for s in (effects_sentence(key, runs, commons), coverage_sentence(address, tables, references, read_in, len(profiles), read_by_where)) if s]
        if sentences:
            # Two rows at one address (a table surveyed whole, then again as the item it has since become): the later one wins.
            notes[address] = " ".join(sentences)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Made by emu_notes.py from the emulator surveys. Do not edit; run the script again.\n\n[emulator]\n")
        for address in sorted(notes):
            f.write(f'"{address:04X}" = {survey_tables.text(notes[address])}\n')
    print(f"{len(notes)} notes for {len(keys)} items")
