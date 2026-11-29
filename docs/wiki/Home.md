# Honda OBD1 ROM research

This wiki explains the research in this repository: two Honda OBD1 engine computer ROMs, read byte by byte, with TunerPro definitions (XDF files) that open them.

| ROM file | ROM number | Firmware type | Calibration area | Definition |
|---|---|---|---|---|
| `P28-230.bin` | 230 (in a P28 box) | P30 type | `0x6000` to `0x7649` | `obd1-p30.xdf` |
| `304stock.bin` | 304 | P28 type | `0x60E5` to `0x77A7` | `obd1-p28.xdf` |

Every byte of both calibration areas is shown in the definitions under a name, and so is every table the code keeps among its instructions. Each name was found by reading the disassembly of the ROM. The P30-type definition was then checked in an emulator (`hondaecu-cli`, a separate project) and in TunerPro itself. See [[Status-and-limits]] for how sure each part is.

## Two firmware types, and how to tell them apart

The **type is the program inside the ROM, not the part number on the box**. One part number can carry either program: the ROM studied here as the P30 type came from a P28 box. TunerPro does not recognise a ROM. Open a ROM with the wrong definition and TunerPro shows tables read from the wrong addresses, with no warning.

How the type is told: each maps file (`obd1-p30.maps.toml`, `obd1-p28.maps.toml`) holds a fingerprint. This is the code that finds the four main maps and their axes, and that turns engine speed and manifold pressure into the codes the axes are written in. A ROM holding those bytes reads its maps from the addresses in that file. A few of the fingerprint bytes, which you can look at with any hex editor:

| What the code does | P30 type | P28 type |
|---|---|---|
| Low-cam rpm code (64 steps per octave from 500 rpm) | at `0x07AA`: `47 98 C0 FF 44 98 07 00 60 00 53 62 08 6D` | at `0x07D3`: `47 98 C0 FF 44 98 07 00 46 98 53 07 60 00 53` |
| Low-cam rpm breakpoints | at `0x09DB`: `60 0A 70 C3 58 4B C4 36 4A 9E 12` | at `0x0A0C`: `60 14 70 C3 46 4B C4 38 4A 9E 12` |
| MAP code | at `0x083D`: `32 21 4F` | at `0x0861`: `32 F8 58` |

These bytes were checked on the two images in this repository: each image has its own type's bytes at its own type's addresses, and not the other type's.

The full fingerprint is longer (about 15 pieces of code in each maps file). A ROM matches a type only if all of them match. A ROM whose maps were moved or resized, or whose MAP sensor scaling was changed, does not match either type.

The maps files say which ROM numbers their fingerprint was checked on:

- P30 type: 202, 203, 205, 209, 215, 219, 224, 230 (P28), 231, 232, 233, 235, 237 and 240.
- P28 type: 243, 244, 245, 248, 249, 251, 259, 301, 303, 304, 305, 311, 314, 315, 317, 318, 321, 327 and 368.

The fingerprint covers the code of the main maps only. Every other item in the definitions was checked on the two images in this repository and nowhere else (see [[Status-and-limits]]).

## Where to start

- **To tune:** [[Using-the-definitions]] covers opening a ROM in TunerPro, which XDF to use, the checksum and the file size.
- **To look up a table:** [[P30-type-tables]] and [[P28-type-tables]] list every item, grouped by category, with address, shape, units, confidence and what it does.
- **To understand the numbers:** [[Encodings]] explains the temperature byte, the rpm codes, the MAP code, the crank period, the ratios, injector time and how often each part of the code runs.
- **What differs between the types:** [[Firmware-comparison]].
- **How the names were checked:** [[Emulator-method]].
- **The scripts in the repository:** [[Tools]].
- **What is still uncertain:** [[Status-and-limits]].

The full record of the work is `README.md` in the repository. These pages explain the same record for a first-time reader.
