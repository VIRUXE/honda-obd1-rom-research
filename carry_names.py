"""Names for the tables of a second ROM, from the names of a first ROM and the pairing of their tables.

usage: carry_names.py <names.tsv> <alignment.tsv> > <names of the second ROM.tsv>
       carry_names.py --shapes <extra.toml> <alignment.tsv> <listing 1> <lo> <hi> <listing 2> <lo> <hi> > <shapes of the second ROM.toml>

names.tsv is a names file of survey_tables.py for the first ROM; alignment.tsv is what
align_tables.py printed for the two ROMs. A name is carried only over a pairing marked `sure`,
and only to a table that no other sure pairing claims. An item that starts inside a table (the
second curve of two back to back) is carried at the same distance from the paired table's start.
The units go with the name. Each carried line ends in a remark, which survey_tables.py puts in
the description: where the name came from, and that the RAM addresses in the text are the first
ROM's.

The second form carries the `[[shape]]` entries of the first ROM's extra file the same way, and
only between tables of the same length; an entry with a `name` of its own is specific to its
ROM and is left out. Each carried entry says in its `doc` that its layout and labels are the
first ROM's.
"""
import bisect
import collections
import sys
import tomllib

import survey_tables


def pairing(path):
    """{table of the first ROM: (table of the second, how they were paired)} over the sure pairings no other claims, and every table start of the first."""
    pairs = {}
    starts = []
    for line in open(path, encoding="utf-8"):
        a, b, sure, evidence = line.rstrip("\n").split("\t")
        starts.append(int(a, 16))
        if sure == "sure":
            pairs[int(a, 16)] = (int(b, 16), evidence)
    claims = collections.Counter(b for b, _ in pairs.values())
    return {a: pair for a, pair in pairs.items() if claims[pair[0]] == 1}, sorted(starts)


def table_of(starts, address):
    return starts[bisect.bisect_right(starts, address) - 1] if starts and address >= starts[0] else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if len(sys.argv) == 3:
        pairs, starts = pairing(sys.argv[2])
        for line in open(sys.argv[1], encoding="utf-8"):
            if not line.strip():
                continue
            address, name, breakpoints, values, confidence, evidence, *more = line.rstrip("\n").split("\t")
            address = int(address, 16)
            table = table_of(starts, address)
            if table not in pairs:
                continue
            b, how = pairs[table]
            remark = (f"Carried from the table at 0x{address:04X} of the P30 type, whose code this was read from (the tables were paired by {how}); "
                      "the RAM addresses named are that ROM's.")
            print("\t".join([f"{b + address - table:04X}", name, breakpoints, values, confidence, evidence, more[0] if more else "", remark]))
    elif len(sys.argv) == 10 and sys.argv[1] == "--shapes":
        with open(sys.argv[2], "rb") as f:
            shapes = tomllib.load(f).get("shape", [])
        pairs, starts = pairing(sys.argv[3])
        ends = [dict(survey_tables.parse(sys.argv[k], int(sys.argv[k + 1], 16), int(sys.argv[k + 2], 16))[1]) for k in (4, 7)]
        print("# Made by carry_names.py --shapes from the layouts of the P30 type. Do not edit; run the script again.\n")
        for shape in shapes:
            table = table_of(starts, shape["address"])
            if table not in pairs or "name" in shape:
                continue
            b = pairs[table][0]
            if table not in ends[0] or b not in ends[1] or ends[0][table] - table != ends[1][b] - b:
                continue
            carried = {**shape, "address": b + shape["address"] - table,
                       "doc": "The layout and the labels of the rows and columns are those found in the P30 type's code."}
            print("[[shape]]")
            for key, value in carried.items():
                if isinstance(value, list):
                    print(f"{key} = [" + ", ".join(survey_tables.text(v) for v in value) + "]")
                elif isinstance(value, int):
                    print(f"{key} = 0x{value:04X}" if key == "address" else f"{key} = {value}")
                else:
                    print(f"{key} = {survey_tables.text(value)}")
            print()
    else:
        sys.exit(__doc__)
