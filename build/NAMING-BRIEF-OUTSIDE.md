# Brief: name the tables that lie outside the calibration area

Two stock Honda OBD1 ECU ROMs (OKI MSM66207) were surveyed table by table inside their calibration areas, and every table there has a name. Both ROMs also hold tables among their instructions, outside that area: curves, option bytes and lists that later revisions of the firmware added next to patched code. Those have no names yet. Your task names the ones of one ROM, from that ROM's own code.

Read `C:\dev\honda\tunerpro\build\NAMING-BRIEF.md` first. It lists the sources (listing format, the wiki's RAM map, the emulator's notes, the two tuning programs' material), the encodings already established, and the rules. Everything there applies here, with these differences.

## The two ROMs

| | P30 type | P28 type |
|---|---|---|
| ROM image | `C:\dev\honda\tunerpro\P28-230.bin` | `C:\dev\honda\hondaecu\test-roms\hondabase\ecu-roms\304stock.bin` |
| Listing | `C:\dev\honda\hondaromeditor\roms\p28-230\build\base.asm` | `C:\dev\honda\tunerpro\build\304stock.asm` |
| Calibration area | `0x6000` to `0x7649` | `0x60E5` to `0x77A7` |
| Names already given | `C:\dev\honda\tunerpro\obd1-p30.names.tsv` | `C:\dev\honda\tunerpro\obd1-p28.names.tsv` |
| Hand-named items | `C:\dev\honda\tunerpro\obd1-p30.extra.toml` | `C:\dev\honda\tunerpro\obd1-p28.extra.toml` |

The RAM addresses of the P28 type are not those of the P30 type: most variables sit `0x18` higher (coolant temperature is `0D9h`, intake air `0D8h`, low-cam rpm code `238h`/`133h`, linear rpm code `0C2h`, MAP code `0BFh`/`237h`/`132h`, road speed `0CCh`, barometric reading `0BCh`, battery `0DBh`). `tunerpro\build\align-230-304.tsv` pairs the tables of the two ROMs, and the names files give, for a table of one ROM, the code addresses that read it; the same routine in the other ROM usually has the same shape, which is the quickest way to recognise it. Do not assume it: read the code of your ROM.

A helper prints listing code by address and by reference: `python "C:\Users\flavi\AppData\Local\Temp\claude\196d229568437fd0\47961ddc-d63c-494d-8c83-7ab79fc2ba94\scratchpad\lst.py" <230|304> show <lo> <hi>`, `... refs <table address>... [lines before] [lines after]`, `... find <regex> [before] [after]`. It only reads.

## Facts established since the first brief

- Lookup helpers of the P30 type: `VCAL 0` (0x4E62) interpolates over (breakpoint byte, value byte) pairs at X1, breakpoints falling from FFh, input in A; `VCAL 1` the same over (byte, word) triplets; `VCAL 2` (0x4E9C) is a two-point curve stored as breakpoint high, value, breakpoint low, value, with the input clamped between the two; `VCAL 3` the same with word values; `VCAL 7` negates. `CAL 4E4E` blends two values already in r7 (at the high point) and r6 (at the low point) between the breakpoints `[X1]` and `[X1+2]`. `CAL 50A5` multiplies A by r0 and divides by 128. `CAL 5079` reads a 20-entry table by map row with interpolation. The P28 type has the same helpers at other addresses (`CAL 5839` is its pair lookup).
- The barometric reading (`0A4h`, P28 type `0BCh`) is on the scale of the MAP code: the value the ROM uses without a sensor is F9h, 101.3 kPa.
- The battery reading is 10.4 counts per volt. The throttle bytes `0B9h`/`0BBh` (P28 type: find them) are the sensor's reading, 5 V = 256.
- Ignition corrections are summed at 0x0ECA to 0x0F14 (P30 type): `238h` to `23Dh` and `2FAh` are retards, `23Eh` an advance, `23Fh` to `242h` signed, `243h` the knock retard, `244h` the map value.
- The fuel factor byte applied at 0x1CFC (P30 type) is `152h` (the open-loop enrichment map's value) when flag `123h.4` is set and the coolant correction `153h` otherwise.
- Idle valve opening words are on the scale of the valve command `25Ch`, limited to 3FFFh.

## What to produce

One file, named in your task, UTF-8, one line per table, tab-separated, no header, eight fields:

`address` TAB `name` TAB `input` TAB `value` TAB `confidence` TAB `evidence` TAB `units` TAB `layout`

The first six are as in the first brief. The two new ones:

- **units**: how to show the table in engineering units, or empty when it should be shown as stored. `x=<kind>` for the breakpoints of a curve and `v=<kind>` for the values, separated by a space; either may be left out. Breakpoint kinds: `temp` (temperature sensor byte), `rpm-code` (low-cam rpm code), `rpm-linear` (linear rpm code), `map-code` (MAP code, kPa), `baro` (barometric reading, kPa), `kmh`, `volts` (battery), `tps-volts` (throttle sensor byte), `raw`. Value kinds, one byte: `ratio64` (byte / 64), `ratio128`, `ratio256`, `ratio16`, `degrees` (byte / 4), `ign-map` (byte x 0.25 - 6, the ignition maps' scale), `rpm-code`, `map-code`, `kpa-delta` (a difference of MAP codes), `kmh`, `temp`, `tps-volts`, `flag` (an option byte, a switch); two bytes: `ratio32768`, `ratio1024`, `percent32768` (word / 327.68), `ms` (word x 0.0032), `rpm-period` (1875000 / word), `valve` (idle valve opening word as percent of 3FFFh). Give a kind only when the code shows the scale.
- **layout**: how the bytes are laid out, so that the table can be shown: `pairs N` (N entries of breakpoint byte and value byte), `triplets N` (breakpoint byte and value word, low byte first), `bytes N` or `bytes RxC` (plain bytes, R rows of C), `words N` or `words RxC`, with the total length in bytes in parentheses, e.g. `pairs 7 (14)`. If a table holds several things, give one line per thing, each with its own address. If the address is not a table at all (a code address used as a number, a label inside an instruction), write `not a table` and say in the evidence what it is.

Rules, besides those of the first brief:

- The length of a table is not known in advance: these tables are not followed by a label. Work it out from the lookup (a pair curve ends at breakpoint 00h; a row table has as many entries as the map has rows; an option byte is one byte) and check it against the bytes of the ROM and against where the next instruction starts.
- Say in the evidence which condition (flag, option byte, strap) makes the code use the table, and what uses it in the other firmware type if you can see it (often a table inside the calibration area there).
- Do not change any file other than your output file. Do not start any GUI program. Do not use emoji. If you run a program, end only your own process by its id. Search with ripgrep (`rg`), never `grep -r`.

Finish by reporting, in a few lines: how many tables you named at each confidence level, and anything that contradicts the facts above or the names already given.
