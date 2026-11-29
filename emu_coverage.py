"""In which legs of a drive the ROM reads each table.

usage: emu_coverage.py <listing.asm> <lo, hex> <hi, hex> <pc-summary.csv>... [--tsv]

The listing is one made by `rasm66k dasm`; a table is every `tbl_xxxx` label in [lo, hi). A
pc-summary is what `hondaecu-cli record --pc-summary` writes: how many times each instruction
ran in each leg. For every table: the legs in which an instruction that refers to it ran, with
how often (the busiest reference), or "never read". Several summaries (several drives) are
listed one after the other. With --tsv: address, drive, legs as tab-separated lines.

An instruction that refers to a table and ran is strong evidence that the table was read then;
a table reached only through another table's address (an index added to a base) shows as never
read here.
"""
import collections
import csv
import os
import sys

import survey_tables


def coverage(listing, lo, hi, summaries):
    """{table address: {drive: [(leg, times)]}} and the order of legs per drive."""
    code, tables = survey_tables.parse(listing, lo, hi)
    refs = {start: [survey_tables.short(code[k])[0] for k in survey_tables.references(code, start)] for start, _ in tables}
    result = {start: {} for start, _ in tables}
    for path in summaries:
        drive = os.path.basename(path).replace("-pc.csv", "").replace(".csv", "")
        ran = collections.defaultdict(dict)
        order = []
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                if row["leg"] not in ran:
                    order.append(row["leg"])
                ran[row["leg"]][int(row["address"], 16)] = int(row["times"])
        for start, addresses in refs.items():
            legs = [(leg, max((ran[leg].get(a, 0) for a in addresses), default=0)) for leg in order]
            result[start][drive] = [(leg, times) for leg, times in legs if times]
    return result


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 4:
        sys.exit(__doc__)
    found = coverage(args[0], int(args[1], 16), int(args[2], 16), args[3:])
    for start, drives in found.items():
        for drive, legs in drives.items():
            text = " ".join(f"{leg}:{times}" for leg, times in legs) or "never read"
            print(f"{start:04X}\t{drive}\t{text}" if "--tsv" in sys.argv else f"{start:04X} {drive}: {text}")
