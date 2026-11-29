# Using the definitions

## Which XDF for which ROM

| Definition | Opens | Made from |
|---|---|---|
| `obd1-p30.xdf` | ROMs of the P30 type, including the P28 with ROM number 230 (`P28-230.bin`) | `obd1-p30.maps.toml`, `obd1-p30.extra.toml`, `obd1-p30.auto.toml` (and the emulator notes `obd1-p30.emu.toml`) |
| `obd1-p28.xdf` | ROMs of the P28 type, such as ROM number 304 (`304stock.bin`) | `obd1-p28.maps.toml`, `obd1-p28.extra.toml`, `obd1-p28.auto.toml` |

Pick the definition by the **firmware type**, not by the part number on the box. [[Home]] explains how to tell the types apart. TunerPro gives no warning when the definition does not fit the ROM: it simply shows numbers from the wrong addresses.

Only the main fuel and ignition maps are known to sit at the same addresses on other ROMs of the same type, because that is what the fingerprint checks. Every other item was found and checked on `P28-230.bin` (P30 type) and `304stock.bin` (P28 type) only. On another ROM of the same type, check that a table looks sensible before you trust it.

## Opening a ROM in TunerPro

The definitions were made and checked with TunerPro Free 6.0 (build 535).

In TunerPro, load the definition (`obd1-p30.xdf` or `obd1-p28.xdf`), then open the ROM image. To start TunerPro with both already open:

```
TunerPro.exe -file obd1-p30.xdf -file P28-230.bin
```

The items are shown in a tree of categories, ordered with what is tuned most first: Fuel, Ignition, Limits, VTEC, Fuel Corrections, Ignition Corrections, Idle, Closed Loop, Outputs, Automatic Gearbox, Switches, Firmware and Options, Other Tables, Breakpoints, then Unmapped Data and Unused Bytes. Each item has a description in TunerPro. It says what the item does, how sure the name is ("Identified", "Probable" or "Uncertain"), and, in the P30-type definition, what changed in the emulator when the item was changed ("In the emulator, ...").

### The main maps

- **Fuel maps** are shown as the cell times the multiplier of its column, times 0.25. The multipliers are stored in the row after the last row of each map. They have a table of their own, "... Column Multipliers": change one and you change the whole column.
- **Ignition maps** are shown in degrees before top dead centre: cell x 0.25 - 6.
- **Rows** are engine speed and **columns** are manifold pressure in kPa (factory sensor). The low-cam rpm axis is not a straight line (see [[Encodings]]). So its breakpoint table, under "Breakpoints", shows the stored numbers 0 to 255, while the maps show the same steps in rpm. The MAP and high-cam rpm breakpoints are shown in kPa and rpm.

### Switches and values

- A **switch** is a byte that is `00` (off) or `FF` (on), shown as a tick box.
- A **curve** is a row of values with the breakpoints as column labels, read from the ROM.
- Items TunerPro shows "as stored" have no conversion yet. [[Encodings]] and the item's description say what the number means where it is known.

## The checksum

The whole ROM sums to zero: byte `0x7FFF` holds minus the sum of bytes `0x0000` to `0x7FFE`. Both definitions carry a checksum entry ("Whole ROM sums to zero") that TunerPro recalculates when it saves the bin. If the checksum is wrong, the ECU resets.

The first version of this entry was wrong. A save raised "Checksum Error ... The checksum store address is beyond the end of the bin" and left the checksum stale. TunerPro 6 has two sizes for a checksum: what is summed (`datasizebits`) and what is stored (`storesizebits`). The second defaults to 16 bits, and 16 bits does not fit at `0x7FFF`. The definitions now set both to 8 bits. A save is then silent, and the saved file sums to zero.

TunerPro's checksum handling was tested by saving from TunerPro. One bin was saved with the high-cam rev limit set to 6500 rpm. The emulator's `check` command passed it as fit to burn, with fuel stopping at 6520 rpm (stock: 7420).

## The bin file

TunerPro expects a bin of the size the definition gives: **32768 bytes** (`0x8000`). Some dumps have one byte too many. The 230 image of the project the listing came from is 32769 bytes, and its last byte is zero. In such a dump the tables are at the same addresses, and the checksum is still corrected in byte `0x7FFF`.

## Known display details

- TunerPro 6.0 rounds `ROUND(x;0)` towards zero below zero (-12.6 shows as -12), so the labels use `FLOOR(x+0.5)` instead.
- Whole-number labels without a set number of decimals are padded to two digits ("00", "01"). The label axes carry one decimal place to avoid this, and labels that are not in the ROM are text.

## What was checked in TunerPro

On the 230 image, with a separate TunerPro on a hidden desktop (see `tp_live.py` in [[Tools]]):

- **Display.** The low-cam fuel map matches the script's own reading (`make_xdf.py --read`) cell for cell, with both axes. So do the ignition map, the multipliers, a byte curve, a word curve, the VTEC grid, the rev limit, the temperature value and a switch.
- **Editing.** Typed values land on the expected bytes:

| Typed | Bytes written | Address |
|---|---|---|
| Rev limit 8000 rpm | `EA 00` | `0x637B` |
| 70 deg C (VTEC coolant temperature) | `34` | `0x11CA` |
| A switch on | `FF` | `0x6002` |
| A fuel cell, through its column multiplier | `80` | `0x7033` |
| A VTEC speed, through the rpm code | `D0` | `0x6435` |
| An idle speed word | `28 09` | `0x66F8` |

- Every kind of item the script writes (pairs, triplets, byte and word grids, 20-entry rows with rpm labels, label axes) was opened in both definitions and looked right.
