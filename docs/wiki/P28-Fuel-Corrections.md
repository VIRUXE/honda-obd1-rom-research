# P28 type: Fuel Corrections

The 64 items of the category "Fuel Corrections" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6106` | [Injection Timing Position by Coolant and Vacuum](#0x6106-injection-timing-position-by-coolant-and-vacuum) | ° crank (shown = stored x 30) | Medium, carried from the P30 type |
| `0x610C` | [MAP Prediction Delta Dead Band and Limit](#0x610c-map-prediction-delta-dead-band-and-limit) | kPa per sample (shown = stored x 0.36105) | High, carried from the P30 type |
| `0x6110` | [MAP Prediction Gain (Rising, Falling) by MAP Band](#0x6110-map-prediction-gain-rising-falling-by-map-band) | (shown = stored / 16) | High, carried from the P30 type |
| `0x611E` | [Coolant Fuel Correction (Open Loop, Light Load)](#0x611e-coolant-fuel-correction-open-loop-light-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x612C` | [Coolant Fuel Correction (Open Loop, High Load)](#0x612c-coolant-fuel-correction-open-loop-high-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x613A` | [Coolant Fuel Correction (Closed Loop, Light Load)](#0x613a-coolant-fuel-correction-closed-loop-light-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x6148` | [Coolant Fuel Correction (Closed Loop, High Load)](#0x6148-coolant-fuel-correction-closed-loop-high-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x6156` | [Transient Fuel Coolant Multiplier](#0x6156-transient-fuel-coolant-multiplier) | (shown = stored / 64) | Hand-named, read from the code |
| `0x6164` | [Coolant Fuel Correction (Open Loop, High Load, Settled)](#0x6164-coolant-fuel-correction-open-loop-high-load-settled) | (shown = stored / 64) | Hand-named, read from the code |
| `0x6172` | [Intake Air Temperature Fuel Correction](#0x6172-intake-air-temperature-fuel-correction) | (shown = stored / 32768) | Hand-named, read from the code |
| `0x6187` | [After-Start Enrichment Decay Rates (Manual)](#0x6187-after-start-enrichment-decay-rates-manual) | per firing (shown = stored / 2097152) | High, carried from the P30 type |
| `0x618F` | [After-Start Enrichment Decay Rates (Auto, Park/Neutral)](#0x618f-after-start-enrichment-decay-rates-auto-parkneutral) | per firing (shown = stored / 2097152) | Medium, carried from the P30 type |
| `0x619F` | [After-Start Fuel vs Coolant Temperature](#0x619f-after-start-fuel-vs-coolant-temperature) | (shown = stored / 1024) | Hand-named, read from the code |
| `0x622F` | [Open Loop MAP Threshold vs RPM](#0x622f-open-loop-map-threshold-vs-rpm) | kPa (shown = stored x 0.36105 + 11.43) | High, carried from the P30 type |
| `0x623F` | [Open Loop MAP Threshold Altitude Offset](#0x623f-open-loop-map-threshold-altitude-offset) | kPa (shown = stored x 0.36105) | Medium, carried from the P30 type |
| `0x6243` | [Open Loop MAP Threshold vs RPM (High RPM, Delayed)](#0x6243-open-loop-map-threshold-vs-rpm-high-rpm-delayed) | kPa (shown = stored x 0.36105 + 11.43) | Medium, carried from the P30 type |
| `0x6253` | [Open Loop Enrichment Coolant Multiplier](#0x6253-open-loop-enrichment-coolant-multiplier) | (shown = stored / 128) | Medium |
| `0x625F` | [Full Throttle TPS Threshold vs RPM (Exit)](#0x625f-full-throttle-tps-threshold-vs-rpm-exit) | V (shown = stored x 5 / 256) | High, carried from the P30 type |
| `0x626B` | [Full Throttle TPS Threshold vs RPM (Enter)](#0x626b-full-throttle-tps-threshold-vs-rpm-enter) | V (shown = stored x 5 / 256) | High, carried from the P30 type |
| `0x6277` | [Open Loop Enrichment Knock Multiplier vs RPM (Low Cam)](#0x6277-open-loop-enrichment-knock-multiplier-vs-rpm-low-cam) | (shown = stored / 128) | High |
| `0x6283` | [Open Loop Enrichment Knock Multiplier vs RPM (High Cam)](#0x6283-open-loop-enrichment-knock-multiplier-vs-rpm-high-cam) | (shown = stored / 128) | High |
| `0x628F` | [Decel Lean-Out Entry RPM vs Coolant Temp](#0x628f-decel-lean-out-entry-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | Medium |
| `0x629D` | [Decel Lean-Out Exit RPM vs Coolant Temp](#0x629d-decel-lean-out-exit-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x62AB` | [Decel Lean-Out Entry RPM vs Coolant Temp (Automatic)](#0x62ab-decel-lean-out-entry-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x62B9` | [Decel Lean-Out Exit RPM vs Coolant Temp (Automatic)](#0x62b9-decel-lean-out-exit-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x62C7` | [Individual Cylinder Fuel Trim](#0x62c7-individual-cylinder-fuel-trim) | (shown = stored / 128) | Hand-named, read from the code |
| `0x62CB` | [Barometric Fuel Correction Gain](#0x62cb-barometric-fuel-correction-gain) | % (shown = stored / 5.12) | High, carried from the P30 type |
| `0x62D7` | [Barometric Fuel Correction Gain vs MAP](#0x62d7-barometric-fuel-correction-gain-vs-map) | x (shown = 1 + stored / 128) | High |
| `0x62E3` | [Injector Dead Time vs Battery Voltage](#0x62e3-injector-dead-time-vs-battery-voltage) | ms (shown = stored x 0.0032) | High, carried from the P30 type |
| `0x62F8` | [Acceleration Enrichment vs Throttle Opening Rate (Pulling Away)](#0x62f8-acceleration-enrichment-vs-throttle-opening-rate-pulling-away) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x62FE` | [Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm)](#0x62fe-acceleration-enrichment-vs-throttle-opening-rate-below-1600-rpm) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x6304` | [Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm, After Fuel Cut)](#0x6304-acceleration-enrichment-vs-throttle-opening-rate-below-1600-rpm-after-fuel-cut) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x630A` | [Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm)](#0x630a-acceleration-enrichment-vs-throttle-opening-rate-1600-to-2400-rpm) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x6310` | [Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm, After Fuel Cut)](#0x6310-acceleration-enrichment-vs-throttle-opening-rate-1600-to-2400-rpm-after-fuel-cut) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x6316` | [Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm)](#0x6316-acceleration-enrichment-vs-throttle-opening-rate-2400-to-3600-rpm) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x631C` | [Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm, After Fuel Cut)](#0x631c-acceleration-enrichment-vs-throttle-opening-rate-2400-to-3600-rpm-after-fuel-cut) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x6322` | [Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm)](#0x6322-acceleration-enrichment-vs-throttle-opening-rate-above-3600-rpm) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x6328` | [Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm, After Fuel Cut)](#0x6328-acceleration-enrichment-vs-throttle-opening-rate-above-3600-rpm-after-fuel-cut) | (shown = stored / 1024) | High, carried from the P30 type |
| `0x632E` | [Acceleration Enrichment Decay Thresholds and Rate](#0x632e-acceleration-enrichment-decay-thresholds-and-rate) | per column: Fast decay above (ms): ms; Medium decay above (ms): ms; Final decay (ms per firing): ms | High, carried from the P30 type |
| `0x6364` | [Tip-In Fuel Decay Rate vs Coolant Temperature (Middle Band)](#0x6364-tip-in-fuel-decay-rate-vs-coolant-temperature-middle-band) | ms per firing (shown = stored x 75 / 256 x 0.0032) | Medium |
| `0x6376` | [Tip-In Fuel Decay Rate vs Coolant Temp (Lowest Band)](#0x6376-tip-in-fuel-decay-rate-vs-coolant-temp-lowest-band) | x (shown = stored / 256) | Medium |
| `0x6388` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, Below 2400 rpm)](#0x6388-throttle-closing-fuel-reduction-vs-closing-rate-gear-3-and-up-below-2400-rpm) | x (shown = stored / 256) | High, carried from the P30 type |
| `0x638E` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, Below 2400 rpm)](#0x638e-throttle-closing-fuel-reduction-vs-closing-rate-gear-1-2-below-2400-rpm) | x (shown = stored / 256) | High, carried from the P30 type |
| `0x6394` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, From 2400 rpm)](#0x6394-throttle-closing-fuel-reduction-vs-closing-rate-gear-3-and-up-from-2400-rpm) | x (shown = stored / 256) | High, carried from the P30 type |
| `0x639A` | [Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, From 2400 rpm)](#0x639a-throttle-closing-fuel-reduction-vs-closing-rate-gear-1-2-from-2400-rpm) | x (shown = stored / 256) | High, carried from the P30 type |
| `0x63A0` | [Tip-In Fuel Barometric Factor](#0x63a0-tip-in-fuel-barometric-factor) | (shown = stored / 128) | Medium, carried from the P30 type |
| `0x63A4` | [Fuel Resume Enrichment RPM Drop Threshold vs RPM](#0x63a4-fuel-resume-enrichment-rpm-drop-threshold-vs-rpm) | µs per rev over 3 samples (shown = stored x 32) | High, carried from the P30 type |
| `0x63C8` | [MAP Rise Fuel Gain vs Coolant Temp](#0x63c8-map-rise-fuel-gain-vs-coolant-temp) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium, carried from the P30 type |
| `0x63D6` | [MAP Rise Fuel Gain vs Coolant Temp (Automatic)](#0x63d6-map-rise-fuel-gain-vs-coolant-temp-automatic) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium, carried from the P30 type |
| `0x63E4` | [MAP Fall Fuel Gain vs Coolant Temp](#0x63e4-map-fall-fuel-gain-vs-coolant-temp) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium, carried from the P30 type |
| `0x63F2` | [MAP Fall Fuel Gain vs Coolant Temp (Automatic)](#0x63f2-map-fall-fuel-gain-vs-coolant-temp-automatic) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium, carried from the P30 type |
| `0x6400` | [MAP Rise Fuel Gain vs Coolant (Above 2000 rpm, Automatic)](#0x6400-map-rise-fuel-gain-vs-coolant-above-2000-rpm-automatic) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium |
| `0x640E` | [MAP Rise Fuel Gain vs Coolant (Above 2000 rpm)](#0x640e-map-rise-fuel-gain-vs-coolant-above-2000-rpm) | µs per kPa (shown = stored x 1.6 / 0.36105) | Medium |
| `0x641C` | [Cranking Fuel vs Coolant Temperature](#0x641c-cranking-fuel-vs-coolant-temperature) | ms (shown = stored x 0.0032) | Hand-named, read from the code |
| `0x643B` | [Cranking Fuel Factor vs Barometric Pressure](#0x643b-cranking-fuel-factor-vs-barometric-pressure) | (shown = stored / 128) | High, carried from the P30 type |
| `0x64B5` | [Fuel Trim by Adjustment Input](#0x64b5-fuel-trim-by-adjustment-input) | (shown = stored / 32768) | Medium, carried from the P30 type |
| `0x6DD7` | [MAP Sensor Failure Substitute MAP vs Throttle](#0x6dd7-map-sensor-failure-substitute-map-vs-throttle) | kPa (shown = stored x 0.36105 + 11.43) | High, carried from the P30 type |
| `0x6DDB` | [Substitute Coolant Temperature While Cranking](#0x6ddb-substitute-coolant-temperature-while-cranking) | °C (temperature byte) | High, carried from the P30 type |
| `0x78B1` | [Coolant Fuel Correction MAP Blend Points](#0x78b1-coolant-fuel-correction-map-blend-points) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x78BD` | [Coolant Fuel Correction (Open Loop, Mid Load)](#0x78bd-coolant-fuel-correction-open-loop-mid-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x78CB` | [Coolant Fuel Correction (Closed Loop, Mid Load)](#0x78cb-coolant-fuel-correction-closed-loop-mid-load) | (shown = stored / 64) | Hand-named, read from the code |
| `0x791F` | [Cranking Fuel Fast-Cranking Factor vs Coolant](#0x791f-cranking-fuel-fast-cranking-factor-vs-coolant) | (shown = stored / 128) | Hand-named, read from the code |
| `0x7923` | [Cranking Fuel Fast-Cranking Point vs Coolant](#0x7923-cranking-fuel-fast-cranking-point-vs-coolant) | RPM (shown = 7324.22 / stored) | Hand-named, read from the code |
| `0x7DE3` | [Cranking Coolant Fuel Correction Multiplier](#0x7de3-cranking-coolant-fuel-correction-multiplier) | (shown = stored / 128) | Hand-named, read from the code |

## 0x6106 Injection Timing Position by Coolant and Vacuum

- Shape: grid, 2 x 3 bytes
- Units: ° crank (shown = stored x 30)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 6 bytes: crank position count (0..11, the units of position table 6CEA) at which injection is timed to end. Bytes 0-2 for cold coolant (0C1h &gt;= AEh), 3-5 warmer; within each: high manifold vacuum, medium, low (0A6h against 70h/77h and 30h/38h). Carried from the table at 0x601C of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's. Values shown as stored. Shown in crank degrees: the crank position count runs 0 to 23 over two revolutions, 30 degrees a count.

Code: 200D-2039 build the index from coolant 0C1h and vacuum 0A6h; 203A reads the byte into r6; 2050-2069 divide the pulse width (3ACh x 5/4) by the crank interval 12Eh and 5C59 subtracts that from the table value to get the injection start position 133h, which the injection interrupt compares with tbl\_6CEA at 055E-0562. That the value is the end of injection is inferred from that subtraction.

## 0x610C MAP Prediction Delta Dead Band and Limit

- Shape: grid, 2 x 2 bytes
- Units: kPa per sample (shown = stored x 0.36105)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 2 words: word 0 for rising MAP, word 1 for falling MAP. Low byte = smallest MAP delta (0A8h, MAP code steps per sample) that is predicted at all, high byte = largest delta used. Stock 04h and 20h for both. Carried from the table at 0x6022 of the P30 type, whose code this was read from (the tables were paired by code 10, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 0962..0984: X1 = tbl\_6022 (+2 when 21Bh.4 is clear, MAP falling); LC A,[X1] ; CMPB A,r0 with r0 = 0A8h: at or below the low byte 0A7h is the unpredicted MAP (097C); LB A,ACCH then caps r0 at the high byte before the gain from tbl\_6026 is applied.

## 0x6110 MAP Prediction Gain (Rising, Falling) by MAP Band

- Shape: grid, 3 x 2 bytes
- Units: (shown = stored / 16)
- Confidence: High, carried from the P30 type

Read at 0x0990: two bytes per band of the MAP code 0BDh (B0h and up, 40h and up, below), the second while the pressure falls. Values: 3 pairs of gain bytes (rising, falling), gain = byte / 16: pair 0 for previous MAP 0A5h &gt;= B0h, pair 1 for 40h..AFh, pair 2 below 40h. Stock 40h (x4) rising, 30h (x3) falling in all bands. Carried from the table at 0x6026 of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's.

Code: 095D..098E: DP = tbl\_6026 advanced by 2 per band on 0A5h (CMPB #0B0h, #040h) and by 1 when MAP is falling (21Bh.4 clear); LCB A,[DP] ; MULB with the limited MAP delta r0 ; four SRL. 0993..09A9 adds (rising) or subtracts (falling) the product to the current MAP 235h and stores it in 0A7h, the MAP code used for the fuel column. Skipped below the start rpm (21Ah.2 clear), with SCS on or MAP faults.

## 0x611E Coolant Fuel Correction (Open Loop, Light Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature. 1.00 changes nothing; more is richer. This ROM blends three curves by manifold pressure, in open loop and again in closed loop: a light-load, a mid-load and a high-load one, between the three pressures of Coolant Fuel Correction MAP Blend Points (0x1E6C to 0x1ED6, 0x7843 to 0x7882). This is the light-load curve of open loop (kept in 16Ah).

## 0x612C Coolant Fuel Correction (Open Loop, High Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at high manifold pressure in open loop (kept in 16Bh). It also decides whether the Open Loop Enrichment Map is used: at 0x7BF1 the map's enrichment is dropped whenever it is smaller than this correction, so the engine gets the larger of the two, not both. After the start this value fades towards the Coolant Fuel Correction (Open Loop, High Load, Settled) curve (0x1EB9 to 0x1ECC).

## 0x613A Coolant Fuel Correction (Closed Loop, Light Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at light load in closed loop (kept in 16Ch).

## 0x6148 Coolant Fuel Correction (Closed Loop, High Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at high manifold pressure in closed loop (kept in 16Dh).

## 0x6156 Transient Fuel Coolant Multiplier

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Multiplier by coolant temperature on the extra fuel given when the throttle opens (kept in 181h, used at 0x1377). 1.00 changes nothing. It is not part of the coolant fuel correction itself.

## 0x6164 Coolant Fuel Correction (Open Loop, High Load, Settled)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

The level the high-load open-loop coolant correction fades to: the difference between that curve and this one is cut by a fortieth on each pass once the conditions at 0x1E94 to 0x1EB7 hold (kept in 16Fh; 0x1EB9 to 0x1ECC, 0x7863).

## 0x6172 Intake Air Temperature Fuel Correction

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: (shown = stored / 32768)
- Confidence: Hand-named, read from the code

Fuel multiplier by intake air temperature. 1.00 changes nothing; more is richer.

## 0x6187 After-Start Enrichment Decay Rates (Manual)

- Shape: grid, 1 x 4 words
- Units: per firing (shown = stored / 2097152)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 4 little-endian words, each an 8.8 fixed-point amount subtracted per pass from the after-start factor 160h (2000h = 1.0): word 0 while above the first level 162h, word 1 while above the second level 164h, word 2 below that when intake air is cool (0C0h &gt;= 48h), word 3 below that when intake air is hot. Carried from the table at 0x608F of the P30 type, whose code this was read from (the tables were paired by code 4, order); the RAM addresses named are that ROM's. Values shown as stored. Shown as the step taken off the after-start factor (172h, 2000h = 1.00) on each pass of the engine calculation, once per firing; the word is 256 times finer than the factor, its low byte coming off the fraction byte 171h (0x1655 to 0x165A).

Code: 1513 selects it when the automatic flag 116h.3 is clear; 1522-153F pick the word by 160h against 162h/164h and by IAT 0C0h; 1540-1552 subtract it from 160h:15Fh until 2000h, and 1575 stores the factor in 14Ah, multiplied into the pulse at 1D66. The start value comes from the coolant table 60A7 at 149F (eCtune PostfuelTable).

## 0x618F After-Start Enrichment Decay Rates (Auto, Park/Neutral)

- Shape: grid, 1 x 4 words
- Units: per firing (shown = stored / 2097152)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 4 little-endian 8.8 fixed-point words, same layout as the manual table. Carried from the table at 0x6097 of the P30 type, whose code this was read from (the tables were paired by code 4, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: 1519 selects it when 116h.3 (automatic) is set and input flag 111h.5 is set; used by 1522-1552 exactly as the manual table. That 111h.5 set means park/neutral comes from the pgmfi.org wiki (A/T gear position input), not from this code. Identical to the manual table in stock.

## 0x619F After-Start Fuel vs Coolant Temperature

- Shape: curve, 8 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: (shown = stored / 1024)
- Confidence: Hand-named, read from the code

Extra fuel just after the engine starts, by coolant temperature. A bigger number is more fuel; the scale is CROME's (stored value / 1024).

## 0x622F Open Loop MAP Threshold vs RPM

- Shape: curve, 8 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High, carried from the P30 type

Values: MAP code threshold (kPa = code x 0.36105 + 11.43); the code lowers it by the barometric offset 16Eh, or by 20h when the coolant is very hot. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x6122 of the P30 type, whose code this was read from (the tables were paired by code 4, order); the RAM addresses named are that ROM's.

Code: 15BD-15C7 looks it up with 12Dh (15C0 also compares the rpm with its 1000 rpm breakpoint byte at +0Ch for flag 127h.3); 15CC-15EF subtract the offsets, 1619-1623 compare with MAP 12Ch into 128h.3 with 8 counts of hysteresis; 16AC-16FF use that flag to leave closed loop and apply the enrichment factor 152h.

## 0x623F Open Loop MAP Threshold Altitude Offset

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: MAP code subtracted from the threshold (0 at EEh, 30h at A0h). Breakpoints: barometric sample (0A4h), 2 points, clamped. Carried from the table at 0x6132 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3FD2..3FD8 VCAL 2 on 0A4h, stored in 16Eh; 15E6 and 15FA subtract it from the rpm curves tbl\_6122 and tbl\_6136, whose result is compared with MAP 12Ch at 1605 (flag 128h.5, feeding the 16A3..16C7 choice of the open-loop fuel factor).

## 0x6243 Open Loop MAP Threshold vs RPM (High RPM, Delayed)

- Shape: curve, 8 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Medium, carried from the P30 type

Values: MAP code threshold (kPa = code x 0.36105 + 11.43), lowered by the barometric offset 16Eh. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x6136 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 15F6 uses it instead of the main threshold only when option flag 116h.1 is set, rpm is above about 3900 (127h.0), coolant is not hot (127h.2) and 118h.6 is clear; 1600-1616 compare it with MAP 12Ch into 128h.4/128h.5, which run the delay counters 185h-187h at 162D-1670 and gate enrichment at 16BE. Identical to the main table in stock; what 118h.6 stands for was not traced.

## 0x6253 Open Loop Enrichment Coolant Multiplier

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: Medium

Values: factor byte / 128 (80h = 1.0 cold, 8Bh = 1.086 hot), multiplied into the Open Loop Enrichment Map value (17Fh, used at 0x1832). Breakpoints: coolant temperature (0D9h), 6 points.

Code: Same table as the P30 type's 6146 (same bytes; the align file's pairing of 6146 with 625Fh is wrong). 462D-463C: LB A,0D9h ; MOV X1,#tbl\_6253 ; CMPCB A,2[X1] ; MB 219h.5,C (hot flag from the breakpoint 1Fh at 6255h) ; CAL 5839 (pair interpolation) ; STB A,17Fh. 1832-183F multiplies the map-derived factor by 17Fh / 128 (MULB, SLLB, ROLB) on the way to the open-loop fuel factor. A 6-pair curve, not plain data.

## 0x625F Full Throttle TPS Threshold vs RPM (Exit)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V (shown = stored x 5 / 256)
- Confidence: High, carried from the P30 type

Values: throttle position threshold, same units as throttle byte 0B9h. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x6152 of the P30 type, whose code this was read from (the tables were paired by code 8, bytes 100%); the RAM addresses named are that ROM's.

Code: 15AB selects it while the full-throttle flag 127h.6 is set; VCAL 0 at 15B4, compared with throttle 0B9h at 15B5, result back to 127h.6. That flag forces the open-loop enrichment path at 16A9-16C9. The base ROM of eCtune has the same pair at 161C-1628 (CloseLoopParamB).

## 0x626B Full Throttle TPS Threshold vs RPM (Enter)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V (shown = stored x 5 / 256)
- Confidence: High, carried from the P30 type

Values: throttle position threshold, same units as throttle byte 0B9h. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x615E of the P30 type, whose code this was read from (the tables were paired by code 8, bytes 100%); the RAM addresses named are that ROM's.

Code: 15B1 selects it while the full-throttle flag 127h.6 is clear (higher values than the exit table, so the pair is a hysteresis); VCAL 0 at 15B4, compared with 0B9h at 15B5, result to 127h.6, used at 16A9. eCtune CloseLoopParamA is the same table (read at its 1622).

## 0x6277 Open Loop Enrichment Knock Multiplier vs RPM (Low Cam)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Read at 0x185A by low-cam rpm code 133h while flag 127h.1 is clear. Values: fuel factor, byte / 128 (stock all 80h = 1.0), multiplied into the open-loop enrichment only while the knock retard 246h is 0Ch (3 degrees) or more (0x1840 to 0x186A). Breakpoints: engine speed (low-cam rpm code 133h), 6 points.

Code: Same table as the P30 type's 616A (hint confirmed). 1858-1872: LB A,133h ; MOV X1,#tbl\_6277 kept when the high-cam flag 127h.1 is clear ; CAL 5839 ; MOVB r0,r2 ; MULB ; SLLB ; ROLB multiplies the factor r2 (map value x coolant multiplier 17Fh, 1832-183F) by it / 128, clamped to FFh and limited to 56h at 1874. A 6-pair curve, not plain data.

## 0x6283 Open Loop Enrichment Knock Multiplier vs RPM (High Cam)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Read at 0x1862 by the linear rpm code 0C2h while flag 127h.1 is set. Values: fuel factor, byte / 128 (stock all 80h = 1.0), multiplied into the open-loop enrichment only while the knock retard 246h is 0Ch (3 degrees) or more (0x1840 to 0x186A). Breakpoints: engine speed (linear rpm code 0C2h, 35.21 rpm per step), 6 points.

Code: Same table as the P30 type's 6176 (hint confirmed). 185D-1862: with the high-cam flag 127h.1 set, LB A,0C2h ; MOV X1,#tbl\_6283 ; then the same CAL 5839 and multiply at 1865-1872 as 6277h. A 6-pair curve, not plain data.

## 0x628F Decel Lean-Out Entry RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: low-cam rpm code (A0h cold, 5Bh hot). Breakpoints: coolant temperature (0D9h).

Code: Same table as the P30 type's 6182 (same bytes; the align file paired 6182 with 645Bh, which is wrong). 460A-4623: MOV X1,#tbl\_629d (exit, already named) ; MOV X2,#tbl\_628f, kept when 216h.3 is clear (manual) ; CAL 5839 on 0D9h for X1 then X2 (461B, 4623); the pair is stored as the word 1A8h, entry in the high byte (P30 3F0B-3F20). The lean-out reading is carried from the P30 type. Placeholder input is right.

## 0x629D Decel Lean-Out Exit RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: low-cam rpm code (8Eh cold, 3Eh hot). Breakpoints: coolant temperature (0C1h). Carried from the table at 0x6190 of the P30 type, whose code this was read from (the tables were paired by order, bytes 93%); the RAM addresses named are that ROM's.

Code: 3F0B/3F1A VCAL 0, low byte of word 1EAh (5FBC); 18F5 loads it when flag 123h.5 (reduction active) is set, 5A5E compares it with 12Dh; above it 1919 sets fuel factor 154h to F3h (DAh automatic), applied as x 154h / 256 at 1D08. Manual (216h.3 clear). Calling the reduction a decel lean-out is my reading.

## 0x62AB Decel Lean-Out Entry RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x619E of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: Same use as 6182 (1EBh, 18FC); 3F17 selects it when 216h.3 is set.

## 0x62B9 Decel Lean-Out Exit RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x61AC of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: Same use as 6190 (1EAh, 18F5); 3F14 selects it when 216h.3 is set.

## 0x62C7 Individual Cylinder Fuel Trim

- Shape: grid, 1 x 4 bytes
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

Fuel multiplier for each injector: the injector time is multiplied by byte / 128 (0x2280), so 1.000 changes nothing and more is richer. Used only while the switch Individual Cylinder Fuel Trim Enable (60F8) is on; the factory ROM has it off. CROME shows these bytes the other way round (2 - byte / 128), which the code does not bear out.

## 0x62CB Barometric Fuel Correction Gain

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: % (shown = stored / 5.12)
- Confidence: High, carried from the P30 type

Values: gain byte (0 at F8h and above, 32h at 90h and below). Breakpoints: barometric sample (0A4h). Carried from the table at 0x61BE of the P30 type, whose code this was read from (the tables were paired by order, bytes 92%); the RAM addresses named are that ROM's. Values shown as stored. Shown as the percentage of fuel added, before the gain by MAP: the correction is B / 512 of the fuel times that gain.

Code: 3FC2..3FC8 VCAL 0 on 0A4h, stored in 156h; 1C99..1CB6 multiplies it by the MAP curve tbl\_61ca and adds 200h to form the fuel multiplier word 14Eh used at 1D31. eCtune has a BaroFuelTable (stride 2). Placeholder input is right.

## 0x62D7 Barometric Fuel Correction Gain vs MAP

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: x (shown = 1 + stored / 128)
- Confidence: High

Values: gain on the barometric correction, gain = (128 + byte) / 128 (stock 00h from code 70h up, 15h at 50h, 26h at 30h, E0h at 10h, FFh at 00h). Breakpoints: MAP code 132h, 6 points. Values shown as stored. Shown as the gain itself, (128 + byte) / 128.

Code: Same table as the P30 type's 61CA (by order, between 62CBh and 62E3h; similar bytes). 1ED8-1EF7: LB A,132h ; MOV X1,#tbl\_62d7 ; CAL 5839 ; ADD A,#80h ; multiplied by the barometric factor 169h (table 62CBh) ; SLL / ROL ; ADD A,#200h ; ST A,160h, a fuel factor of the pulse calculation. The scaling differs from the P30 type (there 1 + byte / 512). Placeholder gave no input: it is MAP.

## 0x62E3 Injector Dead Time vs Battery Voltage

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: battery voltage, V)
- Units: ms (shown = stored x 0.0032)
- Confidence: High, carried from the P30 type

Values: word added to the injector pulse width, timer ticks (64h at FFh, 280h at 54h and below). Breakpoints: battery voltage (0C3h). Carried from the table at 0x61D6 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 414C..4152 VCAL 1 on 0C3h, word stored in 13Ch; added to the computed pulse width at 140E, 1EFD and 1F9B. eCtune InjectorBatteryOffsetTable (3 bytes per entry) is the same shape. Placeholder input is right.

## 0x62F8 Acceleration Enrichment vs Throttle Opening Rate (Pulling Away)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x62FE Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x6304 Acceleration Enrichment vs Throttle Opening Rate (Below 1600 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x630A Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x6310 Acceleration Enrichment vs Throttle Opening Rate (1600 to 2400 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x6316 Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x631C Acceleration Enrichment vs Throttle Opening Rate (2400 to 3600 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x6322 Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x6328 Acceleration Enrichment vs Throttle Opening Rate (Above 3600 rpm, After Fuel Cut)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: (shown = stored / 1024)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 6 bytes, each a two-point curve for VCAL 3: rate high, amount word at high, rate low, amount word at low. Amount x base pulse 1E4h / 1024 = added fuel. Entry 0: pulling away from idle below 5 km/h; entries 1/2: below rpm code 66h; 3/4: 66h..8Ch; 5/6: 8Dh..B3h; 7/8: B4h and above; the second of each pair applies just after a decel fuel cut (126h.4). Breakpoints: throttle opening rate (TPS change 0BDh, or long-term change 0BEh). Carried from the table at 0x61EB of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 94%); the RAM addresses named are that ROM's.

Code: 1303-132C builds the entry offset in 172h from 118h.1, road speed 0B4h, 126h.4 and rpm code 12Dh; 1332 adds it to the table, VCAL 3 at 1337 with the TPS rate in r0 (set 12B5/12BD), CAL 50B1 scales by 1E4h and 13CA stores the enrichment in 13Ah, added to the pulse at 1EEC-1F01. The tip-in code of eCtune's base ROM (13xx) has the same shape.

## 0x632E Acceleration Enrichment Decay Thresholds and Rate

- Shape: grid, 9 x 3 words
- Units: per column: Fast decay above (ms): ms; Medium decay above (ms): ms; Final decay (ms per firing): ms
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 entries of 3 little-endian words, same entry selection as the acceleration enrichment table: word 0 = level above which the enrichment drops 100 per pass, word 1 = level above which it drops 75 x coolant factor 1E6h, word 2 = final decay rate, multiplied by coolant factor 1E8h. Units are those of the enrichment word 13Ah. Carried from the table at 0x6221 of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown in milliseconds of injector time (3.2 us per count): the enrichment level is added to the pulse as it stands. Above the first level it falls 100 counts (0.32 ms) per firing, between the two levels by the middle-band step, below the second by the final step times the lowest-band factor.

Code: 1377-13B7: when no new tip-in, 13Ah is compared with word 0 (1387) and word 1 (1392) of the entry at 6221 + 172h and reduced by 100, by 75 x 1E6h (13A4) or by word 2 x 1E8h (1395-139C), never below the threshold just crossed; result back to 13Ah at 13CA.

## 0x6364 Tip-In Fuel Decay Rate vs Coolant Temperature (Middle Band)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms per firing (shown = stored x 75 / 256 x 0.0032)
- Confidence: Medium

Values: 6 triplets (coolant byte, word): decay step factor, 004Dh cold to 0100h hot. Breakpoints: coolant temperature (0D9h). Values shown as stored. The acceleration enrichment falls by 4Bh x this / 256 injector counts per firing while it is between words 1 and 0 of Acceleration Enrichment Decay Thresholds and Rate (0x1499); shown as that step in milliseconds of injector time.

Code: Same table as the P30 type's 6257 (same bytes; the hints 6050 and 653A are wrong). 46B5-46BA: LB A,r2 (0D9h) ; MOV X1,#tbl\_6364 ; VCAL 0 (the triplet lookup of this ROM) ; stored to 186h, which 1499 loads into er0 for the decay of the throttle-opening enrichment 142h (P30 1E6h at 13A4). Placeholder input is right.

## 0x6376 Tip-In Fuel Decay Rate vs Coolant Temp (Lowest Band)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: x (shown = stored / 256)
- Confidence: Medium

Values: bytes 0-17: 6 triplets (coolant byte, word), word multiplier of the decay step (4Dh cold, 100h hot). Bytes 18-29 (6388h-6393h) are not part of it: they are the first two 6-byte entries (rpm code below 8Dh; gear 3 and up, then gear 1-2) of the Throttle Closing Fuel Reduction table named at 6394h. Breakpoints: coolant temperature (0D9h). Values shown as stored. A factor on word 2 of Acceleration Enrichment Decay Thresholds and Rate, the step per firing below word 1 (0x147F); 1.00 keeps it whole.

Code: Same table as the P30 type's 6269 (same bytes). 46BD-46C3: LB A,0D9h ; MOV X1,#tbl\_6376 ; VCAL 0 ; stored to 188h, loaded at 147F and multiplied with the entry of table 632Eh (P30 1E8h at 1395). Tail: 143C-1454 MOV X1,#tbl\_6394 ; +6 when gear 251h is below 3 ; SUB X1,#0Ch when rpm code 133h is below 8Dh ; VCAL 2, so that table really starts at 6388h and the item at 6394h holds only its last two entries.

## 0x6388 Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, Below 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High, carried from the P30 type

The entry for low-cam rpm code under 8Dh in gear 3 and up (0x143C to 0x1454: the table address less 0Ch, plus 6 below gear 3). Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Carried from the table at 0x627B of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

## 0x638E Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, Below 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High, carried from the P30 type

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Carried from the table at 0x627B of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

## 0x6394 Throttle Closing Fuel Reduction vs Closing Rate (Gear 3 and Up, From 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High, carried from the P30 type

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Carried from the table at 0x627B of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

## 0x639A Throttle Closing Fuel Reduction vs Closing Rate (Gear 1-2, From 2400 rpm)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: throttle fall per firing, V per firing)
- Units: x (shown = stored / 256)
- Confidence: High, carried from the P30 type

Values: 4 entries of 6 bytes (VCAL 3 two-point: rate high, word at high, rate low, word at low). Low byte of the result = fuel factor / 256, 00 (from word 0100h) = no reduction. Entry 0: gear 3 and up, rpm code below 8Dh; 1: gear 1-2, below 8Dh; 2: gear 3 and up, 8Dh and above; 3: gear 1-2, 8Dh and above. Breakpoints: throttle closing rate (TPS change 0BDh/0BEh). Carried from the table at 0x627B of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Values shown as stored.

Code: 1346-1365 needs rpm code 12Dh &gt;= 66h, closing flag 124h.1 and 11Bh.3, picks the entry by current gear 24Fh (&lt; 3 adds 6) and rpm (&gt;= 8Dh adds 12); VCAL 3 at 136A, low byte to 155h at 13BA, which multiplies the correction factor at 1D13-1D1C and recovers by 3 per pass at 1373. The base ROM of eCtune reads its tip-out table the same way at 1357-136F.

## 0x63A0 Tip-In Fuel Barometric Factor

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: (shown = stored / 128)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: factor byte (80h at E3h and above, 40h at BDh and below). Breakpoints: barometric sample (0A4h), 2 points, clamped. Carried from the table at 0x6293 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3FCA..3FD0 VCAL 2 on 0A4h, stored in 171h; 129A multiplies 170h by it, then by 16Fh (coolant curve 606C) and 14Ch (intake air curve 607A), giving 1E4h, the scale used by 50B1 for transient fuel (1EA2). Layout: x high, y, x low, y.

## 0x63A4 Fuel Resume Enrichment RPM Drop Threshold vs RPM

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: µs per rev over 3 samples (shown = stored x 32)
- Confidence: High, carried from the P30 type

Values: word: change of crank period over three samples (0B0h, timer counts) above which extra fuel is added after a decel fuel cut. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x62A3 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as the change of the time of one revolution over three samples (32 us per period count).

Code: For 4 passes after a fuel cut ends (counter 17Dh, 1E53-1E87) 1E7C-1E7F look it up with 12Dh (VCAL 1) and 1E80 compares it with 0B0h (computed at 0789-0791); if rpm is falling (11Bh.7 clear) faster than the threshold, 1E8D-1EA2 add 250/1024 or 125/1024 of the base pulse as 142h, added to the pulse at 1F01.

## 0x63C8 MAP Rise Fuel Gain vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium, carried from the P30 type

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x62C7 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: Same use as 62D5 (173h, 5B5D, 1DBA); 4021 selects it when the automatic flag 216h.3 is clear.

## 0x63D6 MAP Rise Fuel Gain vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium, carried from the P30 type

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x62D5 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: 401B..4025 VCAL 0, stored in 173h; 5B5D loads it below rpm code 80h (2000 rpm) when MAP is rising (11Bh.5), 1DB4..1DC6 multiplies it by min(0A9h, 18h) and stores 13Eh. Kept when 216h.3 is set (401E). Above 2000 rpm the curve in code at 5B80/5B8E (1EEh) is used instead.

## 0x63E4 MAP Fall Fuel Gain vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium, carried from the P30 type

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x62E3 of the P30 type, whose code this was read from (the tables were paired by code 4, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: Same use as 62F1 (174h, 1DAF); 402E selects it when 216h.3 is clear. Input is coolant temperature (r2 = 0C1h).

## 0x63F2 MAP Fall Fuel Gain vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium, carried from the P30 type

Values: gain byte multiplying the MAP change 0A9h. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x62F1 of the P30 type, whose code this was read from (the tables were paired by code 4, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: 4028..4032 VCAL 0 (input is r2 = 0C1h, which the placeholder lacked), stored in 174h; 1DAF loads it when MAP is falling (11Bh.5 clear), x min(0A9h, 10h), then VCAL 7 at 1DC2 (taken to be a negation), stored in 13Eh. Kept when 216h.3 is set (402B).

## 0x6400 MAP Rise Fuel Gain vs Coolant (Above 2000 rpm, Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium

Values: gain byte multiplying the MAP change 0C1h (limited to 18h): 80h cold to 10h hot. Breakpoints: coolant temperature (0D9h), 7 points. Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: Not a table of the P30 type (there the gain above 2000 rpm is a curve inside the code at 5B80). 46A7-46B3: MOV X1,#tbl\_6400 kept when 216h.3 (automatic) is set ; CAL 5839 on 0D9h ; STB A,18Dh. 1FE2-2006: with MAP rising (123h.5) r0 = 18Dh when rpm code 133h is 80h or more (18Bh from 63C8h/63D6h below that) ; MULB with min(0C1h,18h) ; SRL ; ST A,146h, the transient fuel term. Placeholder input is right.

## 0x640E MAP Rise Fuel Gain vs Coolant (Above 2000 rpm)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: µs per kPa (shown = stored x 1.6 / 0.36105)
- Confidence: Medium

Values: gain byte multiplying the MAP change 0C1h (limited to 18h): 80h cold to 08h hot. Breakpoints: coolant temperature (0D9h), 7 points. Values shown as stored. Shown as microseconds of injector time per kPa of MAP change over three firings: gain x change / 2 injector counts of 3.2 us, the change capped at 8.7 kPa rising and 5.8 kPa falling.

Code: Manual partner of 6400h: 46AA-46AD select it when 216h.3 is clear; same use (CAL 5839 at 46B0, 18Dh, 1FE2-2006, 146h). Not a table of the P30 type.

## 0x641C Cranking Fuel vs Coolant Temperature

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms (shown = stored x 0.0032)
- Confidence: Hand-named, read from the code

Injector time while the starter turns the engine, by coolant temperature.

## 0x643B Cranking Fuel Factor vs Barometric Pressure

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: two-point curve (VCAL 2: baro high, factor, baro low, factor), factor = byte / 128. Stock: 80h at E3h and above, 5Ah at A7h and below. Breakpoints: barometric sample 0A4h. Carried from the table at 0x631B of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 13E2-13E8 looks it up with 0A4h while cranking and stores 152h; 13EA-13F2 multiplies it into the cranking pulse together with 153h and 138h.

## 0x64B5 Fuel Trim by Adjustment Input

- Shape: grid, 2 x 6 words
- Units: (shown = stored / 32768)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 12 words, factor / 32768 (7852h = 0.94 .. 87AEh = 1.06): words 0..5 indexed by input / 48 above the rpm gate, words 6..11 by the folded remainder (input mod 48, mirrored on odd steps, / 9) below it. Carried from the table at 0x638B of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 4079..40A8: analog input 3C2h (wiki 'unused analog input'; F0h and above read as 76h) is split by DIVB 30h; 223h.1 (rpm code above AAh/B0h, about 3400 rpm) picks the half; the word goes to 150h and multiplies the fuel at 1D2B. Bypassed (8000h, input used as ignition trim 241h instead) when bit 1 of option 6000 is set; stock 6000 = 0.

## 0x6DD7 MAP Sensor Failure Substitute MAP vs Throttle

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: MAP code (same scale as 235h/0A7h, kPa = code x 0.36105 + 11.43): F0h at throttle 60h, 70h at throttle 20h, clamped outside (VCAL 2 layout: x high, y, x low, y). Breakpoints: throttle position (0B9h, high byte of the throttle sample), two points: 60h and 20h. Carried from the table at 0x6B1B of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 0843..084F: when 212h.2 (code 3 stored) or 212h.4 (code 5 stored) is set the MAP sample is skipped and LB A,0B9h ; MOV X1,#tbl\_6b1b ; VCAL 2 supplies the MAP value that goes to 12Ch/235h (0869..086B) and the delta 0A8h. Not a general curve: 4 bytes, 2 points.

## 0x6DDB Substitute Coolant Temperature While Cranking

- Shape: grid, 1 x 5 bytes
- Units: °C (temperature byte)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 5 coolant temperature sensor bytes, indexed by countdown timer 2BAh / 20 (index 4 first, 28h hot, down to index 0, DFh cold). Carried from the table at 0x6B1F of the P30 type, whose code this was read from (the tables were paired by code 4, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3BA3..3BB4: with the coolant sensor fault stored (212h.5) and the engine cranking (217h.5) 2BAh (loaded with 63h at 3A42) is divided by 14h, the byte is read and written to 0C1h; when running the fixed value 3Bh is used instead (3BB8).

## 0x78B1 Coolant Fuel Correction MAP Blend Points

- Shape: grid, 4 x 3 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The three manifold pressures (MAP code 132h) between which the light-load, mid-load and high-load coolant fuel curves are blended (0x1E79 to 0x1E8E, 0x7843 to 0x7882): at the high point and above the High Load curve is used alone, between the high and mid points it is blended with the Mid Load curve, between the mid and low points the Mid Load curve with the Light Load one. While the high-load correction is still fading to its settled level, only the high and low points are used (0x7863). Among the instructions (0x78B1) in the ROM with number 304.

## 0x78BD Coolant Fuel Correction (Open Loop, Mid Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at mid load in open loop, blended with the light-load and high-load curves by manifold pressure (0x7884 to 0x788D, kept in 1FEh). 1.00 changes nothing. Among the instructions (0x78BD) in the ROM with number 304.

## 0x78CB Coolant Fuel Correction (Closed Loop, Mid Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Hand-named, read from the code

Fuel multiplier by coolant temperature at mid load in closed loop (0x788F to 0x7896, kept in 1FFh). 1.00 changes nothing. Among the instructions (0x78CB) in the ROM with number 304.

## 0x791F Cranking Fuel Fast-Cranking Factor vs Coolant

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

Multiplier on the cranking fuel when the engine cranks fast, by coolant temperature (two points, 0x790B to 0x7910). The multiplier runs from this value, with the crank period's high byte (0C5h) at or below Cranking Fuel Fast-Cranking Point vs Coolant, up to 1.00 at 30h (about 150 rpm) and slower (0x7911 to 0x791C, kept in 164h and applied to the cranking fuel at 0x14E8). Among the instructions (0x791F) in the ROM with number 304.

## 0x7923 Cranking Fuel Fast-Cranking Point vs Coolant

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (shown = 7324.22 / stored)
- Confidence: Hand-named, read from the code

The crank period high byte (0C5h; rpm = 1875000 / (value x 256), so 12h is about 400 rpm) at and below which Cranking Fuel Fast-Cranking Factor applies in full, by coolant temperature (two points, 0x7904 to 0x790A). Shown as stored. Among the instructions (0x7923) in the ROM with number 304. Shown as engine speed: the byte is the high byte of the crank period, rpm = 1875000 / (256 x byte).

## 0x7DE3 Cranking Coolant Fuel Correction Multiplier

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

While the engine is cranking or stalled (flag 217h.5), the fuel factor 182h is the high-load open-loop coolant correction (16Bh) multiplied by this value / 128, and never less than 1.00 (0x1352, 0x7DD5 to 0x7DE0, 0x135F to 0x1370). Among the instructions (0x7DE3) in the ROM with number 304.

Back to [[P28 type tables|P28-type-tables]].
