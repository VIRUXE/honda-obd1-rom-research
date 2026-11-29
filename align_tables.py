"""Which table of one ROM is which table of another ROM of a related firmware.

usage: align_tables.py <rom A> <listing A> <lo> <hi> <rom B> <listing B> <lo> <hi>

Prints, for every labelled table of A's data area, the table of B taken to be the same one, with
the evidence: `code` (match_names.py finds the code that reads it, with its score), `order` (the
two lists of tables, compared in address order by length and shape, pair them up) and `bytes`
(B's table of the same length and shape that is closest, when at least 85 % of the bytes are
equal). A pairing is given as sure when the code score is 8 or more, when two kinds of evidence
agree, or when a table of 8 bytes or more is the same byte for byte; otherwise it is marked `?`,
and `-` means none.
Columns: A address, B address or -, sure or ?, evidence.
"""
import difflib
import os
import subprocess
import sys
import tempfile

import survey_tables

rom_a, rom_b = open(sys.argv[1], "rb").read(), open(sys.argv[5], "rb").read()
_, tables_a = survey_tables.parse(sys.argv[2], int(sys.argv[3], 16), int(sys.argv[4], 16))
_, tables_b = survey_tables.parse(sys.argv[6], int(sys.argv[7], 16), int(sys.argv[8], 16))


def key(rom, start, end):
    found = survey_tables.curves(rom[start:end])
    return (end - start, tuple((step, entries) for _, step, entries in found))


# Evidence 1: the code.
with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False, encoding="utf-8", newline="\n") as f:
    f.write("".join(f"{start:04X}\t{start:04X}\n" for start, _ in tables_a))
here = os.path.dirname(os.path.abspath(__file__))
out = subprocess.run([sys.executable, os.path.join(here, "match_names.py"), sys.argv[2], f.name, sys.argv[6]], capture_output=True, text=True, check=True).stdout
os.unlink(f.name)
code = {}
for line in out.splitlines():
    b, a, score = line.split("\t")
    code.setdefault(int(a, 16), []).append((int(score.rstrip("~")), int(b, 16)))

# Evidence 2: the order.
keys_a = [key(rom_a, *t) for t in tables_a]
keys_b = [key(rom_b, *t) for t in tables_b]
order = {}
for block in difflib.SequenceMatcher(None, keys_a, keys_b, autojunk=False).get_matching_blocks():
    for i in range(block.size):
        order[tables_a[block.a + i][0]] = tables_b[block.b + i][0]

# Evidence 3: the bytes. Among B's tables of the same length and shape, the one most like A's,
# when it is at least 85 % the same and no other is as close.
def likeness(start, end, b):
    return sum(x == y for x, y in zip(rom_a[start:end], rom_b[b:b + end - start])) / (end - start)


closest = {}
for (start, end), k in zip(tables_a, keys_a):
    if end - start < 4:
        continue
    scored = sorted(((likeness(start, end, b), b) for (b, _), kb in zip(tables_b, keys_b) if kb == k), reverse=True)
    if scored and scored[0][0] >= 0.85 and (len(scored) == 1 or scored[1][0] < scored[0][0]):
        closest[start] = scored[0]

for start, end in tables_a:
    candidates = {}
    for score, b in code.get(start, []):
        candidates.setdefault(b, []).append(f"code {score}")
    if start in order:
        candidates.setdefault(order[start], []).append("order")
    if start in closest:
        candidates.setdefault(closest[start][1], []).append(f"bytes {closest[start][0]:.0%}")
    best = None
    for b, evidence in candidates.items():
        top = max((int(e.split()[1]) for e in evidence if e.startswith("code")), default=0)
        sure = top >= 8 or len({e.split()[0] for e in evidence}) >= 2 or ("bytes 100%" in evidence and end - start >= 8)
        rank = (sure, len(evidence), top)
        if best is None or rank > best[0]:
            best = (rank, b, sure, evidence)
    if best is None:
        print(f"{start:04X}	-	-	")
    else:
        print(f"{start:04X}	{best[1]:04X}	{'sure' if best[2] else '?'}	{', '.join(best[3])}")
