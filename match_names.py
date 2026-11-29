"""Carry names from one ROM to another by the code that reads each table.

usage: match_names.py <named.asm> <names.tsv> <other.asm>

Both listings are made by `rasm66k dasm`. names.tsv has `address (hex) <tab> name` for tables of
the first ROM. For every instruction of the first listing that refers to a named table, the
instructions around it are reduced to their shape (mnemonics and registers, with table, label and
RAM addresses blanked) and looked for in the second listing. Where exactly one place has the same
shape, the table that place refers to gets the name. Prints `address <tab> name <tab> how sure`
for the second ROM: the number is how many neighbouring instructions agreed, with `~` when
one-byte immediates had to be ignored.
"""
import collections
import re
import sys


def instructions(path):
    """(address, text) of every instruction, in listing order."""
    found = []
    for line in open(path, encoding="utf-8", errors="replace"):
        m = re.match(r"^(?:\S+:)?\s+(.*?)\s*;\s([0-9A-F]{4})\s[01]\s", line)
        if m and not m.group(1).startswith(("DB ", "DW ")):
            found.append((int(m.group(2), 16), re.sub(r"\s+", " ", m.group(1))))
    return found


def shape(text):
    text = re.sub(r"tbl_[0-9a-f]{4}", "T", text)
    text = re.sub(r"label_[0-9a-f]{4}|vcal_\w+|int_\w+", "L", text)
    text = re.sub(r"\(0[0-9a-f]{4}h-0[0-9a-f]{4}h\)", "R", text)   # (addr-base)[USP]
    text = re.sub(r"off\(0[0-9a-f]+h\)", "R", text)
    text = re.sub(r"#0[0-9a-f]{3,}h", "#W", text)                    # 16-bit immediates: pointers move
    text = re.sub(r"(?<![#\w])0[0-9a-f]+h", "R", text)               # direct RAM
    return text


def table_of(text):
    m = re.search(r"tbl_([0-9a-f]{4})", text)
    return int(m.group(1), 16) if m else None


named = instructions(sys.argv[1])
other = instructions(sys.argv[3])
names = {}
for line in open(sys.argv[2], encoding="utf-8"):
    if line.strip():
        address, name = line.rstrip("\n").split("\t")
        names.setdefault(int(address, 16), name)

def loose(text):
    """The shape with one-byte immediates blanked too: thresholds written into the code differ between ROMs."""
    return re.sub(r"#0[0-9a-f]+h", "#B", text)


# Windows of (instructions before, instructions after), widest first; each tried with the strict
# shape and then with the loose one. A table gets the name from the widest window that finds
# exactly one place.
WINDOWS = [(6, 6), (5, 5), (4, 4), (8, 0), (0, 8), (3, 3), (6, 0), (0, 6), (5, 0), (0, 5), (2, 2), (4, 0), (0, 4)]
result = {}
for level, reduce in (("", lambda t: t), ("~", loose)):
    named_shapes = [reduce(shape(t)) for _, t in named]
    other_shapes = [reduce(shape(t)) for _, t in other]
    for before, after in WINDOWS:
        index = collections.defaultdict(list)
        for k in range(before, len(other) - after):
            index[tuple(other_shapes[k - before:k + after + 1])].append(k)
        for k in range(before, len(named) - after):
            source = table_of(named[k][1])
            if source not in names:
                continue
            places = index.get(tuple(named_shapes[k - before:k + after + 1]), [])
            if len(places) == 1:
                target = table_of(other[places[0]][1])
                if target is not None:
                    result.setdefault((target, names[source]), f"{before + after}{level}")

by_table = collections.defaultdict(list)
for (target, name), sure in result.items():
    by_table[target].append((sure, name))
for target in sorted(by_table):
    for sure, name in by_table[target]:
        print(f"{target:04X}	{name}	{sure}")
