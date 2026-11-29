# P30 type: Fuel Corrections

The 61 items of the category "Fuel Corrections" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x5B80` | [MAP Rise Fuel Gain vs Coolant (Above 2000 rpm, Automatic)](#0x5b80-map-rise-fuel-gain-vs-coolant-above-2000-rpm-automatic) | µs per kPa (shown = stored x 1.6 / 0.36105) | Hand-named, read from the code |
| `0x5B8E` | [MAP Rise Fuel Gain vs Coolant (Above 2000 rpm)](#0x5b8e-map-rise-fuel-gain-vs-coolant-above-2000-rpm) | µs per kPa (shown = stored x 1.6 / 0.36105) | Hand-named, read from the code |
| `0x5C1D` | [Coolant Fuel Correction (Open Loop, High Load, Settled)](#0x5c1d-coolant-fuel-correction-open-loop-high-load-settled) | (shown = stored / 64) | Hand-named, read from the code |
| `0x601C` | [Injection Timing Position by Coolant and Vacuum](#0x601c-injection-timing-position-by-coolant-and-vacuum) | ° crank (shown = stored x 30) | Medium |
| `0x6022` | [MAP Prediction Delta Dead Band and Limit](#0x6022-map-prediction-delta-dead-band-and-limit) | kPa per sample (shown = stored x 0.36105) | High |
| `0x6026` | [MAP Prediction Gain (Rising, Falling) by MAP Band](#0x6026-map-prediction-gain-rising-falling-by-map-band) | (shown = stored / 16) | High |
| `0x602C` | [Coolant Fuel Correction MAP Blend Points](#0x602c-coolant-fuel-correction-map-blend-points) | kPa (shown = stored x 0.36105 + 11.43) | High |
| `0x6034` | [Coolant Fuel Correction (Open Loop, Light Load)](#0x6034-coolant-fuel-correction-open-loop-light-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x6042` | [Coolant Fuel Correction (Open Loop, High Load)](#0x6042-coolant-fuel-correction-open-loop-high-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x6050` | [Coolant Fuel Correction (Closed Loop, Light Load)](#0x6050-coolant-fuel-correction-closed-loop-light-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x605E` | [Coolant Fuel Correction (Closed Loop, High Load)](#0x605e-coolant-fuel-correction-closed-loop-high-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x606C` | [Transient Fuel Coolant Multiplier](#0x606c-transient-fuel-coolant-multiplier) | (shown = stored / 64) | Hand-named, read from the code |
| `0x607A` | [Intake Air Temperature Fuel Correction](#0x607a-intake-air-temperature-fuel-correction) | (shown = stored / 32768) | Hand-named, read from the code |
| `0x608F` | [After-Start Enrichment Decay Rates (Manual)](#0x608f-after-start-enrichment-decay-rates-manual) | per firing (shown = stored / 2097152) | High |
| `0x6097` | [After-Start Enrichment Decay Rates (Auto, Park/Neutral)](#0x6097-after-start-enrichment-decay-rates-auto-parkneutral) | per firing (shown = stored / 2097152) | Medium |
| `0x60A7` | [After-Start Fuel vs Coolant Temperature](#0x60a7-after-start-fuel-vs-coolant-temperature) | (shown = stored / 1024) | Hand-named, read from the code |
| `0x6122` | [Open Loop MAP Threshold vs RPM](#0x6122-open-loop-map-threshold-vs-rpm) | kPa (shown = stored x 0.36105 + 11.43) | High |
| `0x6132` | [Open Loop MAP Threshold Altitude Offset](#0x6132-open-loop-map-threshold-altitude-offset) | kPa (shown = stored x 0.36105) | Medium |
| `0x6136` | [Open Loop MAP Threshold vs RPM (High RPM, Delayed)](#0x6136-open-loop-map-threshold-vs-rpm-high-rpm-delayed) | kPa (shown = stored x 0.36105 + 11.43) | Medium |
| `0x6146` | [Open Loop Enrichment Coolant Multiplier](#0x6146-open-loop-enrichment-coolant-multiplier) | (shown = stored / 128) | Medium |
| `0x6152` | [Full Throttle TPS Threshold vs RPM (Exit)](#0x6152-full-throttle-tps-threshold-vs-rpm-exit) | V (shown = stored x 5 / 256) | High |
| `0x615E` | [Full Throttle TPS Threshold vs RPM (Enter)](#0x615e-full-throttle-tps-threshold-vs-rpm-enter) | V (shown = stored x 5 / 256) | High |
| `0x616A` | [Open Loop Enrichment Knock Multiplier vs RPM (Low Cam)](#0x616a-open-loop-enrichment-knock-multiplier-vs-rpm-low-cam) | (shown = stored / 128) | High |
| `0x6176` | [Open Loop Enrichment Knock Multiplier vs RPM (High Cam)](#0x6176-open-loop-enrichment-knock-multiplier-vs-rpm-high-cam) | (shown = stored / 128) | High |
| `0x6182` | [Decel Lean-Out Entry RPM vs Coolant Temp](#0x6182-decel-lean-out-entry-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | Medium |
| `0x6190` | [Decel Lean-Out Exit RPM vs Coolant Temp](#0x6190-decel-lean-out-exit-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | Medium |
| `0x619E` | [Decel Lean-Out Entry RPM vs Coolant Temp (Automatic)](#0x619e-decel-lean-out-entry-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | Medium |
| `0x61AC` | [Decel Lean-Out Exit RPM vs Coolant Temp (Automatic)](#0x61ac-decel-lean-out-exit-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | Medium |
| `0x61BA` | [Individual Cylinder Fuel Trim](#0x61ba-individual-cylinder-fuel-trim) | (shown = stored / 128) | Hand-named, read from the code |
| `0x61BE` | [Barometric Fuel Correction Gain](#0x61be-barometric-fuel-correction-gain) | % (shown = stored / 5.12) | High |
| `0x61CA` | [Barometric Fuel Correction Gain vs MAP](#0x61ca-barometric-fuel-correction-gain-vs-map) | x (shown = 1 + stored / 512) | High |
| `0x61D6` | [Injector Dead Time vs Battery Voltage](#0x61d6-injector-dead-time-vs-battery-voltage) | ms (shown = stored x 0.0032) | High |
| `0x61EB` | [Acceleration Enrichment vs Throttle Opening Rate (Pulling Away)](#0x61eb-acceleration-enrichment-vs-throttle-opening-rate-pulling-away) | (shown = stored / 1024) | High |
| `0x61F1` | [Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm)](#0x61f1-acceleration-enrichment-vs-throttle-opening-rate-below-1600-rpm) | (shown = stored / 1024) | High |
| `0x61F7` | [Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm, After Fuel Cut)](#0x61f7-acceleration-enrichment-vs-throttle-opening-rate-below-1600-rpm-after-fuel-cut) | (shown = stored / 1024) | High |
| `0x61FD` | [Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm)](#0x61fd-acceleration-enrichment-vs-throttle-opening-rate-1600-to-2400-rpm) | (shown = stored / 1024) | High |
| `0x6203` | [Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm, After Fuel Cut)](#0x6203-acceleration-enrichment-vs-throttle-opening-rate-1600-to-2400-rpm-after-fuel-cut) | (shown = stored / 1024) | High |
| `0x6209` | [Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm)](#0x6209-acceleration-enrichment-vs-throttle-opening-rate-2400-to-3600-rpm) | (shown = stored / 1024) | High |
| `0x620F` | [Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm, After Fuel Cut)](#0x620f-acceleration-enrichment-vs-throttle-opening-rate-2400-to-3600-rpm-after-fuel-cut) | (shown = stored / 1024) | High |
| `0x6215` | [Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm)](#0x6215-acceleration-enrichment-vs-throttle-opening-rate-above-3600-rpm) | (shown = stored / 1024) | High |
| `0x621B` | [Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm, After Fuel Cut)](#0x621b-acceleration-enrichment-vs-throttle-opening-rate-above-3600-rpm-after-fuel-cut) | (shown = stored / 1024) | High |
| `0x6221` | [Acceleration Enrichment Decay Thresholds and Rate](#0x6221-acceleration-enrichment-decay-thresholds-and-rate) | per column: Fast decay above (ms): ms; Medium decay above (ms): ms; Final decay (ms per firing): ms | High |
| `0x6257` | [Tip-In Fuel Decay Rate vs Coolant Temperature (Middle Band)](#0x6257-tip-in-fuel-decay-rate-vs-coolant-temperature-middle-band) | ms per firing (shown = stored x 75 / 256 x 0.0032) | Medium |
| `0x6269` | [Tip-In Fuel Decay Rate vs Coolant Temp (Lowest Band)](#0x6269-tip-in-fuel-decay-rate-vs-coolant-temp-lowest-band) | x (shown = stored / 256) | Medium |
| `0x627B` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, Below 2400 rpm)](#0x627b-throttle-closing-fuel-reduction-vs-closing-rate-gear-3-and-up-below-2400-rpm) | x (shown = stored / 256) | High |
| `0x6281` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, Below 2400 rpm)](#0x6281-throttle-closing-fuel-reduction-vs-closing-rate-gear-1-2-below-2400-rpm) | x (shown = stored / 256) | High |
| `0x6287` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, From 2400 rpm)](#0x6287-throttle-closing-fuel-reduction-vs-closing-rate-gear-3-and-up-from-2400-rpm) | x (shown = stored / 256) | High |
| `0x628D` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, From 2400 rpm)](#0x628d-throttle-closing-fuel-reduction-vs-closing-rate-gear-1-2-from-2400-rpm) | x (shown = stored / 256) | High |
| `0x6293` | [Tip-In Fuel Barometric Factor](#0x6293-tip-in-fuel-barometric-factor) | (shown = stored / 128) | Medium |
| `0x6297` | [Tip-In Fuel Multiplier vs Coolant Temperature](#0x6297-tip-in-fuel-multiplier-vs-coolant-temperature) | (shown = stored / 128) | Medium |
| `0x62A3` | [Fuel Resume Enrichment RPM Drop Threshold vs RPM](#0x62a3-fuel-resume-enrichment-rpm-drop-threshold-vs-rpm) | µs per rev over 3 samples (shown = stored x 32) | High |
| `0x62C7` | [MAP Rise Fuel Gain vs Coolant Temp](#0x62c7-map-rise-fuel-gain-vs-coolant-temp) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium |
| `0x62D5` | [MAP Rise Fuel Gain vs Coolant Temp (Automatic)](#0x62d5-map-rise-fuel-gain-vs-coolant-temp-automatic) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium |
| `0x62E3` | [MAP Fall Fuel Gain vs Coolant Temp](#0x62e3-map-fall-fuel-gain-vs-coolant-temp) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium |
| `0x62F1` | [MAP Fall Fuel Gain vs Coolant Temp (Automatic)](#0x62f1-map-fall-fuel-gain-vs-coolant-temp-automatic) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium |
| `0x62FF` | [Cranking Fuel vs Coolant Temperature](#0x62ff-cranking-fuel-vs-coolant-temperature) | ms (shown = stored x 0.0032) | Hand-named, read from the code |
| `0x6317` | [Cranking Fuel Factor vs Cranking Speed](#0x6317-cranking-fuel-factor-vs-cranking-speed) | (shown = stored / 128) | High |
| `0x631B` | [Cranking Fuel Factor vs Barometric Pressure](#0x631b-cranking-fuel-factor-vs-barometric-pressure) | (shown = stored / 128) | High |
| `0x638B` | [Fuel Trim by Adjustment Input](#0x638b-fuel-trim-by-adjustment-input) | (shown = stored / 32768) | Medium |
| `0x6B1B` | [MAP Sensor Failure Substitute MAP vs Throttle](#0x6b1b-map-sensor-failure-substitute-map-vs-throttle) | kPa (shown = stored x 0.36105 + 11.43) | High |
| `0x6B1F` | [Substitute Coolant Temperature While Cranking](#0x6b1f-substitute-coolant-temperature-while-cranking) | °C (temperature byte) | High |

## 0x5B80 MAP Rise Fuel Gain vs Coolant (Above 2000 rpm, Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Hand-named, read from the code

Gain on the extra fuel for a rise in manifold pressure above about 2000 rpm, by coolant temperature, with the automatic gearbox (flag 216h.3 set; 0x5B6D to 0x5B77, kept in 1EEh). Among the instructions (0x5B80) in the ROM with number 230; the P28 type keeps it at 0x6400. Shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

## 0x5B8E MAP Rise Fuel Gain vs Coolant (Above 2000 rpm)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Hand-named, read from the code

The same with the manual gearbox (0x5B73). Among the instructions (0x5B8E) in the ROM with number 230; the P28 type keeps it at 0x640E. Shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

## 0x5C1D Coolant Fuel Correction (Open Loop, High Load, Settled)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

The level the high-load open-loop coolant correction fades to after the start (0x5C08 to 0x5C0E, kept in 1ECh): the difference between the two is cut by FAh/256 on each pass (0x5BF3 to 0x5BFF, 0x5C13). 1.00 changes nothing. Among the instructions (0x5C1D) in the ROM with number 230; the P28 type keeps it at 0x6164 with the same bytes.

## 0x601C Injection Timing Position by Coolant and Vacuum

- Shape: grid, 2 x 3 bytes
- Units: ° crank (shown = stored x 30)
- Confidence: Medium

Values: 6 bytes: crank position count (0..11, the units of position table 6CEA) at which injection is timed to end. Bytes 0-2 for cold coolant (0C1h &gt;= AEh), 3-5 warmer; within each: high manifold vacuum, medium, low (0A6h against 70h/77h and 30h/38h). Values shown as stored. Shown in crank degrees: the crank position count runs 0 to 23 over two revolutions, 30 degrees a count.

Code: 200D-2039 build the index from coolant 0C1h and vacuum 0A6h; 203A reads the byte into r6; 2050-2069 divide the pulse width (3ACh x 5/4) by the crank interval 12Eh and 5C59 subtracts that from the table value to get the injection start position 133h, which the injection interrupt compares with tbl\_6CEA at 055E-0562. That the value is the end of injection is inferred from that subtraction.

In the emulator: With its values raised by a quarter: injector time +231 % at cold lift off (cold drive) and +11 % at cool idle (cold drive) (and in 1 more leg); fuel cut - became stop 1300 resume 1300 rpm at cool idle (cold drive) and stop 3880 resume 2519 became stop 3880 resume 2519 stop 1595 rpm at cold lift off (cold drive); number of injections 239 to 143 at cold lift off (cold drive).

## 0x6022 MAP Prediction Delta Dead Band and Limit

- Shape: grid, 2 x 2 bytes
- Units: kPa per sample (shown = stored x 0.36105)
- Confidence: High

Values: 2 words: word 0 for rising MAP, word 1 for falling MAP. Low byte = smallest MAP delta (0A8h, MAP code steps per sample) that is predicted at all, high byte = largest delta used. Stock 04h and 20h for both. Values shown as stored.

Code: 0962..0984: X1 = tbl\_6022 (+2 when 21Bh.4 is clear, MAP falling); LC A,[X1] ; CMPB A,r0 with r0 = 0A8h: at or below the low byte 0A7h is the unpredicted MAP (097C); LB A,ACCH then caps r0 at the high byte before the gain from tbl\_6026 is applied.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6026 MAP Prediction Gain (Rising, Falling) by MAP Band

- Shape: grid, 3 x 2 bytes
- Units: (shown = stored / 16)
- Confidence: High

Values: 3 pairs of gain bytes (rising, falling), gain = byte / 16: pair 0 for previous MAP 0A5h &gt;= B0h, pair 1 for 40h..AFh, pair 2 below 40h. Stock 40h (x4) rising, 30h (x3) falling in all bands.

Code: 095D..098E: DP = tbl\_6026 advanced by 2 per band on 0A5h (CMPB #0B0h, #040h) and by 1 when MAP is falling (21Bh.4 clear); LCB A,[DP] ; MULB with the limited MAP delta r0 ; four SRL. 0993..09A9 adds (rising) or subtracts (falling) the product to the current MAP 235h and stores it in 0A7h, the MAP code used for the fuel column. Skipped below the start rpm (21Ah.2 clear), with SCS on or MAP faults.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x602C Coolant Fuel Correction MAP Blend Points

- Shape: grid, 2 x 4 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High

Values: 8 bytes of MAP codes: [0] high point automatic, [1] high point manual, [2] low point automatic, [3] low point manual for open loop; [4]..[7] the same for closed loop. Stock D0h high, 64h/51h low.

Code: 1C77-1C89 pick the 4-byte half by the closed-loop flag 11Dh.0 and the column by 116h.3; CAL 4E4E at 1C94 clamps MAP 12Ch between the two points and interpolates between the two coolant-table factors 15Ah/15Bh (or 15Ch/15Dh, tables 6034/6042/6050 read at 3FE6-4001); result is the correction factor 153h (40h = 1.0) at 1C97.

In the emulator: With its values raised by a quarter: injector time -1 % at cold pull (cold drive).

## 0x6034 Coolant Fuel Correction (Open Loop, Light Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature. 1.00 changes nothing; more is richer. Which case each of these curves serves was read from the code that builds the coolant fuel factor (0x1C6F to 0x1C97 and 0x5BC5 to 0x5C02): it blends a light-load and a high-load curve by manifold pressure, with one pair for open loop and one for closed loop. CROME calls this one Open Loop.

In the emulator: With its values raised by a quarter: injector time +22 % at cold idle (cold drive) and +22 % at after start (cold drive) (and in 8 more legs).

## 0x6042 Coolant Fuel Correction (Open Loop, High Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at high manifold pressure in open loop. 1.00 changes nothing; more is richer. It also decides whether the Open Loop Enrichment Map is used: at 0x16FF the map's enrichment is dropped whenever it is smaller than this correction, so the engine gets the larger of the two, not both. That is why raising this curve can take fuel away at full throttle on a warm engine: once it passes the map's enrichment (1.18 in the factory ROM) the enrichment is dropped. CROME calls this one Max Bounds, with a question mark.

In the emulator: With its values raised by a quarter: injector time -13 % at lift off and -13 % at coast 2 (second warm drive) (and in 8 more legs).

## 0x6050 Coolant Fuel Correction (Closed Loop, Light Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at light load in closed loop. 1.00 changes nothing; more is richer. Flat in the factory ROM. CROME calls this one Closed Loop.

In the emulator: With its values raised by a quarter: injector time +22 % at cruise 100 (automatic drive) and +22 % at cruise 60 (automatic drive) (and in 24 more legs).

## 0x605E Coolant Fuel Correction (Closed Loop, High Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at high manifold pressure in closed loop. 1.00 changes nothing; more is richer. CROME calls this one Auto Tranny, which the code does not bear out.

In the emulator: With its values raised by a quarter: injector time +19 % at load and +18 % at tip in (and in 5 more legs).

## 0x606C Transient Fuel Coolant Multiplier

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Multiplier by coolant temperature on the extra fuel given when the throttle opens (read at 0x400B, used at 0x129F). 1.00 changes nothing. It is not part of the coolant fuel correction itself.

In the emulator: With its values raised by a quarter: injector time +8 % at cold tip in (cold drive) and +5 % at cold cruise (cold drive) (and in 1 more leg); idle valve duty +4.4 points at cold lift off (cold drive).

## 0x607A Intake Air Temperature Fuel Correction

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: (shown = stored / 32768)
- Confidence: Hand-named, read from the code

Fuel multiplier by intake air temperature. 1.00 changes nothing; more is richer.

In the emulator: With its values raised by a quarter: injector time +27 % at cold tip in (cold drive) and +25 % at cold cruise (cold drive) (and in 39 more legs).

## 0x608F After-Start Enrichment Decay Rates (Manual)

- Shape: grid, 1 x 4 words
- Units: per firing (shown = stored / 2097152)
- Confidence: High

Values: 4 little-endian words, each an 8.8 fixed-point amount subtracted per pass from the after-start factor 160h (2000h = 1.0): word 0 while above the first level 162h, word 1 while above the second level 164h, word 2 below that when intake air is cool (0C0h &gt;= 48h), word 3 below that when intake air is hot. Values shown as stored. Shown as the step taken off the after-start factor (160h, 2000h = 1.00) on each pass of the engine calculation, which runs once per firing; the word is 256 times finer than the factor, its low byte coming off the fraction byte 15Fh (0x1540 to 0x154C).

Code: 1513 selects it when the automatic flag 116h.3 is clear; 1522-153F pick the word by 160h against 162h/164h and by IAT 0C0h; 1540-1552 subtract it from 160h:15Fh until 2000h, and 1575 stores the factor in 14Ah, multiplied into the pulse at 1D66. The start value comes from the coolant table 60A7 at 149F (eCtune PostfuelTable).

In the emulator: With its values raised by a quarter: injector time -7 % at cold tip in (cold drive) and -6 % at cold cruise (cold drive) (and in 5 more legs).

## 0x6097 After-Start Enrichment Decay Rates (Auto, Park/Neutral)

- Shape: grid, 1 x 4 words
- Units: per firing (shown = stored / 2097152)
- Confidence: Medium

Values: 4 little-endian 8.8 fixed-point words, same layout as the manual table. Values shown as stored. Shown as the step taken off the after-start factor on each firing, as in the manual table.

Code: 1519 selects it when 116h.3 (automatic) is set and input flag 111h.5 is set; used by 1522-1552 exactly as the manual table. That 111h.5 set means park/neutral comes from the pgmfi.org wiki (A/T gear position input), not from this code. Identical to the manual table in stock.

In the emulator: With its values raised by a quarter: injector time -1 % at after start (automatic drive) and -1 % at idle neutral (automatic drive). The code read this table only with the automatic gearbox.

## 0x60A7 After-Start Fuel vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: (shown = stored / 1024)
- Confidence: Hand-named, read from the code

Extra fuel just after the engine starts, by coolant temperature. A bigger number is more fuel; the scale is CROME's (stored value / 1024).

In the emulator: With its values raised by a quarter: injector time +20 % at after start (cold drive) and +15 % at cold tip in (cold drive) (and in 13 more legs).

## 0x6122 Open Loop MAP Threshold vs RPM

- Shape: curve, 8 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High

Values: MAP code threshold (kPa = code x 0.36105 + 11.43); the code lowers it by the barometric offset 16Eh, or by 20h when the coolant is very hot. Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 15BD-15C7 looks it up with 12Dh (15C0 also compares the rpm with its 1000 rpm breakpoint byte at +0Ch for flag 127h.3); 15CC-15EF subtract the offsets, 1619-1623 compare with MAP 12Ch into 128h.3 with 8 counts of hysteresis; 16AC-16FF use that flag to leave closed loop and apply the enrichment factor 152h.

In the emulator: With its values raised by a quarter: idle valve duty +4.5 points at cold lift off (cold drive).

## 0x6132 Open Loop MAP Threshold Altitude Offset

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: Medium

Values: MAP code subtracted from the threshold (0 at EEh, 30h at A0h). Breakpoints: barometric sample (0A4h), 2 points, clamped.

Code: 3FD2..3FD8 VCAL 2 on 0A4h, stored in 16Eh; 15E6 and 15FA subtract it from the rpm curves tbl\_6122 and tbl\_6136, whose result is compared with MAP 12Ch at 1605 (flag 128h.5, feeding the 16A3..16C7 choice of the open-loop fuel factor).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6136 Open Loop MAP Threshold vs RPM (High RPM, Delayed)

- Shape: curve, 8 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Medium

Values: MAP code threshold (kPa = code x 0.36105 + 11.43), lowered by the barometric offset 16Eh. Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 15F6 uses it instead of the main threshold only when option flag 116h.1 is set, rpm is above about 3900 (127h.0), coolant is not hot (127h.2) and 118h.6 is clear; 1600-1616 compare it with MAP 12Ch into 128h.4/128h.5, which run the delay counters 185h-187h at 162D-1670 and gate enrichment at 16BE. Identical to the main table in stock; what 118h.6 stands for was not traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6146 Open Loop Enrichment Coolant Multiplier

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: Medium

Values: factor byte / 128 (80h = 1.0 cold, 8Bh = 1.086 hot), multiplied into the Open Loop Enrichment Map value (16Dh, used at 0x170B). Breakpoints: coolant temperature (0C1h).

Code: 3FAA..3FB7 VCAL 0, stored in 16Dh; 170B..170E multiplies the halved cell of tbl\_744c/tbl\_7514 (looked up at 169D) by 16Dh / 128 through 50A5 on the way to fuel factor 152h. 3FAF also compares 0C1h with the byte at 6148 (1Fh) to set the hot flag 219h.5 tested at 16FC. What the 744C map is rests on the wiki ('target lambda').

In the emulator: With its values raised by a quarter: injector time +14 % at full throttle (second warm drive) and +14 % at lift off (and in 6 more legs).

## 0x6152 Full Throttle TPS Threshold vs RPM (Exit)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle position threshold, same units as throttle byte 0B9h. Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 15AB selects it while the full-throttle flag 127h.6 is set; VCAL 0 at 15B4, compared with throttle 0B9h at 15B5, result back to 127h.6. That flag forces the open-loop enrichment path at 16A9-16C9. The base ROM of eCtune has the same pair at 161C-1628 (CloseLoopParamB).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x615E Full Throttle TPS Threshold vs RPM (Enter)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle position threshold, same units as throttle byte 0B9h. Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 15B1 selects it while the full-throttle flag 127h.6 is clear (higher values than the exit table, so the pair is a hysteresis); VCAL 0 at 15B4, compared with 0B9h at 15B5, result to 127h.6, used at 16A9. eCtune CloseLoopParamA is the same table (read at its 1622).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x616A Open Loop Enrichment Knock Multiplier vs RPM (Low Cam)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: fuel factor, byte / 128 (stock all 80h = 1.0), multiplied into the open-loop enrichment only while the knock retard 243h is 0Ch (3 degrees) or more (0x1712 to 0x173A). Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 172C selects it when the high-cam flag 11Fh.1 is clear; VCAL 0 at 1737, multiplied at 173A (CAL 50A5, /128) with the enrichment from the 744C/7514 map and the coolant factor 16Dh, clamped at 173D-174E and stored as open-loop fuel factor 152h (40h = 1.0) at 1758.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6176 Open Loop Enrichment Knock Multiplier vs RPM (High Cam)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: fuel factor, byte / 128 (stock all 80h = 1.0), multiplied into the open-loop enrichment only while the knock retard 243h is 0Ch (3 degrees) or more (0x1712 to 0x173A). Breakpoints: engine speed (linear rpm code 0AAh, 35.21 rpm per step).

Code: 1732-1734 select it and the linear rpm code 0AAh when the high-cam flag 11Fh.1 is set; same use as the low-cam table (VCAL 0 at 1737, 173A, result in 152h). The placeholder's engine speed is right but the breakpoints are linear codes, not low-cam codes.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6182 Decel Lean-Out Entry RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: low-cam rpm code (A0h cold, 5Bh hot). Breakpoints: coolant temperature (0C1h).

Code: 3F0E/3F20 VCAL 0, high byte of 1EAh (1EBh); 18FC loads it while 123h.5 is clear, compared with 12Dh at 5A5E. Manual (216h.3 clear). Bytes identical to 631F.

In the emulator: With its values raised by a quarter: injector time +12 % at cold lift off (cold drive).

## 0x6190 Decel Lean-Out Exit RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: low-cam rpm code (8Eh cold, 3Eh hot). Breakpoints: coolant temperature (0C1h).

Code: 3F0B/3F1A VCAL 0, low byte of word 1EAh (5FBC); 18F5 loads it when flag 123h.5 (reduction active) is set, 5A5E compares it with 12Dh; above it 1919 sets fuel factor 154h to F3h (DAh automatic), applied as x 154h / 256 at 1D08. Manual (216h.3 clear). Calling the reduction a decel lean-out is my reading.

In the emulator: With its values raised by a quarter: injector time +1 % at cold lift off (cold drive).

## 0x619E Decel Lean-Out Entry RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h).

Code: Same use as 6182 (1EBh, 18FC); 3F17 selects it when 216h.3 is set.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x61AC Decel Lean-Out Exit RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h).

Code: Same use as 6190 (1EAh, 18F5); 3F14 selects it when 216h.3 is set.

In the emulator: With its values raised by a quarter: injector time +1 % at stop in gear (automatic drive). The code read this table only with the automatic gearbox.

## 0x61BA Individual Cylinder Fuel Trim

- Shape: grid, 1 x 4 bytes
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

Fuel multiplier for each injector: the injector time is multiplied by byte / 128 (0x1FC9), so 1.000 changes nothing and more is richer. CROME shows these bytes the other way round (2 - byte / 128), which the code does not bear out.

In the emulator: With its values raised by a quarter: injector time +23 % at load and +23 % at tip in (and in 25 more legs).

## 0x61BE Barometric Fuel Correction Gain

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: % (shown = stored / 5.12)
- Confidence: High

Values: gain byte (0 at F8h and above, 32h at 90h and below). Breakpoints: barometric sample (0A4h). Values shown as stored. Shown as the percentage of fuel added, before the gain by MAP: the correction is B / 512 of the fuel times that gain.

Code: 3FC2..3FC8 VCAL 0 on 0A4h, stored in 156h; 1C99..1CB6 multiplies it by the MAP curve tbl\_61ca and adds 200h to form the fuel multiplier word 14Eh used at 1D31. eCtune has a BaroFuelTable (stride 2). Placeholder input is right.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x61CA Barometric Fuel Correction Gain vs MAP

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: x (shown = 1 + stored / 512)
- Confidence: High

Values: gain on the barometric correction, gain = 1 + byte / 512 (stock DAh below code 10h falling to 00h from code 70h). Breakpoints: MAP code 12Ch. Values shown as stored. Shown as the gain itself, 1 + byte / 512.

Code: 1C99-1C9E look it up with 12Ch; 1C9F-1CB6 multiply (200h + value) by the barometric factor 156h (table 61BE read with 0A4h at 3FC2), divide by 512, add 200h and store the fuel factor 14Eh, multiplied into the pulse at 1D31. The placeholder's manifold pressure input is right.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x61D6 Injector Dead Time vs Battery Voltage

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: battery voltage, V)
- Units: ms (shown = stored x 0.0032)
- Confidence: High

Values: word added to the injector pulse width, timer ticks (64h at FFh, 280h at 54h and below). Breakpoints: battery voltage (0C3h).

Code: 414C..4152 VCAL 1 on 0C3h, word stored in 13Ch; added to the computed pulse width at 140E, 1EFD and 1F9B. eCtune InjectorBatteryOffsetTable (3 bytes per entry) is the same shape. Placeholder input is right.

In the emulator: With its values raised by a quarter: injector time +8 % at lift off (automatic drive) and +8 % at low battery (and in 41 more legs).

## 0x61EB Acceleration Enrichment vs Throttle Opening Rate (Pulling Away)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: With its values raised by a quarter: injector time +5 % at cold cruise (cold drive); idle valve duty +4.4 points at cold lift off (cold drive).

## 0x61F1 Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x61F7 Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x61FD Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6203 Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6209 Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: With its values raised by a quarter: injector time +8 % at cold tip in (cold drive) and +2 % at cold pull (cold drive).

## 0x620F Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6215 Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x621B Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High

Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh).

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6221 Acceleration Enrichment Decay Thresholds and Rate

- Shape: grid, 9 x 3 words
- Units: per column: Fast decay above (ms): ms; Medium decay above (ms): ms; Final decay (ms per firing): ms
- Confidence: High

Values: 9 entries of 3 little-endian words, same entry selection as the acceleration enrichment table: word 0 = level above which the enrichment drops 100 per pass, word 1 = level above which it drops 75 x coolant factor 1E6h, word 2 = final decay rate, multiplied by coolant factor 1E8h. Units are those of the enrichment word 13Ah. Values shown as stored. Shown in milliseconds of injector time (3.2 us per count): the enrichment level is added to the pulse as it stands. Above the first level it falls 100 counts (0.32 ms) per firing, between the two levels by the middle-band step, below the second by the final step times the lowest-band factor.

Code: 1377-13B7: when no new tip-in, 13Ah is compared with word 0 (1387) and word 1 (1392) of the entry at 6221 + 172h and reduced by 100, by 75 x 1E6h (13A4) or by word 2 x 1E8h (1395-139C), never below the threshold just crossed; result back to 13Ah at 13CA.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6257 Tip-In Fuel Decay Rate vs Coolant Temperature (Middle Band)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms per firing (shown = stored x 75 / 256 x 0.0032)
- Confidence: Medium

Values: 6 triplets (coolant byte, word): decay step factor, 004Dh cold to 0100h hot; step = 4Bh x value (via CAL 50be). Breakpoints: coolant temperature. Values shown as stored. The acceleration enrichment falls by 4Bh x this / 256 injector counts per firing while it is between words 1 and 0 of Acceleration Enrichment Decay Thresholds and Rate (0x13A4); shown as that step in milliseconds of injector time.

Code: 5B7A -&gt; 403A: LB A,0C1h, VCAL 1, stored to 1E6h; 13A4: er0 = 1E6h, A = 4Bh, CAL 50be, result subtracted from the decaying throttle-opening enrichment 13Ah (13AD-13B5) in the middle band of the thresholds from tbl\_6221; tbl\_6269 (-&gt; 1E8h, 5C05) does the same for the last band. The placeholder gives no input; it is coolant temperature.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6269 Tip-In Fuel Decay Rate vs Coolant Temp (Lowest Band)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: x (shown = stored / 256)
- Confidence: Medium

Values: word multiplier of the decay step (4Dh cold, 100h hot). Breakpoints: coolant temperature (0C1h). Values shown as stored. A factor on word 2 of Acceleration Enrichment Decay Thresholds and Rate, the step per firing below word 1 (0x1395); 1.00 keeps it whole.

Code: 403D..4042 and 5C05..5C06 VCAL 1, word stored in 1E8h; 1395..139C multiplies it by word [4] of the tbl\_6221 entry and subtracts the result from the transient fuel 13Ah when 13Ah is between the two tbl\_6221 thresholds. Below the lower one, tbl\_6257 (1E6h, same bytes) x 4Bh is used at 13A4. 3-byte entries.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x627B Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, Below 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6281 Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, Below 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6287 Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, From 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

In the emulator: With its values raised by a quarter: injector time -45 % at coast (second warm drive) and -37 % at lift off (automatic drive) (and in 1 more leg).

## 0x628D Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, From 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

In the emulator: With its values raised by a quarter: injector time -23 % at cold lift off (cold drive).

## 0x6293 Tip-In Fuel Barometric Factor

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: (shown = stored / 128)
- Confidence: Medium

Values: factor byte (80h at E3h and above, 40h at BDh and below). Breakpoints: barometric sample (0A4h), 2 points, clamped.

Code: 3FCA..3FD0 VCAL 2 on 0A4h, stored in 171h; 129A multiplies 170h by it, then by 16Fh (coolant curve 606C) and 14Ch (intake air curve 607A), giving 1E4h, the scale used by 50B1 for transient fuel (1EA2). Layout: x high, y, x low, y.

In the emulator: With its values raised by a quarter: injector time +8 % at cold tip in (cold drive) and +5 % at cold cruise (cold drive) (and in 1 more leg).

## 0x6297 Tip-In Fuel Multiplier vs Coolant Temperature

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: Medium

Values: fuel factor, byte / 128 (8Ah = 1.08 cold, 20h = 0.25 hot). Breakpoints: coolant temperature.

Code: 5765 (from 4014): LB A,0C1h, VCAL 0 at 4017, stored to 175h; 1EC6: 176h = 1E2h x 175h / 128 (MUL, SLL, ROL), where 1E2h is the throttle-opening enrichment from tbl\_61eb (1338); 176h is a lower bound on the injection amount at 1F88. The placeholder gives no input; it is coolant temperature.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x62A3 Fuel Resume Enrichment RPM Drop Threshold vs RPM

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: µs per rev over 3 samples (shown = stored x 32)
- Confidence: High

Values: word: change of crank period over three samples (0B0h, timer counts) above which extra fuel is added after a decel fuel cut. Breakpoints: engine speed (low-cam rpm code 12Dh). Values shown as stored. Shown as the change of the time of one revolution over three samples (32 us per period count).

Code: For 4 passes after a fuel cut ends (counter 17Dh, 1E53-1E87) 1E7C-1E7F look it up with 12Dh (VCAL 1) and 1E80 compares it with 0B0h (computed at 0789-0791); if rpm is falling (11Bh.7 clear) faster than the threshold, 1E8D-1EA2 add 250/1024 or 125/1024 of the base pulse as 142h, added to the pulse at 1F01.

In the emulator: With its values raised by a quarter: injector time +3 % at idle again (second warm drive).

## 0x62C7 MAP Rise Fuel Gain vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: Same use as 62D5 (173h, 5B5D, 1DBA); 4021 selects it when the automatic flag 216h.3 is clear.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x62D5 MAP Rise Fuel Gain vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: 401B..4025 VCAL 0, stored in 173h; 5B5D loads it below rpm code 80h (2000 rpm) when MAP is rising (11Bh.5), 1DB4..1DC6 multiplies it by min(0A9h, 18h) and stores 13Eh. Kept when 216h.3 is set (401E). Above 2000 rpm the curve in code at 5B80/5B8E (1EEh) is used instead.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x62E3 MAP Fall Fuel Gain vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: Same use as 62F1 (174h, 1DAF); 402E selects it when 216h.3 is clear. Input is coolant temperature (r2 = 0C1h).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x62F1 MAP Fall Fuel Gain vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: 4028..4032 VCAL 0 (input is r2 = 0C1h, which the placeholder lacked), stored in 174h; 1DAF loads it when MAP is falling (11Bh.5 clear), x min(0A9h, 10h), then VCAL 7 at 1DC2 (taken to be a negation), stored in 13Eh. Kept when 216h.3 is set (402B).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x62FF Cranking Fuel vs Coolant Temperature

- Shape: curve, 8 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms (shown = stored x 0.0032)
- Confidence: Hand-named, read from the code

Injector time while the starter turns the engine, by coolant temperature.

In the emulator: With its values raised by a quarter: injector time +23 % at cranking (cold drive) and +22 % at cranking (second warm drive) (and in 6 more legs).

## 0x6317 Cranking Fuel Factor vs Cranking Speed

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: two-point curve (VCAL 2: period high, factor, period low, factor), factor = byte / 128. Stock: 80h at 153 rpm and slower, 5Ah at 407 rpm and faster. Breakpoints: crank period high byte 0ADh (rpm = 1875000 / (256 x byte)).

Code: While cranking (117h.5) 13DA-13E0 looks it up with 0ADh and stores 153h; 13EA-13F2 multiplies it with the barometric factor 152h and the coolant cranking pulse 138h (table 62FF) to give the cranking injection pulse written at 1418-142E.

In the emulator: With its values raised by a quarter: injector time +23 % at cranking (cold drive) and +22 % at cranking (second warm drive) (and in 6 more legs).

## 0x631B Cranking Fuel Factor vs Barometric Pressure

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: (shown = stored / 128)
- Confidence: High

Values: two-point curve (VCAL 2: baro high, factor, baro low, factor), factor = byte / 128. Stock: 80h at E3h and above, 5Ah at A7h and below. Breakpoints: barometric sample 0A4h.

Code: 13E2-13E8 looks it up with 0A4h while cranking and stores 152h; 13EA-13F2 multiplies it into the cranking pulse together with 153h and 138h.

In the emulator: With its values raised by a quarter: injector time +23 % at cranking (cold drive) and +22 % at cranking (second warm drive) (and in 6 more legs).

## 0x638B Fuel Trim by Adjustment Input

- Shape: grid, 2 x 6 words
- Units: (shown = stored / 32768)
- Confidence: Medium

Values: 12 words, factor / 32768 (7852h = 0.94 .. 87AEh = 1.06): words 0..5 indexed by input / 48 above the rpm gate, words 6..11 by the folded remainder (input mod 48, mirrored on odd steps, / 9) below it.

Code: 4079..40A8: analog input 3C2h (wiki 'unused analog input'; F0h and above read as 76h) is split by DIVB 30h; 223h.1 (rpm code above AAh/B0h, about 3400 rpm) picks the half; the word goes to 150h and multiplies the fuel at 1D2B. Bypassed (8000h, input used as ignition trim 241h instead) when bit 1 of option 6000 is set; stock 6000 = 0.

In the emulator: With its values raised by a quarter: injector time +24 % at coast 2 (second warm drive) and +24 % at lift off (and in 39 more legs).

## 0x6B1B MAP Sensor Failure Substitute MAP vs Throttle

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High

Values: MAP code (same scale as 235h/0A7h, kPa = code x 0.36105 + 11.43): F0h at throttle 60h, 70h at throttle 20h, clamped outside (VCAL 2 layout: x high, y, x low, y). Breakpoints: throttle position (0B9h, high byte of the throttle sample), two points: 60h and 20h.

Code: 0843..084F: when 212h.2 (code 3 stored) or 212h.4 (code 5 stored) is set the MAP sample is skipped and LB A,0B9h ; MOV X1,#tbl\_6b1b ; VCAL 2 supplies the MAP value that goes to 12Ch/235h (0869..086B) and the delta 0A8h. Not a general curve: 4 bytes, 2 points.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6B1F Substitute Coolant Temperature While Cranking

- Shape: grid, 1 x 5 bytes
- Units: °C (temperature byte)
- Confidence: High

Values: 5 coolant temperature sensor bytes, indexed by countdown timer 2BAh / 20 (index 4 first, 28h hot, down to index 0, DFh cold).

Code: 3BA3..3BB4: with the coolant sensor fault stored (212h.5) and the engine cranking (217h.5) 2BAh (loaded with 63h at 3A42) is divided by 14h, the byte is read and written to 0C1h; when running the fixed value 3Bh is used instead (3BB8).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

Back to [[P30 type tables|P30-type-tables]].
