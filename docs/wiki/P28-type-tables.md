# P28 type tables

Every item of `obd1-p28.xdf`, one page per category as TunerPro groups them. The ROM studied is `304stock.bin (ROM number 304)`; its calibration area is `0x60E5` to `0x77A7`. These pages are made by `wiki_tables.py` from `obd1-p28.maps.toml`, `obd1-p28.extra.toml`, `obd1-p28.auto.toml` and `obd1-p28.names.tsv`, so they say what those files say and nothing more.

How to read an entry:

- **Address**: where the item starts in the ROM image. Words (two bytes) are stored low byte first.
- **Shape**: how the bytes are laid out. A curve is a list of entries, each a breakpoint byte followed by its value; the breakpoints fall from `FF` to `00`.
- **Units**: what TunerPro shows, and the equation from the stored number. See [[Encodings]].
- **Confidence**: High (identified from the code), Medium (part of the reading is inferred) or Low (the evidence is weak), from the names file. "Hand-named" items were each read from the code. "Carried from the P30 type" means the name was carried over from the paired table of the other ROM; see [[Status and limits|Status-and-limits]].
- **Code**: the trace in the code that the name rests on. Addresses with an `h` are RAM; four-digit addresses are instructions of the listing. For a carried name the trace is that of the P30-type code it was read from.
- No emulator notes yet: the P28-type surveys were started on 2026-11-29 and are not yet read. See [[Status and limits|Status-and-limits]].

303 items. Confidence: 117 High, 106 Medium, 59 Hand-named, 11 Main map of the maps file, 5 Low, 4 Filler, 1 Leftover bytes of a named table.

| Category | Items |
|---|---|
| [[Fuel|P28-Fuel]] | 10 |
| [[Ignition|P28-Ignition]] | 4 |
| [[Limits|P28-Limits]] | 25 |
| [[VTEC|P28-VTEC]] | 5 |
| [[Fuel Corrections|P28-Fuel-Corrections]] | 64 |
| [[Ignition Corrections|P28-Ignition-Corrections]] | 31 |
| [[Idle|P28-Idle]] | 61 |
| [[Closed Loop|P28-Closed-Loop]] | 11 |
| [[Outputs|P28-Outputs]] | 5 |
| [[Automatic Gearbox|P28-Automatic-Gearbox]] | 36 |
| [[Switches|P28-Switches]] | 6 |
| [[Firmware and Options|P28-Firmware-and-Options]] | 33 |
| [[Other Tables|P28-Other-Tables]] | 2 |
| [[Breakpoints|P28-Breakpoints]] | 5 |
| [[Unmapped Data|P28-Unmapped-Data]] | 1 |
| [[Unused Bytes|P28-Unused-Bytes]] | 4 |

The other type: [[P30 type tables|P30-type-tables]]. Back to [[Home]].
