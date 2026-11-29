# Emulator method

Reading the code gives each table a name. The emulator checks the name: change the table, run the ROM over a drive, and see what moves. This page explains how that was done with `hondaecu-cli`, a separate project that emulates these engine computers.

## The tool

`hondaecu-cli` has a `record` command for this. It is described in that project's `docs/RECORD.md` and written in `src/record.rs`. It runs the ROM over a drive and writes, every 10 ms:

- injector pulse widths,
- spark position and dwell,
- idle valve duty,
- the board's outputs,
- RAM.

With `--pc-summary` it also writes which instructions ran, and how many times in each leg of the drive.

The scripts find `hondaecu-cli` through the `HONDAECU_CLI` environment variable, or in `../hondaecu/hondaecu-cli/target/release`.

## The drives

A drive file lists legs: a name, a length in seconds, and what the car is doing (rpm, MAP, throttle, road speed, coolant and intake air temperature, gear, brake, A/C, oxygen sensor, battery voltage). The repository has four:

| File | What it drives |
|---|---|
| `drive-warm.txt` | A warm car from the key to a full-throttle pull and back: cranking, after start, idle (with and without A/C), cruise (also lean and rich), tip in, load, full throttle 2000 to 8800 rpm, lift off, idle, low battery, hot air. |
| `drive-cold.txt` | A cold start at -10 deg C coolant, a short drive and a pull while still cold, then two warmer idles. |
| `drive-auto.txt` | A warm car with an automatic gearbox: idle in neutral and in gear, cruising where the lock-up clutch works, a kick-down, a coast to a stop and a stall test. |
| `drive-warm2.txt` | The warm drive again with what it lacked: a coast down to idle speed with the throttle shut (fuel cut and its return), braking, and a long steady load. |

MAP in the drive files is on the emulator's own scale. The emulator's sensor is a 2.5 bar one: 38 reads as about 30 kPa on the factory sensor, 63 as 45, 120 as 80, and 149 as 98. For the same reason, the ROM takes the `check` command's 98 kPa full throttle for 66 kPa on the factory scale.

## The survey: one item at a time

`emu_survey.py` goes through every item of the definition: the maps of the maps file and the items of the extra files. For each item it:

1. makes a copy of the ROM with that item's stored values changed, and corrects the checksum;
2. records the drive with `hondaecu-cli record`;
3. compares the recording, leg by leg, with that of the unchanged ROM: injector pulse width, number of injections, spark position, dwell, idle valve duty, the board's output pins, and every RAM byte;
4. writes one line to `<out dir>/effects.tsv`. The recordings are deleted as they are compared.

How an item is changed:

| Item | Change |
|---|---|
| Curve, grid or map | values raised by a quarter (at least 2, held within the byte or word) |
| Single value | the same |
| Switch | turned the other way |
| Block of bytes | every byte raised by 2 |
| Breakpoints | left alone |

For the P30 type, the survey was run over the four drives. The results are in `build/emu/warm/`, `cold/`, `auto/` and `warm2/`.

## The profiles: which code ran

Ten instruction profiles were recorded with `--pc-summary`. They show which tables the code reads at all in each set-up:

- normal (two warm drives),
- the cold drive,
- the automatic gearbox (two drives),
- EGR switched on,
- the knock sensor switched on,
- no electrical load detector,
- the shift-up indicator switched on,
- test mode.

The folder `build/emu` also holds ROM copies named `opt-egr.bin`, `opt-knock.bin`, `opt-shift.bin` and `opt-test.bin`. By their names they are the ROM with those options on, but the written record does not describe them.

`emu_coverage.py` lists, for every table, the legs in which an instruction that refers to it ran. An instruction that refers to a table and ran is strong evidence that the table was read then. A table reached only through another table's address (an index added to a base) shows as "never read" there, even if it is read.

## From results to descriptions

- `emu_digest.py` gives one short line per item from the effects files. It leaves out two kinds of change that turn up for almost any change to the ROM:
  - RAM bytes that moved for more than one item in eight (the ROM's running checksum, timers read at the end of a slice);
  - output changes that are word for word the same for more than one item in sixteen of a drive. These come from a leg where the engine sits on an edge, such as the speed at which fuel comes back on a lift-off: any change that shifts the program's timing by a few instructions moves it by one step.
- `emu_notes.py` turns the four surveys and the ten profiles into one sentence per item and writes `obd1-p30.emu.toml`. The sentence says which outputs changed and where. If the code read the item's table only in some of the set-ups, or in none, the sentence says that too. The command that makes it is `build/emu/notes-p30.sh`.
- `make_xdf.py` adds the sentence to the end of the item's description ("In the emulator, ..."). The [[P30-type-tables]] page shows it as "In the emulator".

## What it settled

- The injector dead time shifts every pulse by the same 147 microseconds.
- The dwell table lengthens the coil's charge time and nothing else.
- Cranking fuel changes only the cranking pulse.
- After-start fuel fades out over the first idle.
- The "secondary" maps change fuel at full load only, so they are the open-loop enrichment maps.

Two things it showed about the emulator's inputs:

- its MAP sensor is a 2.5 bar one (see above);
- the ROM's coolant value does not follow the 3-second "cold idle" stage, so that stage runs warm.

## Measuring the clocks

The same profiles measure how often each part of the code runs. Dividing an instruction's count by the leg's length gives a rate. Comparing the rates at different engine speeds tells per-firing code from fixed timers and the background loop. The results are on [[Encodings]], under "Clocks". `unit_hints.py` uses them to suggest a unit for each item that has none.

## What was not run

- 24 P30 tables were never read by the code in any of the ten set-ups (EGR, torque reduction, the "No ELD" variants and a few others). Their names rest on the code alone. [[Status-and-limits]] lists them.
- The P28 type runs in the emulator too. Its surveys, with the same drives and car settings as the P30 type's, were started on 2026-11-29 and are not yet read. The P28-type definition has no emulator notes yet.

## What is left to try

The repository's `docs/clocks-and-units.md` lists three next steps:

1. **Measure units directly.** Change a table by a known amount and measure the output that moves (dwell in microseconds, injector microseconds per count, idle valve duty, the length of a decay). A second, smaller change would show whether the response is linear.
2. **Trace reads in the emulator.** A `record` option that logs every read of an address range, with the instruction and the RAM the value is then stored to, would make the hand tracing of uses mechanical.
3. **Sweep inputs.** A drive that ramps one input slowly shows where a threshold acts. Comparing that point with the stored value calibrates the lock-up, drop-catch, EGR and gear thresholds.
