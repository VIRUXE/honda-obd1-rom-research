"""What changing a table does to the running ROM, measured in the emulator.

usage: emu_survey.py <rom.bin> <drive.txt> <out dir> <maps.toml> <extra.toml>... [--only <address,...>] [--jobs N] [--car key=value]...

For every item of the definition (the maps of the maps file, the items of the extra files), a copy of
the ROM is made with that item's stored values changed, its checksum corrected, and
`hondaecu-cli record` runs it over the drive. Each recording is compared with that of the
unchanged ROM, leg by leg: injector pulse width, number of injections, spark position, dwell,
idle valve duty, the board's output pins, and every RAM byte. One line per item goes to
<out dir>/effects.tsv; the recordings themselves are deleted as they are compared.

How an item is changed: a curve, grid or map has its values raised by a quarter (at least 2, held
within the byte or word); a single value the same; a switch is turned the other way; a block of
bytes has every byte raised by 2. Breakpoints are left alone.

The drive is a drive file of `hondaecu-cli record` (docs/RECORD.md of that project). Needs
hondaecu-cli: the path in HONDAECU_CLI, or built in ../hondaecu/hondaecu-cli/target/release, and Python 3.11 or later.
"""
import csv
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import make_xdf

HERE = os.path.dirname(os.path.abspath(__file__))
EMULATOR = os.environ.get("HONDAECU_CLI") or os.path.join(HERE, "..", "hondaecu", "hondaecu-cli", "target", "release", "hondaecu-cli.exe")
RAM_FROM, RAM_TO = 0x080, 0x400          # below 80h are the processor's own registers
OUTPUTS = ["inj1_us", "ign_rise_deg", "ign_low_us", "iacv_duty_pct"]
PORT_BITS = {("port_b", 0): "A/C clutch off", ("port_b", 1): "purge off", ("port_b", 2): "alternator control", ("port_b", 3): "fan off",
             ("port_b", 4): "lock-up", ("port_b", 5): "interlock", ("port_b", 7): "fuel pump off", ("port_c", 0): "VTEC solenoid",
             ("port_c", 1): "VTEC series", ("port_c", 2): "O2 heater off", ("port_c", 4): "MIL", ("port_c", 6): "engine mount"}


def raised(value, top):
    return min(top, max(value + 2, round(value * 1.25)))


def lowered(value, top):
    return max(0, min(value - 2, round(value * 0.75)))


def changes(kind, item, rom):
    """The bytes to write for an item: {address: value}. Values are raised; where every one of
    them is already as high as it goes (a table switched off with FFh), they are lowered."""
    return changed(kind, item, rom, raised) or changed(kind, item, rom, lowered)


def changed(kind, item, rom, raised):
    out = {}

    def put(address, bits, value):
        out[address] = value & 0xFF
        if bits > 8:
            out[address + 1] = value >> 8

    def get(address, bits):
        return rom[address] | (rom[address + 1] << 8 if bits > 8 else 0)

    address = item["address"]
    if kind == "param":
        cells = item["rows"] * item["cols"]
        for a in range(address, address + cells):
            put(a, 8, raised(rom[a], 255))
    elif kind == "flag":
        put(address, 8, 0x00 if rom[address] else 0xFF)
    elif kind == "block":
        for a in range(address, address + item["length"]):
            put(a, 8, min(255, rom[a] + 2))
    else:
        bits = make_xdf.VALUES[item["value"]][0]
        top, size = (1 << bits) - 1, bits // 8
        if kind == "scalar":
            put(address, bits, raised(get(address, bits), top))
        elif kind == "grid":
            for i in range(len(item["rows"]) * len(item["cols"])):
                put(address + i * size, bits, raised(get(address + i * size, bits), top))
        else:  # curve: the value follows each breakpoint byte
            for i in range(item["count"]):
                a = address + i * (1 + size) + 1
                put(a, bits, raised(get(a, bits), top))
    return {a: v for a, v in out.items() if rom[a] != v}


