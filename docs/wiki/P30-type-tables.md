# P30 type tables

Every item of `obd1-p30.xdf`, one page per category as TunerPro groups them. The ROM studied is `P28-230.bin (ROM number 230)`; its calibration area is `0x6000` to `0x7649`. These pages are made by `wiki_tables.py` from `obd1-p30.maps.toml`, `obd1-p30.extra.toml`, `obd1-p30.auto.toml` and `obd1-p30.names.tsv`, with the emulator notes of `obd1-p30.emu.toml`, so they say what those files say and nothing more.

How to read an entry:

- **Address**: where the item starts in the ROM image. Words (two bytes) are stored low byte first.
- **Shape**: how the bytes are laid out. A curve is a list of entries, each a breakpoint byte followed by its value; the breakpoints fall from `FF` to `00`.
- **Units**: what TunerPro shows, and the equation from the stored number. See [[Encodings]].
- **Confidence**: High (identified from the code), Medium (part of the reading is inferred) or Low (the evidence is weak), from the names file. "Hand-named" items were each read from the code. "Carried from the P30 type" means the name was carried over from the paired table of the other ROM; see [[Status and limits|Status-and-limits]].
- **Code**: the trace in the code that the name rests on. Addresses with an `h` are RAM; four-digit addresses are instructions of the listing.
- **In the emulator**: what changed when the item was changed in the emulator survey, or that the code never read it. See [[Emulator method|Emulator-method]].

284 items. Confidence: 106 High, 93 Medium, 65 Hand-named, 9 Main map of the maps file, 5 Low, 5 Filler, 1 Leftover bytes of a named table.

| Category | Items |
|---|---|
| [[Fuel|P30-Fuel]] | 8 |
| [[Ignition|P30-Ignition]] | 3 |
| [[Limits|P30-Limits]] | 24 |
| [[VTEC|P30-VTEC]] | 5 |
| [[Fuel Corrections|P30-Fuel-Corrections]] | 61 |
| [[Ignition Corrections|P30-Ignition-Corrections]] | 30 |
| [[Idle|P30-Idle]] | 58 |
| [[Closed Loop|P30-Closed-Loop]] | 8 |
| [[Outputs|P30-Outputs]] | 8 |
| [[Automatic Gearbox|P30-Automatic-Gearbox]] | 26 |
| [[Switches|P30-Switches]] | 10 |
| [[Firmware and Options|P30-Firmware-and-Options]] | 32 |
| [[Other Tables|P30-Other-Tables]] | 2 |
| [[Breakpoints|P30-Breakpoints]] | 3 |
| [[Unmapped Data|P30-Unmapped-Data]] | 1 |
| [[Unused Bytes|P30-Unused-Bytes]] | 5 |

The other type: [[P28 type tables|P28-type-tables]]. Back to [[Home]].
