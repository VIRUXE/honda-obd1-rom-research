"""What clock the code that reads a table runs on, and what RAM it works with, for items without units.

usage: unit_hints.py <xdf> <listing.asm> <drive.txt> <profile.csv>... [--only <address,...>]

A "step per pass" or a "delay in passes" only becomes a time once it is known which clock the code
runs on. The instruction profiles of `hondaecu-cli record --pc-summary` (one per drive) count how
often each instruction ran in each leg; dividing by the leg's length gives a rate, and the pattern
of rates over the legs at different engine speeds says which clock it is:

  per firing     rises with engine speed, 2 per revolution (the engine calculation; 1 per
                 revolution at high speed, when the calculation is skipped every other firing)
  per crank tooth 12 per revolution
  10 ms, 20 ms, 100 ms  the same at every engine speed
  background     falls as engine speed rises: the main loop, run in the time left over

For each item of the definition that has neither a conversion nor a unit, the instructions that
name its label (tbl_xxxx in the listing) are found, the clock of each is given from the profiles,
and the RAM addresses used in the 12 instructions after it are listed (these say what the value is
compared with, added to or multiplied by). Written to stdout as one block per item.
"""
import collections
import csv
import re
import sys

CLOCKS = [
    ("per crank tooth", lambda r, rev: abs(r / rev - 12) < 1.5),
    ("per firing (2 per revolution)", lambda r, rev: abs(r / rev - 2) < 0.25),
    ("per revolution", lambda r, rev: abs(r / rev - 1) < 0.15),
]
FIXED = [(10, "every 10 ms"), (20, "every 20 ms"), (100, "every 100 ms")]


def drive_legs(path):
    legs = {}
    for line in open(path, encoding="utf-8"):
        line = line.split("#")[0].strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split(";")]
        rpm = re.search(r"rpm=(\d+)(?:\.\.(\d+))?", parts[2] if len(parts) > 2 else "")
        steady = rpm and not rpm.group(2) and int(rpm.group(1)) >= 600
        legs[parts[0]] = (float(parts[1]), int(rpm.group(1)) if steady else None)
    return legs


def clock_of(rates):
    """rates: [(per second, rpm)] over the steady legs in which the instruction ran."""
    if not rates:
        return "not run"
    if all(abs(r - rates[0][0]) < 0.08 * rates[0][0] + 1 for r, _ in rates) and len({rpm for _, rpm in rates}) > 1:
        period = 1000 / rates[0][0]
        for ms, name in FIXED:
            if abs(period - ms) < 0.15 * ms:
                return name
        return f"fixed, every {period:.0f} ms"
    # Legs where a condition skipped the code part of the time do not count against a clock: the
    # clock is the one most legs agree on, provided they are at two engine speeds at least.
    votes = collections.Counter()
    for r, rpm in rates:
        name = next((n for n, test in CLOCKS if test(r, rpm / 60)), None)
        if name:
            votes[name, rpm] += 1
    for name in (n for n, _ in CLOCKS):
        speeds = {rpm for (n, rpm) in votes if n == name}
        if sum(v for (n, _), v in votes.items() if n == name) * 2 > len(rates) and (len(speeds) > 1 or len({rpm for _, rpm in rates}) == 1):
            return name + ("" if len(speeds) > 1 else f" (seen at {speeds.pop()} rpm only)")
    fastest = collections.defaultdict(float)
    for r, rpm in rates:
        fastest[rpm] = max(fastest[rpm], r)
    by_speed = sorted(fastest.items())
    if len(by_speed) > 1 and by_speed[-1][1] < by_speed[0][1] * 0.7 and all(b[1] < a[1] * 1.1 for a, b in zip(by_speed, by_speed[1:])):
        return "background loop (" + ", ".join(f"{1000 / r:.0f} ms at {rpm}" for rpm, r in by_speed) + ")"
    return "unclear: " + ", ".join(f"{r / (rpm / 60):.2f}/rev at {rpm}" for r, rpm in rates)


def main():
    args, only = [], None
    words = iter(sys.argv[1:])
    for w in words:
        if w == "--only":
            only = {int(a, 16) for a in next(words).split(",")}
        else:
            args.append(w)
    if len(args) < 4:
        sys.exit(__doc__)
    xdf, listing, drive, profiles = args[0], args[1], args[2], args[3:]
    legs = drive_legs(drive)
    counts = collections.defaultdict(lambda: collections.defaultdict(int))
    for path in profiles:
        for row in csv.DictReader(open(path, encoding="utf-8")):
            if row["leg"] in legs and legs[row["leg"]][1]:
                counts[int(row["address"], 16)][row["leg"]] = max(counts[int(row["address"], 16)][row["leg"]], int(row["times"]))
    code = []
    for line in open(listing, encoding="utf-8", errors="replace"):
        m = re.search(r";\s([0-9A-F]{4})\s[01]\s", line)
        if m and " DB " not in line and " DW " not in line:
            code.append((int(m.group(1), 16), re.sub(r"\s+", " ", line.split(";")[0]).strip()))
    text = open(xdf, encoding="utf-8").read()
    for block in re.findall(r"<XDF(?:TABLE|CONSTANT)\b.*?</XDF(?:TABLE|CONSTANT)>", text, re.S):
        title = re.search(r"<title>(.*?)</title>", block).group(1)
        z = re.search(r'<XDFAXIS id="z".*?</XDFAXIS>', block, re.S)
        part = z.group(0) if z else block
        eq = re.search(r'equation="([^"]*)"', part)
        units = re.search(r"<units>(.*?)</units>", part)
        if (eq and eq.group(1) not in ("X", "")) or (units and units.group(1).strip()):
            continue
        found = re.search(r'mmedaddress="0x([0-9A-Fa-f]+)"', part) or re.search(r"<address>0x([0-9A-Fa-f]+)", block)
        if not found:
            continue
        address = int(found.group(1), 16)
        if only and address not in only:
            continue
        # The label is the table's start; breakpoint-first layouts start one byte or so earlier.
        labels = [f"tbl_{a:04x}" for a in range(address - 2, address + 1)]
        print(f"== {address:04X} {title}")
        for i, (at, instruction) in enumerate(code):
            if not any(re.search(rf"\b{label}\b", instruction) for label in labels):
                continue
            rates = [(counts[at][leg] / legs[leg][0], legs[leg][1]) for leg in legs if legs[leg][1] and counts[at].get(leg)]
            ram = []
            for _, later in code[i + 1:i + 13]:
                ram += [r.upper() for r in re.findall(r"\b([0-9A-Fa-f]{3})h\b", later)]
            print(f"   {at:04X} {instruction:40s} {clock_of(rates)}; RAM after: {' '.join(dict.fromkeys(ram))}")


if __name__ == "__main__":
    main()
