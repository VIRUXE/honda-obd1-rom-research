# Clocks and units

## The problem

Of the items in the definitions, 86 in the P30 type (230) and 89 in the P28 type (304) have neither a conversion nor a unit, so they show the stored values. About 27 in each have no physical unit to give: fault tables, bit masks, filler, identification bytes, the serial link's address list, RAM start-up values, the crank-position tables, and the whole six-byte rev limit entries. The other 60 or so per ROM are mostly steps per pass, delays counted in passes, gains and thresholds. Most of them are only "per pass" until it is known which part of the code makes the pass, and how often that part runs.

## The clocks, measured

`hondaecu-cli record --pc-summary` counts how many times each instruction ran in each leg of a drive. Dividing by the length of the leg gives a rate, and comparing the rates of legs at different engine speeds shows which clock the code runs on. In the warm drive of the P30 type (230), the 7,457 instructions that ran fall mostly into these groups (rates per second at 800, 2500, 3500 and 5400 rpm):

| Clock | Rate | Instructions |
|---|---|---|
| Background loop, run in the time left over | 109, 44, 37, 38 per second (every 9 ms at idle, 22 to 27 ms from 2500 rpm) | 1392 |
| Engine calculation, once per firing | 27, 83, 117, 91: 2 per revolution, 1 per revolution at 5400 rpm, when every other firing is skipped | 1280 |
| Crank teeth | 160, 500, 700, 1080: 12 per revolution | 115 |
| Fixed timer | 97.7 per second at every speed: every 10.24 ms | 94 |
| Fixed timer | 48.8 per second: every 20.48 ms | 90 |
| Fixed timer | 9.8 per second: every 102.4 ms | 56 |

Other groups are the same clocks with a condition that lets the code run in some legs only.

What this settles:

- A step or delay counted by the **engine calculation** is per firing (per 180 degrees of crank on these four-cylinder engines) up to about 5000 rpm. Above that it is per revolution. So a delay of N passes is N / (rpm / 30) seconds up to there, not a fixed time.
- A count kept by a **fixed timer** is a time: 10.24, 20.48 or 102.4 ms per step (measured over the whole warm drive: 7423 runs in 76 s for the 10.24 ms task).
- A count kept by the **background loop** has no fixed time. Its period depends on how much time the interrupts leave over, which grows with engine speed. The figures above come from the emulator's model of the processor's timing. They show the size of the period, but they are not a calibration.

## The countdown blocks

Both firmware types count down blocks of RAM bytes with one routine (P30 type `0x5204`, P28 type `0x5BC9`), each byte stopping at zero. Which blocks, and how often:

| Every | P30 type (230) | P28 type (304) |
|---|---|---|
| 10.24 ms | 19Fh-1A8h, 2DFh-2E9h, 37Fh (`0x26DA` to `0x26F2`) | 1D3h-1DAh, 2BFh-2CAh, 3F7h-3FAh (`0x2A02` to `0x2A1A`) |
| 102.4 ms | 18Eh-19Eh, 2B4h-2DEh (`0x35B9` to `0x35C8`) | 1DBh-1EDh, 2CBh-2F0h (`0x3CD9` to `0x3CE8`) |
| about 5.1 s | 188h-18Dh, 2AAh-2B3h (`0x36CE` to `0x36DD`) | 1CDh-1CEh, 2B5h-2BDh (`0x3DFA` to `0x3E09`) |

A table whose value is loaded into one of these bytes is a time. The P28 figures come from `build/emu/p28warm-pc.csv`, a profile of the 304 image over the warm drive.

## Units given so far

