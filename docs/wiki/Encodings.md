# Encodings

The engine computer rarely stores a number in engineering units. It stores a code that its own lookups work with. This page lists the codes used in the two ROMs and how the definitions turn them into units. The formulas are those of `make_xdf.py` (its `VALUES` and `BREAKPOINTS` lists), with the code addresses that prove them.

General rules:

- **Words** (two bytes) are stored low byte first, as the processor reads them.
- **Curves** are lists of entries. Each entry is a breakpoint byte followed by its value, a byte or a word. The breakpoints fall from `FF` to `00`. A stored `00` after the first breakpoint counts as 256, as in the firmware's search.
- RAM addresses are written with an `h` (`0C1h`). ROM addresses are written `0x....`.

## Temperature byte

Coolant and intake air temperature are one byte each. The byte **falls as the temperature rises**. The definitions turn it into degrees Celsius with a polynomial of byte / 100:

```
t = ((((((2.5474417*u - 23.508627)*u + 91.6174199)*u - 200.752967)*u + 262.461268)*u - 229.269735)*u + 140.961092,  u = byte / 100
```

This polynomial fits the 256-entry temperature list that tuning programs for these engine computers use to within 0.04 degree. Some values it gives:

| Byte | deg C | Byte | deg C | Byte | deg C |
|---|---|---|---|---|---|
| `10` | 110.2 | `40` | 62.1 | `A0` | 20.4 |
| `18` | 98.6 | `50` | 53.2 | `B0` | 13.8 |
| `20` | 88.8 | `60` | 45.8 | `C0` | 6.7 |
| `23` | 85.5 | `70` | 39.1 | `D0` | -1.1 |
| `28` | 80.5 | `80` | 32.9 | `E0` | -9.4 |
| `30` | 73.5 | `90` | 26.7 | `F0` | -18.2 |
| `34` | 70.3 | | | | |

Two checks: typing 70 deg C for the VTEC coolant temperature in TunerPro wrote `34` at `0x11CA`. The ignition code of the P30 type counts a coolant byte under `23h` as "hot", which is about 86 deg C (ignition sum at `0x0ECA` to `0x0F14`).

RAM: coolant `0C1h` and intake air `0C0h` in the P30 type, `0D9h` and `0D8h` in the P28 type.

## Low-cam rpm code

Most tables by engine speed use this code. It doubles every 64 steps from 500 rpm and is linear in between:

```
rpm = 500 x 2^floor(code / 64) x (1 + (code mod 64) / 64)
```

| Code | `00` (0) | `20` (32) | `40` (64) | `60` (96) | `80` (128) | `A0` (160) | `C0` (192) | `E0` (224) | `FF` (255) |
|---|---|---|---|---|---|---|---|---|---|
| rpm | 500 | 750 | 1000 | 1500 | 2000 | 3000 | 4000 | 6000 | 7937.5 |

The code is built from the crank period at `0x07B5` to `0x07C8` (P30 type). The period is compared in turn with five words at `0x6D08` ("RPM Code Octave Crank Period Thresholds"): `0753h` (1000 rpm), `03A9h` (2000), `01D4h` (4000), `00EAh` (8000) and a `0000h` end mark. Each step adds 40h to the code. The result goes to `12Dh` and `236h`. In the P28 type the code used before table lookups is in `238h`.

The low-cam rpm axis of the main maps is stored in this code. That is why its breakpoint table shows 0 to 255 and not rpm: the scale is not a straight line, and TunerPro's help does not say that it can turn such an equation round to store a typed value.

## Linear rpm code

The high-cam rpm axis and some tables use a straight-line code: 53248 / crank period (the fingerprint code at `0x0808` in the P30 type, `0x0830` in the P28 type). Since rpm = 1875000 / period:

```
rpm = code x 35.2126     (1875000 / 53248)
```

RAM: `0AAh` in the P30 type, `0C2h` in the P28 type.

## Crank period

A word, the time between crank events in timer counts. It is stored low byte first.

```
rpm = 1875000 / word
```

The rev limits are stored this way. For example, typing 8000 rpm for "Rev Limit Cut (Low Cam)" wrote `EA 00` at `0x637B`, the word `00EAh` = 234, which is 8013 rpm. Because the value is a period, the steps get coarse at high speed. The idle targets by coolant temperature (`0x66E5`, `0x66FA` in the P30 type) are crank periods too. The idle feedback tables work in crank period error counts.

A rev limit entry is 6 bytes: three words. Word 0 is a threshold on word `0B6h`, word 2 is the crank period, and word 4 is a slope that raises the period per unit of `0B6h` above the threshold (code at `0x3F51` to `0x3FA2` and `0x511D` in the P30 type; the names file says `0B6h` looks like the road-speed pulse period, not proven). The definitions show the whole entry as bytes, and the period word on its own in rpm.

## MAP code

Manifold pressure is one byte:

```
code = 2 x (sample - 24)            (fingerprint code at 0x4F21 in the P30 type, 0x58F8 in the P28 type)
kPa  = code x 0.36105 + 11.43       (factory sensor)
```

