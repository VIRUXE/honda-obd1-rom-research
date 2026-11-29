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
| Fixed timer | 98 per second at every speed: about every 10 ms | 94 |
| Fixed timer | 49 per second: every 20 ms | 90 |
| Fixed timer | 10 per second: every 100 ms | 56 |

Other groups are the same clocks with a condition that lets the code run in some legs only.

What this settles:

- A step or delay counted by the **engine calculation** is per firing (per 180 degrees of crank on these four-cylinder engines) up to about 5000 rpm. Above that it is per revolution. So a delay of N passes is N / (rpm / 30) seconds up to there, not a fixed time.
- A count kept by a **fixed timer** is a time: 10, 20 or 100 ms per step.
- A count kept by the **background loop** has no fixed time. Its period depends on how much time the interrupts leave over, which grows with engine speed. The figures above come from the emulator's model of the processor's timing. They show the size of the period, but they are not a calibration.

## Each item without a unit

`unit_hints.py` finds the instructions that name each such table's label in the listing and gives the clock each one runs on, using the profiles. It also lists the RAM used in the 12 instructions that follow, which shows what the value is compared with, added to or multiplied by. For the P30 type the result is `build/unit-hints-230.txt`:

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

## What is left to try

1. **Measure the unit directly.** Change one table by a known amount, record a drive, and measure the output that moves: dwell time in microseconds for the dwell table, injector microseconds per count for the fuel gains, idle valve duty for the idle tables, and the length of a decay for the decay steps. The existing surveys change each table by a quarter. A second, smaller change would show whether the response is linear and give units such as "microseconds per count".
2. **Trace reads in the emulator.** A `record` option that logs every read of an address range, with the instruction and the RAM the value is then stored to, would make the hand tracing of the uses mechanical.
3. **Sweep inputs.** A drive that ramps one input slowly (throttle, road speed, MAP or coolant) shows where a threshold acts. Comparing that point with the stored value calibrates the lock-up, drop-catch, EGR and gear thresholds.