A `[[units]]` entry of an extra file gives an item a conversion and a unit by its name; a grid whose columns hold different things gets one conversion per column (TunerPro's per-column equations, checked on screen in the hidden TunerPro). With these, the items without a unit went from 86 to 45 in the P30 type and from 89 to 51 in the P28 type. About 27 in each have no unit to give. What was settled, and from what:

| Items | Unit | From |
|---|---|---|
| Idle ignition correction by speed error | degrees (word / 4) | the names file's evidence |
| Idle targets in the idle feedback limits and the automatic's in-gear idle valve addition | rpm (1875000 / crank period word) | the same scale as the idle speed targets |
| Gear detection thresholds | km/h per 1000 rpm | word = km/h x crank period / 256 |
| Barometric gain by MAP | 1 + byte / 512 (P30), (128 + byte) / 128 (P28) | each type's own code |
| After-start enrichment decay | factor per firing, word / 2097152 | `0x1540` to `0x154C` (P30), `0x1655` (P28): the low byte comes off the fraction byte under the factor |
| Idle feedback gains | valve counts per period count (word / 65536) | the names file's evidence |
| MAP prediction dead band, idle learning vacuum offset | kPa | differences on the MAP code's scale |
| EGR map switch delays | firings | counted down in the engine calculation |
| Idle drop catch window | ms (count x 10.24) | loaded into 2E0h (P30) or 2C2h (P28), in a 10.24 ms block |
| Idle valve after-start air decay | % of the valve range per firing | engine calculation |
| Tip-in fuel decay rate | factor, 1.00 when hot | the names file's evidence |
| Cylinder cut recovery fuel | ms of injector time (3.2 us per count) | the dead time table's scale |
| Torque reduction request thresholds | volts of the request input | an A/D channel, top eight bits of 5 V |
| Ignition dwell by rpm | crank degrees of coil charge at battery factor 1.00 (byte x 45/64) | measured: in every leg from 800 to 3500 rpm, on both types, the coil charged for table x battery factor x 45/4096 degrees to within 0.4%; 7% less at 5400 rpm |
| Ignition dwell battery factor | factor, 40h = 1.00 (about 14 V) | the same measurement: the low-battery leg (factor 92.6) lengthened the dwell in proportion |

| Speed errors and limits of the idle feedback, drop-catch and fuel-resume rates | µs of the time of one revolution (32 us per period count) | rpm = 1875000 / period word: the P30 type's period word 0ACh was 2343 at 800 rpm in the emulator, the P28 type's 0C4h the same |
| Idle feedback gains, drop-catch gain | % of the idle valve range per ms of period error | valve counts (3FFFh = 100 %) per period count |
| Injection timing position | crank degrees (30 per count) | 24 crank position counts over two revolutions |
| Fuel map column multipliers | x | a plain factor on every cell of the column |

| MAP rise and fall fuel gains (all six) | µs of injector time per kPa of MAP change over three firings (X x 1.6 / 0.36105) | gain x change / 2 is added to the pulse in counts of 3.2 us (P30 `0x1DB4` to `0x1DC6`, `0x1F0C`; P28 `0x1FEE` to `0x200A`); the change is capped at 8.7 kPa rising, 5.8 kPa falling |
| Throttle-closing fuel reduction | factor on the fuel (0100h = 1.00), by the throttle's fall in V per firing (10-bit counts, 5 / 1024 V) | P30 `0x136A`, `0x1D13` to `0x1D1C`; P28 `0x1454`, `0x1F5A` |
| Acceleration enrichment decay | ms of injector time; the last column in ms per firing | the enrichment level is added to the pulse unscaled (P30 `0x1384` to `0x13B7`) |
| Tip-in fuel decay rate (middle band) | ms per firing (4Bh x X / 256 counts of 3.2 us) | `0x13A4`; the table at `0x6257` (P28 `0x6364`) is stored to 1E6h, which this band uses |
| Tip-in fuel decay rate (lowest band) | factor on the final decay step | `0x1395`; `0x6269` (P28 `0x6376`) goes to 1E8h. This table was named "(Mid Band)" before, which was wrong; it is now "(Lowest Band)" and the other "(Middle Band)" |
| Fuel cut recovery decay step | ms per 4 firings | taken off the added fuel when a counter reloaded to 4 runs out (P30 `0x1E6F`, `0x1EAF`) |
| Long-term trim learning rates | fraction of the gap closed per learning step (X / 65536) | P30 `0x1C55` to `0x1C62` |
| Barometric fuel correction gain | % of fuel added, before the gain by MAP (X / 5.12) | P30 `0x1C9F` to `0x1CB6`, P28 `0x1EDA` to `0x1EF7` |
| Idle valve target and fault-check currents | V at the current-sense input (X x 5 / 65536) | compared with the sample x factor / 32768 (P30 `0x2875` to `0x2889`); the stock words are round volts. Amps need the sense resistor and amplifier gain of the board |
| Idle valve PWM on-time | µs (0.8 us counts, 2.048 ms period) | TCON1 = 4Fh (P30 `0x22B9`, P28 `0x25C4`) |
| EGR valve command (test mode) | V of lift above the closed position (top eight bits of 5 V) | compared with the lift at `0x2A36` (P28 `0x2EB9`) |
| Lock-up throttle open thresholds | V above the learned closed throttle (10-bit counts) | P30 `0x325B` to `0x326F` |
| Threshold grids (fan and alternator, lock-up switch points, idle control switches, shift-up indicator) | split into one item per kind of input: rpm, km/h, V, kPa, deg C | each pair is (release, set); P30 `0x4358` to `0x4394`, `0x3272` to `0x32A1`, `0x2AB1` to `0x2AD2`, `0x45F8` to `0x461A`; P28 shift-up `0x4F03` to `0x4F39` |
| P28: fast-cranking point | rpm (7324.22 / byte, the crank period's high byte) | 0C5h |
| P28: gear estimate ratio limits | km/h per 1000 rpm (30141.4 / word) | `0x3968` to `0x399D` |
| P28: lock-up slip duty addition | % duty (3FFh = 100 %), by throttle V | `0x3C65` to `0x3C7E` |
| P28: A/T torque reduction recovery step | ignition factor per 10.24 ms | added by the 10.24 ms task (`0x2C3F`) |

## Each item without a unit

`unit_hints.py` finds the instructions that name each such table's label in the listing and gives the clock each one runs on, using the profiles. It also lists the RAM used in the 12 instructions that follow, which shows what the value is compared with, added to or multiplied by. For the P30 type the result is `build/unit-hints-230.txt`, for the P28 type `build/unit-hints-304.txt`. At the start (P30 type):

| Clock of the read | Items |
|---|---|
| Per firing | 17 |
| Background loop | 27 |
| Per crank tooth | 2 |
| Fixed timer | 3 |
| Not run in any profiled configuration | 19 |
| Unclear (run in a few legs only) | 14 |

The clock of the read is not always the clock of the use. A table is often looked up in one place, its result kept in RAM, and that RAM counted down or applied somewhere else. That later use decides the unit, and the evidence column of the names files records it where it was traced by hand. The hints say where to look, not the answer.

```
python unit_hints.py obd1-p30.xdf build/230.asm drive-warm.txt build/emu/warm-pc.csv build/emu/egr-pc.csv \
  build/emu/knock-pc.csv build/emu/noeld-pc.csv build/emu/shift-pc.csv build/emu/testmode-pc.csv > build/unit-hints-230.txt
```

## What is left

Every item with a physical meaning now has a unit: 22 items in the P30 type and 23 in the P28 type are left without one, and all of them are fault tables, bit masks, filler, identification bytes, the serial link's address list, RAM start-up values, crank-position tables, whole rev-limit entries, or the low-cam rpm breakpoints.

The low-cam rpm breakpoints stay as stored codes on purpose. With the rpm equation in the hidden TunerPro 6.0, typing 3000 rpm stored A0h, an exact step, but typing 1100 rpm stored FFh (7938 rpm) while the cell went on showing 1100: TunerPro cannot turn that equation round, so a typed speed would be saved wrong.

Three scales need something outside the ROM: idle valve current in amps (the board's sense resistor and amplifier gain), EGR lift in mm (the lift sensor's curve), and throttle in percent of travel (the sensor's closed and open voltages). Two readings are medium confidence: that the electrical load reading 0F7h is an A/D byte, and that the fan row reads the coolant byte 0C1h.

## What is left to try

1. **Measure the unit directly.** Change one table by a known amount, record a drive, and measure the output that moves: dwell time in microseconds for the dwell table, injector microseconds per count for the fuel gains, idle valve duty for the idle tables, and the length of a decay for the decay steps. The existing surveys change each table by a quarter. A second, smaller change would show whether the response is linear and give units such as "microseconds per count".
2. **Trace reads in the emulator.** A `record` option that logs every read of an address range, with the instruction and the RAM the value is then stored to, would make the hand tracing of the uses mechanical.
3. **Sweep inputs.** A drive that ramps one input slowly (throttle, road speed, MAP or coolant) shows where a threshold acts. Comparing that point with the stored value calibrates the lock-up, drop-catch, EGR and gear thresholds.
