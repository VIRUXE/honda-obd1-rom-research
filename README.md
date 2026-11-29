# Honda OBD1 ROM research: P30 and P28 firmware types

Research on two Honda OBD1 engine computer ROMs: the P30-type program (ROM number 230, in a P28 box: `P28-230.bin`) and the P28-type program (ROM number 304: `304stock.bin`). Every byte of both calibration areas, and every table the code keeps among its instructions, was named by reading the code, cross-checked in an emulator, and written out as TunerPro definitions (XDF) that open these ROMs.

- `docs/firmware-comparison.md`: what each firmware type has that the other does not.
- `docs/clocks-and-units.md`: how often each part of the code runs, measured in the emulator, and what that means for the tables still shown as stored values.
- This file: the full record of how the definitions were made and checked.

The ROM images and the listings (`build/230.asm`, `build/304stock.asm`, made with `rasm66k dasm`) are here so the work can be repeated. The emulator is `hondaecu-cli` (a separate project; `emu_survey.py` finds it through `HONDAECU_CLI` or `../hondaecu/hondaecu-cli/target/release`). The main maps of each type (address, size, axes and scale of the fuel and ignition maps, and the code that identifies the type) are in `obd1-p30.maps.toml` and `obd1-p28.maps.toml`.

## The definitions

| File | For | Made from |
|---|---|---|
| `obd1-p28.xdf` | ROMs of the P28 type | `obd1-p28.maps.toml`, `obd1-p28.extra.toml`, `obd1-p28.auto.toml` |
| `obd1-p30.xdf` | ROMs of the P30 type, which include the P28 with ROM number 230 | `obd1-p30.maps.toml`, `obd1-p30.extra.toml`, `obd1-p30.auto.toml` |

The type is that of the program inside the ROM, not the part number: one part number can carry either program, so the type is told by the code, not by the label on the box. TunerPro does not recognise a ROM: with the wrong file of the two it shows tables read from the wrong addresses, without a warning.

## State