- A difference of two MAP codes is code x 0.36105 kPa.
- The barometric sensor reading is on the same scale. The value the ROM uses when it has no reading is `F9h`, 101.3 kPa.
- RAM: `0A7h`, `12Ch`, `235h` in the P30 type; `0BFh`, `237h` in the P28 type.

The emulator's MAP sensor is a 2.5 bar one. So the ROM reads the emulator's 98 kPa full throttle as 66 kPa on the factory scale. See [[Emulator-method]].

## Other sensors

| Input | Shown as | Formula |
|---|---|---|
| Battery voltage | V | byte / 10.4 (from the breakpoints `54h`, `69h`, `7Eh`, `93h`, `A7h` of the tables that use it: 8, 10, 12, 14 and 16 V) |
| Throttle position | V | byte x 5 / 256 (the converter's top eight bits, 5 V full scale) |
| Road speed | km/h | byte as stored |

## Ignition

| Kind | Formula |
|---|---|
| Ignition maps (and bytes on their scale) | degrees before top dead centre = byte x 0.25 - 6 |
| Ignition corrections (advance, retard) | degrees = byte / 4 |
| Idle ignition corrections (words) | degrees = word / 4 |

## Ratios and factors

Many corrections are a multiplier stored as a fraction of a power of two. The one that applies is given in each item's units on [[P30-type-tables]] and [[P28-type-tables]].

| Stored | Shown | Example |
|---|---|---|
| byte / 64 | factor | coolant fuel corrections |
| byte / 128 | factor, `80h` = 1.00 | cylinder fuel trim (`0x61BA` / `0x62C7`), many fuel factors |
| byte / 256, byte / 16 | factor | various |
| word / 1024 | factor | after-start fuel, on CROME's scale |
| word / 32768 | factor, `8000h` = 1.00 | intake air fuel correction |
| word / 327.68 | percent of `8000h` | steps of a fuel correction word |
| word / 65536 | factor | idle feedback gains |
| 1 + byte / 512 | gain | barometric fuel correction gain by MAP |

The cylinder fuel trim is multiplied in as byte / 128: the P28 code multiplies by it at `0x2280`, and the P30 code at `0x1FC9`. So 1.000 changes nothing and more is richer. CROME shows these bytes the other way round (2 - byte / 128), which the code does not bear out.

## Injector time

Injector time words count in steps of **3.2 microseconds**:

```
ms = word x 0.0032
```

The cranking fuel (`0x62FF` P30, `0x641C` P28) is stored this way. In the emulator, the injector dead time shifts every pulse by the same 147 microseconds.

## Idle valve

An idle valve opening word is a share of the valve command's range, `3FFFh`. It is shown as a percentage: word / 163.83.

## Clocks: how often the code runs

Many items are steps or delays counted "per pass". A pass only becomes a time once it is known which part of the code makes it. These rates were measured in the emulator: `hondaecu-cli record --pc-summary` counts how often each instruction ran in each leg of a drive. The figures below are from the warm drive of the P30 type (230), at 800, 2500, 3500 and 5400 rpm.

| Clock | Rate measured | What it means |
|---|---|---|
| Engine calculation, once per firing | 27, 83, 117, 91 per second | 2 per revolution (per 180 degrees of crank on these four-cylinder engines). At 5400 rpm it is 1 per revolution, because every other firing is skipped. |
| Crank teeth | 160, 500, 700, 1080 per second | 12 per revolution |
| Fixed timer | 97.7 per second at every speed | The timer task that counts down `19Fh` to `1A8h`, `2DFh` to `2E9h` and `37Fh` runs every **10.24 ms** (`0x26DA` to `0x26F2`; 7423 runs in 76 s of the warm drive). |
| Fixed timer | 48.8 per second at every speed | every 20.48 ms |
| Fixed timer | 9.8 per second at every speed | every 102.4 ms: the task that counts down `18Eh` to `19Eh` and `2B4h` to `2DEh` (`0x35B9` to `0x35C8`; 742 runs in 76 s) |
| Background loop | 109, 44, 37, 38 per second | every 9 ms at idle, 22 to 27 ms from 2500 rpm |

What this means for a step or a delay:

- **Per firing**: a delay of N passes lasts N / (rpm / 30) seconds up to about 5000 rpm. Above that it is per revolution. It is not a fixed time. The after-start enrichment decay steps (P30 type) are shown as the step taken off the after-start factor on each firing.
- **Fixed timer**: a count is a time. A countdown byte of the 10.24 ms task is shown as byte x 10.24 ms.
- **Background loop**: no fixed time. The loop runs in the time the interrupts leave over, and that time changes with engine speed. The rates above come from the emulator's model of the processor's timing. They show the size of the period, but they are not a calibration.

The clock that reads a table is not always the clock that uses it. Often a table is looked up in one place, its result is kept in RAM, and that RAM is counted down or applied somewhere else. The later use decides the unit. `unit_hints.py` (see [[Tools]]) lists the clock of each read as a hint of where to look.

The periods are measured over the whole warm drive. The P28 type has the same three tasks (`0x2A02` to `0x2A1A` every 10.24 ms, `0x3CD9` to `0x3CE8` every 102.4 ms); `docs/clocks-and-units.md` lists the RAM each counts down in both types.
