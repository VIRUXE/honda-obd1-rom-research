"""Coverage helper for the P28 type (304 image): make a ROM variant, record a drive at idle priority, report which PCs ran.

usage: run.py <name> <drive> [--patch addr=hex[,hex...]]... [--from rom] [--set k=v]... [--ram a,b] [--reads lo-hi] --pc addr,addr...
Writes <name>.bin, <name>.csv, <name>-pc.csv, <name>-ram.csv in this folder, and <name>-reads.csv
(hondaecu-cli --table-reads over the range lo-hi) when --reads is given.
"""
import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
EMU = os.path.join(ROOT, "..", "hondaecu", "hondaecu-cli", "target", "release", "hondaecu-cli.exe")


def main():
    args = sys.argv[1:]
    name, drive = args[0], args[1]
    src = os.path.join(ROOT, "304stock.bin")
    patches, sets, ram, pcs, reads = [], [], None, [], None
    i = 2
    while i < len(args):
        a = args[i]
        if a == "--patch":
            patches.append(args[i + 1]); i += 2
        elif a == "--from":
            src = args[i + 1]; i += 2
        elif a == "--set":
            sets.append(args[i + 1]); i += 2
        elif a == "--ram":
            ram = args[i + 1]; i += 2
        elif a == "--reads":
            reads = args[i + 1]; i += 2
        elif a == "--pc":
            pcs = [p.upper().zfill(4) for p in args[i + 1].split(",")]; i += 2
        else:
            sys.exit("bad arg " + a)
    rom = bytearray(open(src, "rb").read()[:0x8000])
    for p in patches:
        addr, vals = p.split("=")
        addr = int(addr, 16)
        for k, v in enumerate(vals.split(",")):
            rom[addr + k] = int(v, 16)
    rom[0x7FFF] = (-sum(rom[:0x7FFF])) & 0xFF
    base = os.path.join(HERE, name)
    with open(base + ".bin", "wb") as f:
        f.write(rom)
    drive_path = drive if os.path.isabs(drive) else (os.path.join(HERE, drive) if os.path.exists(os.path.join(HERE, drive)) else os.path.join(ROOT, drive))
    cmd = [EMU, "record", base + ".bin", base + ".csv", "--drive", drive_path,
           "--pc-summary", base + "-pc.csv", "--ram-summary", base + "-ram.csv"]
    if ram:
        cmd += ["--ram", ram]
    if reads:
        cmd += ["--table-reads", base + "-reads.csv", "--table-range", reads]
    for s in sets:
        cmd += ["--set", s]
    done = subprocess.run(cmd, capture_output=True, text=True, creationflags=subprocess.IDLE_PRIORITY_CLASS)
    print((done.stdout + done.stderr).strip().splitlines()[-1:])
    seen = {}
    with open(base + "-pc.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["address"] in pcs:
                seen.setdefault(row["address"], []).append(f'{row["leg"]}={row["times"]}')
    for p in pcs:
        print(p, " ".join(seen.get(p, ["NOT RUN"])))


if __name__ == "__main__":
    main()