**Every byte of both calibration areas is shown under a name** (2026-11-29). P30 type (230 image): 274 items, 17 of them tables or switches among the instructions. P28 type (304 image): 300 items, 11 of them among the instructions. No placeholder name is left; what is still shown as plain bytes is code-side data (fault tables, injection phase tables, the data link's identification bytes), the whole 6-byte rev limit entries, and filler, all named.

How sure the names are: the names files give 97 high, 84 medium and 5 low for the P30 type, 119 high, 102 medium and 5 low for the P28 type; the hand-named items of the extra files were each read from the code. 24 P30 tables were never read by the code in any of the ten emulator set-ups (EGR, torque reduction, the "No ELD" variants and a few others), so their names rest on the code alone. The P28 type runs in the emulator too; its surveys were started on 2026-11-29 (`build/emu/survey-p28.sh`) and are not yet read. Most of its names were carried from the P30 type by pairing the tables, the rest read from its own code.

### Checked in TunerPro itself, 2026-11-28, and since

`tp_live.py` starts a second TunerPro on a Windows desktop that is never shown, with its own settings folder and copies of the definition and the bin, and drives it with window messages only (no real pointer or keys; the TunerPro the user has open is not touched). With it, on the 230 image:

- **Display is right.** The low-cam fuel map matches `--read` cell for cell with both axes; so do the ignition map, the multipliers, a byte curve, a word curve (16-bit, low byte first, step of 3), the VTEC grid, the rev limit, the temperature value and a switch.
- **Editing is right.** Typed values land on the expected bytes: rev limit 8000 rpm (`EA 00` at `0x637B`), 70 deg C through the temperature polynomial (`34` at `0x11CA`), a switch (`FF` at `0x6002`), a fuel cell through its column multiplier (`80` at `0x7033`), a VTEC speed through the stepped rpm code (`D0` at `0x6435`), an idle speed word (`28 09` at `0x66F8`).
- **The checksum definition was wrong and is fixed.** A save raised "Checksum Error ... The checksum store address is beyond the end of the bin" and left the checksum stale (the ECU resets on that). Cause: TunerPro 6 has two sizes, `datasizebits` (what is summed) and `storesizebits` (what is stored); the second defaults to 16 bits, which does not fit at `0x7FFF`. With `<storesizebits>0x8</storesizebits>` the save is silent and the file sums to zero. Found by disassembling `TPChecksumPlugin.dll` (the store check is address + size / 8 <= bin size).
- **`ROUND(x;0)` rounds towards zero below zero** in TunerPro 6.0 (-12.6 showed as -12): labels use `FLOOR(x+0.5)`. Whole-number labels without a `decimalpl` are padded to two digits ("00", "01"): label axes now carry `decimalpl` 1, and labels that are not in the ROM are text.
- TunerPro's own save of the definition (XDF > Save XDF on the copy) writes `version="1.80"` and keeps every element the script writes, which confirms the format.
- A bin saved from TunerPro with the high-cam rev limit set to 6500 runs in `hondaecu-cli check` as worth burning, with "fuel stops at 6520 rpm" (stock: 7420).
- Since then, every kind of item the script writes (pairs, triplets, byte and word grids, 20-entry row tables with RPM labels, label axes) was opened in both definitions and looked right.

### Checking names in the emulator

`hondaecu-cli` has a `record` command for this (committed in that repository: `src/record.rs`, `docs/RECORD.md`): it runs a drive and writes injector pulse widths, spark position, dwell, idle valve duty, board outputs and RAM, every 10 ms, and with `--pc-summary` which instructions ran. `emu_survey.py` changes one item of the definition at a time, records a drive and writes what differs from the unchanged ROM (`build/emu/<drive>/effects.tsv`; drives warm, cold, automatic gearbox and a second warm one). `emu_notes.py` turns those surveys and ten instruction profiles (normal, cold, automatic, EGR on, knock sensor on, no electrical load detector, shift-up indicator on, test mode) into one sentence per item, `obd1-p30.emu.toml`, with which the P30 definition's descriptions end ("In the emulator, ..."); `build/emu/notes-p30.sh` is the command. What it settled: dead time shifts every pulse by the same 147 us; the dwell table lengthens the coil's charge time and nothing else; cranking fuel changes only the cranking pulse; after-start fuel fades out over the first idle; the "secondary" maps change fuel at full load only, so they are the open-loop enrichment maps.

Two things this showed about the emulator's inputs: its MAP sensor is a 2.5 bar one, so the ROM takes `check`'s 98 kPa full throttle for 66 kPa on the stock scale; and the ROM's coolant value does not follow the 3 s "cold idle" stage, which therefore runs warm.

## What was read, and where

TunerPro Free 6.0 (build 535). Sources: its help file (`TunerProHelp.chm`, unpacked with `hh.exe -decompile`), two definitions saved by TunerPro (the `6E.xdf` it installs, and the Acura Legend and NSX definition of the corpus, `hondaecu/test-roms/hondabase/_from-archives/xdf-and-bin`), and the element names in `TunerPro.exe`.

- **The file** is XML: `XDFFORMAT`, an `XDFHEADER` with the size of the bin and the categories, then `XDFCHECKSUM`, `XDFTABLE` and other items. Both saved definitions carry `version="1.50"`; the script writes that form.
- **A table** has three `XDFAXIS`: `x` the columns, `y` the rows, `z` the cells. `EMBEDDEDDATA` gives the address, the cell width in bits and the row and column counts; cells are stored row by row unless stated. A category is assigned as its index plus one.
- **Axis labels** come from the bin with `<embedinfo type="1" />` and an address on the axis, or from `LABEL` elements.
- **Equations.** `MATH equation="..."` with `X` as the stored value. An equation with `col="n"` (counted from 1 in the file) replaces the table's equation for one column. A second variable can be the byte at an address: `<VAR id="Y" type="address" address="0x10A" />`, as `6E.xdf` does. The help lists the functions: `POW(x; y)`, `FLOOR`, `ROUND(x; places)`, the comparisons, `%`, and `INDEX()` for the number of the breakpoint on an axis and `COL()` for the column in a table, both from 0. Parameters are separated by semicolons.
- **Checksum.** `calculationmethod` 1 stores the negated sum: in all six Legend images tried, the word at `0x0000` is minus the sum of the words from `0x0002` to `0x3FFF`, the range and method the Acura definition gives. `dataend` is the last address summed. `6E.xdf` uses method 0, which the help calls "Sum (no carry)"; it was not checked on an image.

## How the maps files map

| In the maps file | In the XDF |
|---|---|
| Ignition map | cell x 0.25 - 6 |
| Fuel map with column multipliers | one equation per column, `X*Y*0.25`, with `Y` the multiplier byte of that column (the row after the last) |
| The multipliers | a table of their own per fuel map, one row, as stored |
| `bytes` axis | `(X+256*(X==0)*(INDEX()>0))*scale+bias`, rounded: a stored zero after the first breakpoint counts as 256, as in the firmware's search |
| `log-bytes` axis | `500*POW(2;FLOOR(b/64))*(1+(b%64)/64)` with `b` as above |
| Checksum, whole ROM sums to zero | negated sum of `0x0000` to `0x7FFE`, stored in `0x7FFF` |

Each stored axis also gets a table under "Breakpoints", so that it can be changed. The MAP and high-cam rpm breakpoints are in kPa and rpm. The low-cam rpm breakpoints are shown as stored, 0 to 255, because their scale is not a straight line and the help does not say that TunerPro can turn such an equation round to store a typed value; the maps show the same steps in rpm.

The script refuses a maps file that uses anything else (symbols, word cells, other axis encodings, a checksum byte that is not the last), so other firmware types have no XDF yet.

## Beyond the main maps

`obd1-p30.extra.toml` and `obd1-p28.extra.toml` add what the maps files do not describe. Sources used to find them: the notes of the disassembly project the 230 listing comes from (rev limiter, VTEC), and the advanced-tables script CROME ships (`crome/v1.7.6/extracted/app/handlers/adv_tables.js`), which gives addresses and scalings for its P30 base and some for its P28 base. The temperature scale is the 256-entry list of the eCtune source, which a polynomial of the byte fits to 0.04 degree.

What was checked on the images:

- **P30 type (230):** every address is the operand of an instruction that loads it (`MOV X1, #tbl_...` in the listing, `build/230.asm`), and the bytes have the expected shape: falling breakpoint bytes from `FF` to `00`, each followed by a value.
- **P28 type (304):** the same tables were found by their bytes (most are identical to the 230's) and each address is loaded by an instruction of the 304 listing (`rasm66k dasm`). The script's P28 addresses agree where it gives them (`0x6172`, `0x619F`, `0x62C7`, `0x68CB`, `0x68E0`, `0x6558`). Other ROMs of the P28 type were not checked: the maps file's fingerprint covers the code of the main maps only.

| | P30 type | P28 type | Stored as |
|---|---|---|---|
| Rev limit, low cam: resume, cut | `0x6375`, `0x637B` | `0x6495`, `0x649B` | crank period, low byte first: rpm = 1875000 / word |
| Rev limit, high cam: resume, cut | `0x6381`, `0x6387` | `0x64A1`, `0x64A7` | the same |
| VTEC switch points, two copies of 4 bytes | `0x6432` | `0x6542` | low-cam rpm codes: off, on (under load), off, on (any load) |
| VTEC load threshold, two copies of 7 pairs | `0x643A`, `0x6448` | `0x654A`, `0x6558` | rpm code, MAP code |
| Idle speed by coolant temperature: normal (used cold only), after start, 7 triplets | `0x66E5`, `0x66FA` | `0x68CB`, `0x68E0` | temperature byte, crank period |
| Intake air fuel correction, 7 triplets | `0x607A` | `0x6172` | temperature byte, word / 32768 |
| Coolant fuel corrections, 7 pairs each | 5 from `0x6034`, 14 bytes apart | 6 from `0x611E` | temperature byte, byte / 64 |
| After-start fuel | `0x60A7`, 7 triplets | `0x619F`, 8 | temperature byte, word / 1024 (CROME's scale) |
| Cranking fuel | `0x62FF`, 8 triplets | `0x641C`, 9 | temperature byte, word x 3.2 microseconds |
| Cylinder fuel trim, 4 bytes | `0x61BA` | `0x62C7` | byte / 128 (CROME's 2 - byte / 128 is backwards: the P28 code multiplies by it at `0x2280`) |
| Hot engine retard, high and light load, 6 pairs each | `0x6A63`, `0x6A57` | `0x6CE6`, `0x6CDA` | temperature byte, byte / 4 degrees |
| Cold engine advance, high and light load, 7 pairs each | `0x6A45`, `0x6A37` | `0x6CC8`, `0x6CBA` | the same |
| Their MAP blend points | `0x6A53` (high points, then low points) | `0x6CD6` (a hot row and a not-hot row of high, low) | MAP code |
| Part-load retard, 6 pairs, and its MAP fade points | `0x6A28`, `0x6A34` (3 bytes, the middle one unused) | `0x6CAC`, `0x6CB8` (2 bytes) | byte / 4 degrees, MAP code |
| Hot intake air retard, 5 pairs | `0x6A6F` | `0x6CF2` | byte / 4 degrees |

What selects each coolant fuel and ignition curve, and whether it advances or retards, was since read from the code of each type (ignition sum at `0x0ECA` to `0x0F14` in the P30 type; "hot" is a coolant byte under `23h`, about 86 deg C). The names CROME gives are quoted in the descriptions. The pair counts of the ignition curves were read from the bytes (the script says 6 for all).

A curve is one table row in the XDF: the breakpoint bytes are the column labels (`mmedmajorstridebits` 16 or 24 steps over the value), the values start one byte later with the same step, and words carry `mmedtypeflags="0x02"` (low byte first).

## Everything else

Each definition shows every byte of its ROM's data area: `0x6000` to `0x7649` in the P30 type, `0x60E5` to `0x77A7` in the P28 type (checked by `covered` in `make_xdf.py`: no address of the range is left out). What has no name above comes from three places.

**Named by hand**, at the end of the two `.extra.toml` files:

- **Switches** (tick boxes, a byte that is `00` or `FF`). The start-up code turns a run of bytes into flags: `LCB A, tbl; SLLB A; MB flag, C`, from `0x5560` in the P30 type and `0x5F45` in the P28 type. The names are those of the pgmfi.org wiki's P30 map (`https://www.hondabase.com/pgmfi/wiki/library/p30`, fetched with `curl`). For the P28 type each switch was matched to the P30 one that sets the same flag: `0x60E6` VTEC (`216h.4`), `0x60E7` knock (`227h.6`), `0x60E8` oxygen sensor heater (`216h.6`, set at `0x7B83`; while `0x60F3` is not zero the flag follows the strap flag `216h.0` instead), `0x60E9` barometric sensor (`227h.4`), `0x60EC` injector test (`217h.3`), `0x60F0` EGR (`216h.7`). The wiki names 12 of the P30 type's 28 option bytes; the rest are shown as bytes.
- **Two numbers inside instructions** of the 230 ROM, P30 definition only: the speed limit (`CMPB 0B4h, #imm` at `0x182E`, the number at `0x1831`, `FF` in this ROM) and the coolant temperature VTEC waits for (`CMPB 0C1h, #imm` at `0x11C7`, the number at `0x11CA`). The wiki gives both addresses for ROM 203 and the 230 image has the same instructions there. Other code changes the wiki lists (checksum jump at `0x2855`, error removals) are not in the definition.
- **More maps**, P30 definition only, in the form the maps files use: the 11-row alternatives of the low-cam fuel and ignition maps (`0x71D6`, `0x73DE`), the secondary maps (`0x744C`, `0x7514`) and their alternative (`0x75DC`), as stored. The P28 definition has the same tables (`0x71F4`, `0x726C`, `0x7474`, `0x74E2`, `0x7550`, `0x7618`, `0x76E0`) as maps with their axes, read from that type's code.

**Made by `survey_tables.py`**, the `.auto.toml` files: every `tbl_xxxx` label of the listing in the data area that the items above do not show in full, running to the next label.

- Bytes with the shape of a curve (breakpoints falling from `FF` to `00`, each followed by one or two bytes, or two to four such runs back to back) become a curve; everything else becomes a block of bytes, a row named by the address of its first byte. Values are shown as stored.
- Names, what the breakpoints and the values are, and the evidence come from a names file (`obd1-p30.names.tsv`, `obd1-p28.names.tsv`: address, name, breakpoints, values, high / medium / low, evidence). The description of each item carries all of it, with "Identified", "Probable" or "Uncertain" for how sure. The group an item is filed under (Idle, Fuel Corrections, Closed Loop, Ignition Corrections, Limits, Automatic Gearbox, Outputs, VTEC, Firmware and Options, Other Tables) is chosen from words of its name (`GROUPS` in the script).
- A table without a line in the names file keeps a placeholder ("Curve 6480 by road speed", "Data 6022 (4 bytes)") under "Unmapped Curves" or "Unmapped Data". For a curve the breakpoints are then guessed from the RAM byte loaded into A around the read; the `[inputs]` table of each extra file says which RAM byte is what.

### How the tables were named

**P30 type: all 184 named** (2026-11-28). The data area was split into six lists by the address of the code that first reads each table (`build/group-A.txt` to `group-F.txt`), and each list was worked through by reading that code: what is loaded into A before the lookup, where the result is stored, and what uses that RAM byte later. `build/NAMING-BRIEF.md` is the brief that was followed; `build/names-A.tsv` to `names-F.tsv` are the results, concatenated into `obd1-p30.names.tsv`. 95 are high, 84 medium and 5 low. Everything is from static reading of the listing; nothing was run. Sources besides the listing: the P28-230 source project's README, the pgmfi.org wiki map, the emulator's notes, the eCtune source and its ROM listing, the CROME scripts.

What that reading established beyond single names:

- The coolant fuel factor (RAM `153h`, built at `0x1C6F` and `0x5BC5`) blends two curves by MAP between the points in `0x602C`: `0x6034` and `0x6042` in open loop, `0x6050` and `0x605E` in closed loop. `0x606C` is not part of it: it multiplies the transient fuel. The hand-named items carry these names now.
- `0x66FA` is the idle target of the after-start phase, not "moving" as CROME labels it; `0x66E5` is used only cold, and the warm targets are immediates at `0x2B5C` to `0x2BAB` (810, 750, 700, 665 rpm).
- The curves by road speed at `0x6480` to `0x64F8`, with `0x645A`, are the automatic gearbox's lock-up clutch control.
- `0x65E1`, `0x660D`, `0x656E`, `0x65C6`, `0x6548` belong to a torque reduction request on an analog input (ignition retard and cylinder cut), switched off in this ROM by `FF` thresholds.
- The 11-row alternative maps (`0x71D6`, `0x73DE`) are selected by the EGR-flow flag `219h.6`; EGR is off in this ROM (`0x6009` = 00).
- Table boundaries the labels get wrong: `0x6B48` is 20 bytes and runs into the `0x6B56` label; `0x6B5C` to `0x6C5B` is the serial link's list of 128 RAM addresses; `0x6C5C` to `0x6C67` are timer reload bytes (read through `tbl_6ab3[DP]`, which is not a table); `0x6A99` is 20 bytes and a second 20-byte table starts at `0x6AAD`; `0x6D12` is 16 words followed by `FF` fill; several 4-byte tables are two-point curves stored as high breakpoint, value, low breakpoint, value. Each is now shown in its own layout (`[[shape]]` entries of the extra file).
- After `VCAL 1` the result is a word, so the byte mnemonics the listing shows after it are word operations.

eCtune's names could not be carried over mechanically: `match_names.py`, which looks for the same shape of code around a table read in two listings, found five (`build/names-230.tsv`), because eCtune moved the RAM and most tables. They were used as cross-checks where the code agreed (`0x69F6` dwell by battery voltage is byte for byte eCtune's, `0x69E6` its dwell by rpm, `0x6403` its gear ratios).

**P28 type: all 226 named** (2026-11-28), in two steps.

1. Carried over. `align_tables.py` pairs each table of the 230 ROM with one of the 304 ROM from three kinds of evidence: the code (`match_names.py`, with one-sided windows and one-byte immediates blanked), the order (the two lists of tables compared by length and shape) and the bytes (the closest table of the same shape, 85 % or more equal). A pairing counts as sure with a code score of 8 or more, with two kinds agreeing, or with 8 or more identical bytes. `carry_names.py` carries a name only over a sure pairing that no other sure pairing claims (`build/align-230-304.tsv`: 181 sure, 36 doubtful, 12 none; `build/names-carried-304.tsv`: 145 names).
2. Read from the 304's own code: the other 81 (`build/group-G.txt`, `group-H.txt`, brief `build/NAMING-BRIEF-304.md`, results `build/names-G.tsv`, `names-H.tsv`), reusing the P30 name where the table does the same job. `obd1-p28.names.tsv` is the carried names followed by these, with the "(Option 60xx)" part of four option-byte names removed because it is a P30 address. 119 high, 102 medium, 5 low.

What the second step found about the first: three sure pairings pointed at one table (`0x6182`, `0x631F` and `0x633B` all at `0x645B`, by identical bytes), which is why `carry_names.py` refuses a table claimed twice; the code gives `0x6182` to `0x628F`, `0x631F` to `0x643F` and `0x633B` to `0x645B`. Several doubtful pairings were wrong (`0x600D`, `0x6050`, `0x6146`, `0x6013`), as expected of them. The throttle-closing fuel reduction really starts at `0x6388`, not at the label `0x6394`; the definition shows its four entries as four items.

What differs in the P28 type:

- The lookup helpers are numbered differently: `CAL 5839` is the pair interpolation (the P30 type's `VCAL 0`), `VCAL 0` the triplet lookup, `VCAL 1` the two-point byte lookup, `VCAL 2` the two-point word lookup.
- RAM: the sensor bytes are 0x18 higher, the flags of the `1xxh` page 8 higher (`11Dh.4` is `125h.4`), the flags of the `2xxh` page did not move.
- Option bytes were reshuffled (`0x60EF` speed limiter always on, `0x60F8` cylinder trim enable, `0x6104` combines two P30 switches).
- The 11-row "alternative" maps are the maps used while EGR is flowing (flag `219h.6`, set at `0x0ABD` from the EGR state), and this type has a high-cam pair too. `0x76E0` is the EGR valve lift target map (20 x 10, stored as the EGR command `29Fh`) with axes of its own, `0x703C` (rpm) and `0x700A` (MAP). `0x7550` and `0x7618` are the P30 type's secondary maps. All seven are maps with axes in `obd1-p28.extra.toml` now, and the P30 definition's items were renamed to match ("EGR On", "EGR Valve Lift Target Map").
- `0x74F5` is not a table: the label comes from an immediate mask at `0x54B3`, and the bytes are rows of the map at `0x74E2`.
- Tables the P30 type keeps in its code area are in the data area here (MAP-rise gain curves, a tip-in retard pair, a second minimum-advance table); a table of shift lines and ratio limits estimates the gear for the automatic gearbox.

Layouts the P28 type has of its own: `0x61CF` and `0x61E7` are the first of two sets of closed-loop steps, the second set 30h bytes on (`0x61FF`, `0x6217`), chosen by flag `216h.0` (`0x1D57`); the minimum advance tables are 20-entry rows with a torque-reduction copy 14h on (`0x6D1C`/`0x6D30`, `0x6D44`/`0x6D58`; the last byte, `0x6D6B`, is also the base the start-up code adds RAM addresses to); the knock failsafe retard tables (`0x6DF0`, `0x6E04`) are 20 bytes, so the serial link's list starts at `0x6E18`; the tip-in retard curve's last byte (`0x6D9F`) is also the hold count of gear index 0.

### Outside the calibration area

Both ROMs keep some tables among the instructions, next to code a later firmware revision patched in. The labels of the listings outside the calibration area were read one by one (19 in each ROM). Not tables, though labelled: `0x5555` (a test pattern written to the stack pointer and the interrupt enable register at start-up), `0x57D6` (a number the road-speed code multiplies by), `0x5E20` and `0x5E59` (instruction addresses used as numbers), and in the P28 type `0x6000` as well. The rest are in the extra files, each description saying that it lies among the instructions of that one ROM:

- **P30 type (230):** almost all are tables the P28 type keeps in its calibration area, many with the same bytes, which named them: torque reduction request thresholds `0x584D` (P28 `0x66EA`), the stage-2 torque reduction retard pair `0x5869`/`0x5895` (`0x675E`), the tip-in hold counts `0x5B2E` and throttle factor `0x5B34` (`0x6D9F`, `0x6DA5`), the MAP-rise fuel gains above 2000 rpm `0x5B80`/`0x5B8E` (`0x6400`, `0x640E`), the settled high-load coolant correction `0x5C1D` (`0x6164`), the idle feedback error limits `0x5D4C`, `0x5D68`, `0x5D8F` (`0x692D`, `0x6949`, `0x6965`), the idle valve air addition by intake air `0x5DFC` (`0x69A5`), the alternator load coolant factor `0x5E3E` (`0x6AB0`), and the low-cam minimum advance pair `0x58E6`/`0x58FA` (`0x6D44`, `0x6D58`). Two switches: `0x7A4D` speed limiter always on (P28 `0x60EF`; on, but the limit in the code is `FF`) and `0x5EEE`, a bit of the specification byte the data link reports.
- **P28 type (304):** the mid-load coolant fuel curves `0x78BD` (open loop) and `0x78CB` (closed loop) and their blend points `0x78B1` (high, mid and low MAP, for open and closed loop, automatic and manual): this type blends three coolant curves where the P30 type blends two. Also the fast-cranking fuel factor `0x791F` and its crank-speed point `0x7923`, the cranking multiplier on the coolant correction `0x7DE3`, the manual gearbox's dashpot factor by gear `0x794D`, an idle valve addition by coolant `0x7E11` (all zero), an automatic-gearbox advance by throttle `0x7CB9` with its switch `0x7CB8` (off), and a test-mode switch `0x7E02` for the flag that makes the high-cam ignition map apply at all speeds.

Listings: `build/230.asm` for the 230, and `build/304stock.asm` for the 304 (`rasm66k dasm`).

## The ROM file

TunerPro expects a bin of the size the definition gives, 32768 bytes. Dumps with a byte too many exist (the 230 image of the source project is 32769 bytes, the last one zero); the tables are at the same addresses, and the checksum is still corrected in byte `0x7FFF`.

## How to repeat this

`build.sh` remakes both definitions and `build/emu/notes-p30.sh` the emulator notes; the steps they and the one-off scripts run:

```
rasm66k dasm 304stock.bin build/304stock.asm
python survey_tables.py P28-230.bin build/230.asm 6000 764A --toml obd1-p30.auto.toml obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.names.tsv
python align_tables.py P28-230.bin build/230.asm 6000 764A 304stock.bin build/304stock.asm 60E5 77A8 > build/align-230-304.tsv
python carry_names.py obd1-p30.names.tsv build/align-230-304.tsv > build/names-carried-304.tsv   # obd1-p28.names.tsv = this + build/names-G.tsv + build/names-H.tsv
python survey_tables.py 304stock.bin build/304stock.asm 60E5 77A8 --toml obd1-p28.auto.toml obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.names.tsv
python make_xdf.py obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.auto.toml obd1-p28.xdf
python make_xdf.py obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml obd1-p30.xdf
python make_xdf.py obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml --read P28-230.bin
python survey_tables.py P28-230.bin build/230.asm 6000 764A 8
```

The last line prints each table with the code around every read of it (kept as `build/survey-230.txt` and `build/survey-304.txt`). To open the result: start TunerPro with `-file obd1-p30.xdf -file P28-230.bin`.
