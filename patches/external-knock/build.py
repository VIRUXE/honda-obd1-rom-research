"""Builds P28-230-external-knock.bin from P28-230.bin and external-knock.asm.

usage: python build.py [<curve>]   (run from this folder; rasm66k on PATH or in ../../../rasm66k)

<curve>, for emulator tests only: nine retard bytes, comma separated hex, for the breakpoints FFh
down to 00h; the image is then written as test-<curve>.bin instead.

Assembles with rasm66k, sets the checksum byte at 7FFFh so the image sums to zero, and refuses
the result if any byte outside the patch changed.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STOCK = os.path.join(HERE, "..", "..", "P28-230.bin")
OUT = os.path.join(HERE, "P28-230-external-knock.bin")
# What the patch may change: the two hooks, the calibration, the routines, the checksum.
ALLOWED = [(0x0F0A, 0x0F0D), (0x3D64, 0x3D67), (0x7A50, 0x7A62), (0x7A70, 0x7AA0), (0x7FFF, 0x7FFF)]
CURVE = 0x7A51


def rasm():
    found = shutil.which("rasm66k")
    if found:
        return found
    local = os.path.join(HERE, "..", "..", "..", "rasm66k", "target", "release", "rasm66k.exe")
    if os.path.exists(local):
        return local
    sys.exit("rasm66k not found: install it (cargo install --path rasm66k) or build it next to this repository")


def main():
    out = OUT
    retard = None
    if len(sys.argv) > 1:
        retard = [int(x, 16) for x in sys.argv[1].split(",")]
        if len(retard) != 9:
            sys.exit("the curve needs nine bytes")
        out = os.path.join(HERE, "test-" + sys.argv[1].replace(",", "-") + ".bin")
    subprocess.run([rasm(), "asm", "external-knock.asm", out, "--unrestricted-paths"], cwd=HERE, check=True)
    image = bytearray(open(out, "rb").read())
    if retard:
        for i, value in enumerate(retard):
            image[CURVE + 2 * i + 1] = value
    image[0x7FFF] = 0
    image[0x7FFF] = -sum(image) & 0xFF
    stock = open(STOCK, "rb").read()
    for address in range(len(stock)):
        if image[address] != stock[address] and not any(lo <= address <= hi for lo, hi in ALLOWED):
            sys.exit(f"byte {address:04X} changed outside the patch")
    open(out, "wb").write(image)
    print(f"{os.path.basename(out)}: checksum byte {image[0x7FFF]:02X}, sums to {sum(image) & 0xFF:02X}")


if __name__ == "__main__":
    main()
