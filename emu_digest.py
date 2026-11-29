"""A digest of emu_survey.py's effects.tsv: one short line per item.

usage: emu_digest.py <effects.tsv>... [--all]

Per item: what kind of output changed, in which legs and by how much, and the RAM bytes that
moved. Several effects files (one per drive) are shown side by side per item. Without --all,
items that changed nothing in any of the files are only counted.

Two kinds of change are left out as saying nothing about a table, because they turn up for
almost any change to the ROM: RAM bytes that moved for more than one item in eight (the ROM's
running checksum, timers read at the end of a slice), and output changes that are word for word
the same for more than one item in sixteen of a drive. The second kind comes from a leg in which
the engine sits on an edge, such as the speed at which fuel comes back on a lift-off: any change
that shifts the timing of the program by a few instructions moves it by one step. For the same
reason a change smaller than LEAST is not counted.
"""
import collections
import re
import sys


# The least change that counts, by kind: a share for fuel, dwell, the number of injections and
# the speeds of a fuel cut; degrees for spark; points of duty for the idle valve.
LEAST = {"fuel": 0.01, "dwell": 0.01, "injections": 0.2, "cut": 0.02, "spark": 0.4, "idle valve": 0.4}


def numbers_apart(before, after):
    """How far the numbers of two texts of the same form are apart, as a share; 1 when the form differs."""
    a, b = re.findall(r"\d+", before), re.findall(r"\d+", after)
    if re.sub(r"\d+", "#", before) != re.sub(r"\d+", "#", after) or not a:
        return 1.0
    return max(abs(int(x) - int(y)) / max(int(x), 1) for x, y in zip(a, b))


def load(path):
    """{(address, kind): row} of one effects file, in its order."""
    with open(path, encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t") for line in f][1:]
    return {(r[0], r[1]): r for r in rows}


def outputs(text):
    """{kind: [(size, leg, change)]} from the outputs column."""
    found = collections.defaultdict(list)
    for part in filter(None, (p.strip() for p in text.split(" | "))):
        leg, _, rest = part.partition(": ")
        for m in re.finditer(r"inj1 (\d+)>(\d+)us", rest):
            a, b = int(m.group(1)), int(m.group(2))
            found["fuel"].append((abs(b - a) / max(a, 1), leg, f"{(b - a) / max(a, 1):+.0%}"))
        for m in re.finditer(r"ign ([\d.]+)>([\d.]+)deg", rest):
            d = float(m.group(2)) - float(m.group(1))
            found["spark"].append((abs(d), leg, f"{-d:+.1f}deg"))      # earlier in the cycle = more advance
        for m in re.finditer(r"ign (\d+)>(\d+)us", rest):
            a, b = int(m.group(1)), int(m.group(2))
            found["dwell"].append((abs(b - a) / max(a, 1), leg, f"{(b - a) / max(a, 1):+.0%}"))
        for m in re.finditer(r"iacv ([\d.]+)>([\d.]+)%", rest):
            d = float(m.group(2)) - float(m.group(1))
            found["idle valve"].append((abs(d), leg, f"{d:+.1f}"))
        for m in re.finditer(r"injections (\d+)>(\d+)", rest):
            found["injections"].append((numbers_apart(m.group(1), m.group(2)), leg, f" {m.group(1)}>{m.group(2)}"))
        for m in re.finditer(r"fuel stops,resumes at (.*?) rpm", rest):
            found["cut"].append((numbers_apart(*m.group(1).split(">", 1)), leg, f" {m.group(1)}"))
        for m in re.finditer(r"resets (\d+)>(\d+)", rest):
            found["resets"].append((1, leg, f" {m.group(1)}>{m.group(2)}"))
        for m in re.finditer(r"([A-Za-z/0-9 -]+?) (\d+)%>(\d+)% \(first high at (\S+)>(\S+) rpm\)", rest):
            found["pin " + m.group(1).strip()].append((1, leg, f" {m.group(2)}>{m.group(3)}% at {m.group(4)}>{m.group(5)}"))
    return found


def common_outputs(run):
    """The (kind, leg, change) that more than one item in sixteen of a drive shows, word for word."""
    seen = collections.Counter()
    for row in run.values():
        for kind, hits in outputs(row[4]).items():
            for _, leg, change in hits:
                seen[kind, leg, change] += 1
    return {key for key, n in seen.items() if n > max(2, len(run) / 16)}


def real_outputs(row, common):
    """outputs() of a row without the changes that are common to the drive."""
    found = {}
    for kind, hits in outputs(row[4]).items():
        kept = [hit for hit in hits if (kind, hit[1], hit[2]) not in common and hit[0] >= LEAST.get(kind, 0)]
        if kept:
            found[kind] = sorted(kept, reverse=True)
    return found


def noisy_ram(runs):
    """RAM bytes that moved for more than one item in eight, in any file."""
    moved = collections.Counter()
    total = 0
    for run in runs:
        for r in run.values():
            total += 1
            for a in set(re.findall(r"(?:^|; )([0-9A-F]{3}):", r[5])):
                moved[a] += 1
    return {a for a, n in moved.items() if n > total / 8}


def digest(row, common, noise):
    parts = []
    for kind, hits in real_outputs(row, common).items():
        parts.append(f"{kind.upper()} " + " ".join(f"{leg}{change}" for _, leg, change in hits[:5]) + (f" +{len(hits) - 5}" if len(hits) > 5 else ""))
    ram = [m for m in re.finditer(r"([0-9A-F]{3}): (.*?) ([\d.]+)>([\d.]+)", row[5]) if m.group(1) not in noise]
    if ram:
        parts.append("RAM " + " ".join(f"{m.group(1)}({m.group(2)[:10]} {float(m.group(3)):.0f}>{float(m.group(4)):.0f})" for m in ram[:5]))
    if row[6].strip():
        parts.append("NOTE " + row[6].strip()[:80])
    return " | ".join(parts)


if __name__ == "__main__":
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not paths:
        sys.exit(__doc__)
    runs = [load(path) for path in paths]
    commons = [common_outputs(run) for run in runs]
    noise = noisy_ram(runs)
    keys = list(dict.fromkeys(key for run in runs for key in run))
    quiet = 0
    for key in keys:
        lines = [digest(run[key], common, noise) if key in run else "(not run)" for run, common in zip(runs, commons)]
        row = next(run[key] for run in runs if key in run)
        if "--all" not in sys.argv and not any(line and line != "(not run)" for line in lines):
            quiet += 1
            continue
        print(f"{key[0]} {row[2]}")
        for path, line in zip(paths, lines):
            tag = path.replace("\\", "/").split("/")[-2] if len(paths) > 1 else ""
            print(f"     {tag + ': ' if tag else ''}{line or '-'}")
    print(f"\n{len(keys)} items, {quiet} changed nothing; RAM bytes left out as moving for anything: {' '.join(sorted(noise))}")
    for path, common in zip(paths, commons):
        if common:
            print(f"left out of {path} as common to the drive: " + "; ".join(f"{kind} {leg}{change}" for kind, leg, change in sorted(common)))
