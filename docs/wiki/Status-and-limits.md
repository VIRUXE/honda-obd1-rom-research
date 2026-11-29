# Status and limits

This page says what is done, how sure each part is, and what has not been checked. The state is that of 2026-11-29.

## What is done

**Every byte of both calibration areas is shown under a name.**

| | P30 type (230) | P28 type (304) |
|---|---|---|
| Calibration area | `0x6000` to `0x7649` | `0x60E5` to `0x77A7` |
| Items in the definition | 273 | 299 |
| Of which among the instructions, outside the calibration area | 17 | 11 |
| Lines in the names file | 186 | 226 |

`make_xdf.py` checks that no address of the calibration area is left out (`covered`). What is still shown as plain bytes is named too: code-side data (fault tables, injection phase tables, the data link's identification bytes), the whole 6-byte rev limit entries, and filler.

## How sure the names are

Each line of a names file is graded by how much of it rests on the code:

| Confidence | Means | P30 type | P28 type |
|---|---|---|---|
| High | identified from the code | 97 | 119 |
| Medium | part of the reading is inferred | 84 | 102 |
| Low | the evidence is weak | 5 | 5 |

These counts are of the names files. The hand-named items of the extra files (rev limits, VTEC, the main corrections, switches, the extra maps) are not in these counts. Each of them was read from the code. In TunerPro, each description says "Identified", "Probable" or "Uncertain". The reference pages ([[P30-type-tables]], [[P28-type-tables]]) show the grade of every entry.

### How the P28-type names were made

The P28 type's names came in two steps:

1. **Carried over from the P30 type.** Each table was paired with a table of the 230 ROM by code, order and bytes. A name was carried only over a sure pairing that no other sure pairing claimed: 145 names. In the current names file, 143 lines carry the remark "Carried from the table at ... of the P30 type". For these, the evidence text is that of the P30-type code, and the RAM addresses in it are that ROM's.
2. **Read from the 304's own code:** the other 81.

A carried name is only as good as its pairing. Some pairings have already been found wrong from the code and corrected:

- three sure pairings that pointed at one table;
- several doubtful ones (`0x600D`, `0x6050`, `0x6146`, `0x6013`);
- the "zero filler" that is really the second closed-loop set;
- the ignition temperature curves;
- the idle curves.

## What the emulator has and has not checked

**P30 type.** Every item was changed in turn over four drives, and ten set-ups were profiled ([[Emulator-method]]). The code never read the tables below in any of the ten set-ups, so their names rest on the code alone. The README counts 24 such tables. The emulator notes file has 27 entries with this sentence, because some entries are parts of one table, or filler.

| Address | Item (P30 type) | Confidence |
|---|---|---|
| `0x616A` | Open Loop Enrichment Knock Multiplier vs RPM (Low Cam) | High |
| `0x6176` | Open Loop Enrichment Knock Multiplier vs RPM (High Cam) | High |
| `0x640B` | EGR Valve Command vs RPM (Test Mode) | Medium |
| `0x6417` | EGR Command Scaling by Analog Input | Low |
| `0x641C` | EGR Map Switch-On Delay vs MAP | Medium |
| `0x6420` | EGR Map Switch-Off Delay vs MAP | Medium |
| `0x6548` | Torque Reduction Fuel Factor vs MAP | Medium |
| `0x6556` | Unused Bytes 6556 to 656D | Filler |
| `0x656E` | Torque Reduction Ignition Retard vs RPM (Flag 223h.4 Clear) | Medium |
| `0x659A` | Torque Reduction Ignition Retard vs RPM (Flag 223h.4 Set) | Medium |
| `0x65C6` | Torque Reduction Fuel Cut Cylinder Pattern | Medium |
| `0x65E1` | Torque Reduction Base Ignition vs RPM (High Cam) | Medium |
| `0x660D` | Torque Reduction Base Ignition vs RPM (Low Cam) | Medium |
| `0x67D2` | Alternator Load Speed Factor (No ELD, Idle Target Low) | High |
| `0x67DE` | Alternator Load Speed Factor (No ELD, Idle Target High) | High |
| `0x6820` | Idle Valve Alternator Load Addition (No ELD, Target Low) | High |
| `0x6832` | Idle Valve Alternator Load Addition (No ELD, Target High) | High |
| `0x6B07` | A/T Brake Stall Ignition Retard vs Throttle | High |
| `0x6B1F` | Substitute Coolant Temperature While Cranking | High |
| `0x6B34` | Knock Control Failsafe Retard (High Cam) | Hand-named |
| `0x6B48` | Knock Control Failsafe Retard (Low Cam) | Hand-named |
| `0x6B56` | (end of the low-cam knock failsafe table, start of the serial link list) | - |
| `0x6B5C` | Serial Link RAM Address List | High |
| `0x6C5C` | RAM Start-Up Values (1A9h to 1B4h) | High |
| `0x71D6` | Fuel Map (Low Cam, EGR On) | Hand-named |
| `0x73DE` | Ignition Map (Low Cam, EGR On) | Hand-named |
| `0x75DC` | EGR Valve Lift Target Map | Hand-named |

A table that is reached only through another table's address (an index added to a base) can look "never read" in the profiles even when it is read ([[Emulator-method]]).

Other tables were read only in some set-ups, for example only in test mode. Their emulator sentences on [[P30-type-tables]] say so.

**P28 type.** The P28 type runs in the emulator too. Its surveys were started on 2026-11-29, with the same drives and car settings as the P30 type's. They are still running and their results are not yet read. Until they are, the P28-type definition has no emulator notes, and nothing in it has been checked by running it.

## Items still shown as stored

Some items have no conversion yet, so TunerPro shows the stored number. About 27 per type have no physical unit at all: fault tables, bit masks, filler, identification bytes, the serial link's address list, RAM start-up values, the crank-position tables, and the whole six-byte rev limit entries. Most of the rest are steps per pass, delays counted in passes, gains and thresholds. They stay "per pass" until it is known which part of the code makes the pass and how often it runs ([[Encodings]], "Clocks").

- `docs/clocks-and-units.md` counted 86 such items in the P30 type and 89 in the P28 type.
- Since then, `[[units]]` entries of the extra files gave units to 43 P30-type and 40 P28-type items, from the code evidence and from clocks and a dwell measurement in the emulator: 45 and 51 are left, about 27 of each with no physical unit at all. `docs/clocks-and-units.md` lists every unit and where it came from.
- `unit_hints.py` gives a clock for each read of the P30-type items without a unit: 17 per firing, 27 background loop, 2 per crank tooth, 3 fixed timer, 19 not run in any profiled set-up, 14 unclear. The clock of the read is not always the clock of the use, so these are hints.

## Other limits

- **Other ROMs.** The fingerprint of the maps files covers the code of the main maps only. Every other address was found and checked on `P28-230.bin` and `304stock.bin` alone. Other ROMs of the same type may differ.
- **Leftover bytes.** One run of bytes in each type belongs to a named table but is not explained by the table's layout. It is shown as stored under "Unmapped Data": `0x6A08` to `0x6A19` (18 bytes, P30 type) and `0x6C9C` to `0x6C9D` (2 bytes, P28 type), both part of the table "Ignition Dwell Battery Voltage Factor".
- **Option bytes.** The pgmfi.org wiki names 12 of the P30 type's 28 option bytes. The rest are shown as bytes.
- **Code changes.** The pgmfi.org wiki lists some code changes (the checksum jump at `0x2855`, error removals). They are not in the definition.
- **Low-cam rpm breakpoints** are shown as stored (0 to 255), because their scale is not a straight line ([[Encodings]]).
- **The emulator's inputs.** Its MAP sensor is a 2.5 bar one, and the ROM's coolant value does not follow its 3-second "cold idle" stage. Clock rates come from its model of the processor's timing, not from a car.
- **Uncertain readings** are marked in the names files: for example the RAM byte `0B6h` used by the rev limit entries "looks like the road-speed pulse period (not proven here)".