def with_checksum(rom):
    rom[0x7FFF] = (-sum(rom[:0x7FFF])) & 0xFF
    return rom


def record(rom_path, drive, out_base, car):
    command = [EMULATOR, "record", rom_path, out_base + ".csv", "--drive", drive, "--ram-summary", out_base + ".ram.csv"]
    for setting in car:
        command += ["--set", setting]
    # At idle priority: a survey is hundreds of runs, and the machine may be in use.
    done = subprocess.run(command, capture_output=True, text=True, creationflags=getattr(subprocess, "IDLE_PRIORITY_CLASS", 0))
    return done.returncode, (done.stdout + done.stderr).strip().splitlines()[-1:] or [""]


def load(out_base):
    """Per leg: the rows of the recording and the RAM summary {address: (least, greatest, mean)}."""
    legs, order = {}, []
    with open(out_base + ".csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["leg"] not in legs:
                legs[row["leg"]] = []
                order.append(row["leg"])
            legs[row["leg"]].append(row)
    ram = {}
    with open(out_base + ".ram.csv", newline="") as f:
        for row in csv.DictReader(f):
            ram.setdefault(row["leg"], {})[int(row["address"], 16)] = (int(row["least"]), int(row["greatest"]), float(row["mean"]))
    return order, legs, ram


def number(text):
    return float(text) if text else None


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def gaps(rows):
    """Where injection stops for at least a quarter of a second and where it starts again: "stop,resume" engine speeds."""
    found, still = [], 0
    for before, row in zip(rows, rows[1:]):
        if row["inj_opens"] == before["inj_opens"]:
            still += 1
            if still == 25:
                found.append(f"stop {row['rpm']}")
        else:
            if still >= 25:
                found.append(f"resume {row['rpm']}")
            still = 0
    return " ".join(found[:4])


def compare(base, other):
    """What differs, as short text per leg, and the RAM bytes that moved most."""
    order, base_legs, base_ram = base
    _, legs, ram = other
    notes, moved = [], {}
    for leg in order:
        if leg not in legs:
            notes.append(f"{leg}: not reached")
            continue
        a, b = base_legs[leg], legs[leg]
        parts = []
        for column, unit, least in (("inj1_us", "us", 15.0), ("ign_rise_deg", "deg", 0.4), ("ign_low_us", "us", 40.0), ("iacv_duty_pct", "%", 0.4)):
            before, after = mean(number(r[column]) for r in a), mean(number(r[column]) for r in b)
            if before is not None and after is not None and abs(after - before) >= least:
                parts.append(f"{column.split('_')[0]} {before:.0f}>{after:.0f}{unit}" if unit == "us" else f"{column.split('_')[0]} {before:.1f}>{after:.1f}{unit}")
        # Injections in the leg, and the engine speeds where they stop for a while and start again.
        opens = lambda rows: int(rows[-1]["inj_opens"]) - int(rows[0]["inj_opens"])
        if abs(opens(a) - opens(b)) > max(4, 0.03 * opens(a)):
            parts.append(f"injections {opens(a)}>{opens(b)}")
        if gaps(a) != gaps(b):
            parts.append(f"fuel stops,resumes at {gaps(a) or '-'}>{gaps(b) or '-'} rpm")
        resets = lambda rows: int(rows[-1]["breaks"]) - int(rows[0]["breaks"])
        if resets(a) != resets(b):
            parts.append(f"resets {resets(a)}>{resets(b)}")
        for (port, bit), name in PORT_BITS.items():
            share = lambda rows: mean((int(r[port], 16) >> bit) & 1 if r[port] else None for r in rows)
            before, after = share(a), share(b)
            if before is not None and after is not None and abs(after - before) >= 0.03:
                first = lambda rows: next((r["rpm"] for r in rows if r[port] and (int(r[port], 16) >> bit) & 1), "-")
                parts.append(f"{name} {before:.0%}>{after:.0%} (first high at {first(a)}>{first(b)} rpm)")
        if parts:
            notes.append(f"{leg}: " + ", ".join(parts))
        for address in range(RAM_FROM, RAM_TO):
            x, y = base_ram[leg].get(address), ram.get(leg, {}).get(address)
            if x and y and abs(x[2] - y[2]) >= 0.5:
                score = abs(x[2] - y[2])
                if score > moved.get(address, (0,))[0]:
                    moved[address] = (score, leg, x[2], y[2])
    top = sorted(moved.items(), key=lambda kv: -kv[1][0])
    return notes, top


def items_of(pack, extra):
    for p in pack["param"]:
        yield "param", p
    for kind, item in make_xdf.extras(extra):
        yield kind, item


if __name__ == "__main__":
    args, only, jobs, car = [], None, max(1, (os.cpu_count() or 4) - 2), []
    words = iter(sys.argv[1:])
    for word in words:
        if word == "--only":
            only = {int(a, 16) for a in next(words).split(",")}
        elif word == "--jobs":
            jobs = int(next(words))
        elif word == "--car":
            car.append(next(words))
        else:
            args.append(word)
    if len(args) < 4:
        sys.exit(__doc__)
    rom_path, drive, out_dir = args[0], args[1], args[2]
    pack, extra = make_xdf.load(args[3], args[4:])
    os.makedirs(out_dir, exist_ok=True)
    rom = bytearray(open(rom_path, "rb").read()[:0x8000])

    base_file = os.path.join(out_dir, "base")
    status, last = record(rom_path, drive, base_file, car)
    print(f"unchanged ROM: {last[0]}", flush=True)
    base = load(base_file)

    def one(job):
        kind, item = job
        patch = changes(kind, item, rom)
        if not patch:
            return item, kind, 0, None, None, "nothing to change"
        variant = bytearray(rom)
        for address, value in patch.items():
            variant[address] = value
        stem = os.path.join(out_dir, f'v{item["address"]:04X}-{kind}')
        with open(stem + ".bin", "wb") as f:
            f.write(with_checksum(variant))
        status, last = record(stem + ".bin", drive, stem, car)
        try:
            notes, top = compare(base, load(stem))
        finally:
            for ending in (".bin", ".csv", ".ram.csv"):
                if os.path.exists(stem + ending):
                    os.remove(stem + ending)
        return item, kind, len(patch), notes, top, "" if status == 0 else last[0]

    # A survey that was interrupted carries on: items already in effects.tsv are not run again.
    effects = os.path.join(out_dir, "effects.tsv")
    have = set()
    if os.path.exists(effects):
        with open(effects, encoding="utf-8") as f:
            have = {tuple(line.split("\t")[:2]) for line in f.read().splitlines()[1:]}
    todo = [(kind, item) for kind, item in items_of(pack, extra)
            if (only is None or item["address"] in only) and (f'{item["address"]:04X}', kind) not in have]
    with ThreadPoolExecutor(jobs) as pool, open(effects, "a", encoding="utf-8", newline="\n") as out:
        if not have:
            out.write("address\tkind\tname\tbytes changed\toutputs that changed\tRAM that moved (address: leg mean before>after)\tnote\n")
        for item, kind, count, notes, top, note in pool.map(one, todo):
            ram_text = "; ".join(f"{a:03X}: {leg} {x:.1f}>{y:.1f}" for a, (_, leg, x, y) in (top or [])[:60])
            more = f" (+{len(top) - 60} more)" if top and len(top) > 60 else ""
            line = f'{item["address"]:04X}\t{kind}\t{item["name"]}\t{count}\t{" | ".join(notes or [])}\t{ram_text}{more}\t{note}'
            out.write(line + "\n")
            out.flush()
            print(line[:230], flush=True)
