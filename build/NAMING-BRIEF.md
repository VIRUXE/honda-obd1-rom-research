# Brief: name the calibration tables of the P28-230 ROM

You are given a list of tables in the data area of a stock Honda OBD1 ECU ROM (`P28-230.bin`, OKI MSM66207, firmware of the "P30 type"). Each one currently has a placeholder name such as "Curve 6480 by road speed" or "Data 6022 (4 bytes)". Work out from the ROM's own code, and from what two tuning programs know, what each table is, and give it a real name.

Your list is the file named in your task. Each line: address (hex), placeholder name, address of the first instruction that reads it.

## What to read

All paths are under `C:\dev\honda`.

- `tunerpro\build\survey-230.txt`: every table (`== ADDR len N shape`), its first bytes, and for each instruction that refers to it the 8 instructions before and after (`>` marks the reference). Start here.
- `hondaromeditor\roms\p28-230\build\base.asm`: the full disassembly listing (rasm66k/dasm662 format: `label: MNEMONIC operands ; ADDR dd-state BYTES`, with `; XXXX from YYYY` reference lines). Search it by address (` ; 2D39 `) to follow code further than the survey shows. `hondaromeditor\roms\p28-230\src\` has the same code split into one file per routine; file names carry Ghidra's routine names, most of them generic and some wrong, so do not read meaning into `dtc_diag_*`, `engine_subroutine_*`, `sys_config_routine_*`.
- `hondaromeditor\roms\p28-230\README.md`: what is already established about this ROM: encodings (crank period, rpm codes, MAP code), the map lookup routines, rev limiter, VTEC, EVAP purge, output port bits, option bytes, checksum. Read "Calibration layout" and "Feature findings".
- `tunerpro\build\wiki-p30.txt`: the pgmfi.org wiki's address map for this firmware (RAM variables, flags, port bits, option bytes). Its RAM names are the best key to the code. One known error: RAM `C3h` is battery voltage, not IACV.
- `hondaecu\hondaecu-cli\docs\P28_ARCHITECTURE.md`, `CPU_CORE.md`, `INJECTION.md`: an emulator's notes on the same ROM (interrupts, timers, injection, fault system: flags 98h..9Dh, tables 6C68h/6C99h).
- eCtune, a tuning program whose ROM descends from this firmware: `hondaecu\ectune-cobrartp\docs\ROM_ADDRESS_MAP.md` (365 named ROM fields with their roles), `hondaecu\ectune-cobrartp\source\eCtuneBin\Calibration.cs` (`ApplyExtendedRomLayoutV0065` gives the address of each field in eCtune's own ROM; conversion functions such as `ByteToTemperature`, `ByteToIgnitionDegrees` give scalings), and the listing of eCtune's ROM `hondaecu\ectune-cobrartp\original\disasm\base273.asm`. eCtune moved the RAM (most variables differ) and moved and added tables, so its addresses are NOT this ROM's. To use it: find the routine in `base273.asm` that reads a named eCtune field, and find the routine with the same structure in the P28-230 listing; the table read at the same point is the same table. `tunerpro\build\ectune-names.tsv` lists eCtune field addresses and names. `tunerpro\match_names.py` did this mechanically and matched only five (in `tunerpro\build\names-230.tsv`), so it takes reading.
- CROME, another tuning program, whose base ROM is this firmware type: `crome\v1.7.6\extracted\app\handlers\adv_tables.js` and `crome\v1.7.6\extracted\app\plugins\*.cpf`, `*.js` (scripts with ROM addresses and scalings; `rtP30` is this firmware type and its addresses apply directly where the calibration area was not moved), `crome\analysis\GOLD-VS-STOCK.md`, `crome\FEATURES.md`, and the decompiled editor under `crome\editor-analysis\` (see its README).

## Encodings already established (use these names)

- Coolant temperature `0C1h`, intake air temperature `0C0h`: sensor byte, FF = cold (-26 C), 00 = hot (141 C).
- Engine speed: crank period word `0ACh` (rpm = 1875000 / period); low-cam rpm code `236h`/`12Dh` (64 steps per octave from 500 rpm); linear rpm code `0AAh` (35.21 rpm per step).
- MAP code `0A7h`/`235h`/`12Ch` (kPa = code x 0.36105 + 11.43); raw MAP sample `0A3h`; barometric sample `0A4h`.
- Road speed `0B4h` (km/h). Battery voltage `0C3h`. Throttle `0B8h`..`0BEh`. Oxygen sensor `0C2h`.
- Lookup helpers: `VCAL 0` = 1-D interpolation over (breakpoint byte, value byte) pairs at X1 with the input in A; `VCAL 1` = the same over (byte, word) triplets. `CAL 5010` 2-D map lookup, `CAL 4fde` breakpoint search.
- Ignition angles: byte x 0.25 degrees (main maps also minus 6). Fuel correction factors are often byte / 64 or word / 32768.

## What to produce

Write one file, named in your task, UTF-8, one line per table of your list, tab-separated, no header:

`address (4 hex digits)` TAB `name` TAB `input` TAB `value` TAB `confidence` TAB `evidence`

- **name**: at most 60 characters, plain English, the way a tuning program would label it, e.g. "Idle Valve Duty vs Coolant Temperature", "Fuel Cut Resume Speed (A/C On)", "Fan Switch-On Coolant Temperature". No address in the name. Names must be unique within your list; add a qualifier ("(Automatic)", "(High Cam)", "2") when two tables do the same job under different conditions, and say in the evidence what selects each.
- **input**: for a curve, what the breakpoint bytes are (e.g. "coolant temperature", "engine speed (low-cam rpm code)", "road speed km/h", "battery voltage", "unknown"). For a non-curve, "-".
- **value**: what the stored values are and their scale if you can show it (e.g. "ignition retard, byte / 4 degrees", "crank period word, rpm = 1875000 / value", "timer ticks", "unknown units"). For a block of several different things, describe the layout byte by byte.
- **confidence**: `high` (the code shows both what feeds it and what the result drives), `medium` (one of the two is shown, the other inferred), `low` (best reading, weak evidence).
- **evidence**: one or two sentences with instruction addresses: what loads the input, where the result goes (which RAM byte, port bit or later computation), and any eCtune/CROME name that agrees.

Rules:

- Every table of your list gets a line. If you cannot tell what a table is, still name it by what the code does show (e.g. "Unidentified Limit vs Coolant Temperature (Idle Control)") with confidence `low`, and say in the evidence what is missing. Never invent a function the code does not support.
- A table inside the fault system, the serial link, cylinder sequencing or other firmware plumbing is named as that ("Fault Code Numbers", "Serial Frame Address List"), not as a tuning parameter.
- If the placeholder name's input ("by coolant temperature") is wrong, say so in the evidence.
- Do not change any file other than your output file. Do not start TunerPro or any GUI program. Do not use emoji. If you run a program, end only your own process by its id.
- Search with ripgrep (`rg`), never `grep -r`.

Finish by reporting, in a few lines: how many tables you named at each confidence level, and anything you found that contradicts the encodings above or the existing named items.
