"""Emulator checks of the patch (hondaecu-cli record, at idle priority).

usage: python emu.py <rom> <drive> <out.csv> [more record options]
Writes <out.csv> with RAM 2FCh, 2FDh, 243h and 0C3h logged; prints the record summary.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EMU = os.environ.get("HONDAECU_CLI") or os.path.join(
    HERE, "..", "..", "..", "hondaecu", "hondaecu-cli", "target", "release", "hondaecu-cli.exe")


def main():
    rom, drive, out = sys.argv[1:4]
    cmd = [EMU, "record", rom, out, "--drive", drive, "--ram", "2FC,2FD,243,C3,212-215"] + sys.argv[4:]
    done = subprocess.run(cmd, capture_output=True, text=True, creationflags=subprocess.IDLE_PRIORITY_CLASS)
    print((done.stdout + done.stderr).strip().splitlines()[-1])
    if done.returncode:
        sys.exit(done.returncode)


if __name__ == "__main__":
    main()
