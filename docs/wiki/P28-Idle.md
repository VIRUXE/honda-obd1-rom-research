# P28 type: Idle

The 61 items of the category "Idle" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6829` | [Idle Valve Base Opening vs Coolant Temp (Manual)](#0x6829-idle-valve-base-opening-vs-coolant-temp-manual) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6844` | [Idle Valve Base Opening vs Coolant Temp (Automatic)](#0x6844-idle-valve-base-opening-vs-coolant-temp-automatic) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x685F` | [Idle Valve Opening While Cranking vs Coolant (Manual)](#0x685f-idle-valve-opening-while-cranking-vs-coolant-manual) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x687A` | [Idle Valve Opening While Cranking vs Coolant (Automatic)](#0x687a-idle-valve-opening-while-cranking-vs-coolant-automatic) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6895` | [After-Start Idle Valve Base Opening vs Coolant (Manual)](#0x6895-after-start-idle-valve-base-opening-vs-coolant-manual) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x68B0` | [After-Start Idle Valve Base Opening vs Coolant (Automatic)](#0x68b0-after-start-idle-valve-base-opening-vs-coolant-automatic) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x68CB` | [Idle Speed vs Coolant Temperature](#0x68cb-idle-speed-vs-coolant-temperature) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x68E0` | [Idle Speed vs Coolant Temperature (After Start)](#0x68e0-idle-speed-vs-coolant-temperature-after-start) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x6911` | [Off-Idle Engine Speed vs Coolant, Lower (After Start)](#0x6911-off-idle-engine-speed-vs-coolant-lower-after-start) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x691F` | [Off-Idle Engine Speed vs Coolant, Upper (After Start)](#0x691f-off-idle-engine-speed-vs-coolant-upper-after-start) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x692D` | [Idle Feedback Small Error Limit vs Target (Below Target)](#0x692d-idle-feedback-small-error-limit-vs-target-below-target) | per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev | High |
| `0x6949` | [Idle Feedback Small Error Limit vs Target (Above Target)](#0x6949-idle-feedback-small-error-limit-vs-target-above-target) | per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev | High |
| `0x6965` | [Idle Feedback High Speed Error Threshold vs Idle Target](#0x6965-idle-feedback-high-speed-error-threshold-vs-idle-target) | per column: Idle target (RPM): RPM; Error threshold (µs per rev): µs per rev | High |
| `0x6981` | [Idle Feedback Gains (Small RPM Error)](#0x6981-idle-feedback-gains-small-rpm-error) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | High, carried from the P30 type |
| `0x6987` | [Idle Feedback Gains (Large RPM Error)](#0x6987-idle-feedback-gains-large-rpm-error) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | High, carried from the P30 type |
| `0x698D` | [Idle Feedback Gains (After Start, RPM Above Target)](#0x698d-idle-feedback-gains-after-start-rpm-above-target) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium, carried from the P30 type |
| `0x6993` | [Idle Feedback Gains (Vehicle Moving or RPM High)](#0x6993-idle-feedback-gains-vehicle-moving-or-rpm-high) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium, carried from the P30 type |
| `0x6999` | [Idle Feedback Gains (Default)](#0x6999-idle-feedback-gains-default) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium, carried from the P30 type |
| `0x699F` | [Idle Feedback Gains (After Brake Release)](#0x699f-idle-feedback-gains-after-brake-release) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium, carried from the P30 type |
| `0x69A5` | [Idle Valve Open-Loop Air Addition vs Intake Air Temp](#0x69a5-idle-valve-open-loop-air-addition-vs-intake-air-temp) | % (shown = stored / 163.83) | Medium |
| `0x69B7` | [Idle Valve Open-Loop Air Addition vs Intake Temp (A/C On)](#0x69b7-idle-valve-open-loop-air-addition-vs-intake-temp-ac-on) | % (shown = stored / 163.83) | Medium |
| `0x69C9` | [Idle Learning Vacuum Threshold Offset vs Barometer](#0x69c9-idle-learning-vacuum-threshold-offset-vs-barometer) | kPa (shown = stored x 0.36105) | Medium, carried from the P30 type |
| `0x69CD` | [Idle Speed Drop Catch Speed vs Coolant Temperature](#0x69cd-idle-speed-drop-catch-speed-vs-coolant-temperature) | RPM (low-cam rpm code) | High, carried from the P30 type |
| `0x69DB` | [Idle Speed Drop Catch Minimum Drop Rate vs Coolant Temp](#0x69db-idle-speed-drop-catch-minimum-drop-rate-vs-coolant-temp) | µs per rev over 3 samples (shown = stored x 32) | High, carried from the P30 type |
| `0x69F0` | [Idle Speed Drop Catch Window vs Coolant Temperature](#0x69f0-idle-speed-drop-catch-window-vs-coolant-temperature) | ms (shown = stored x 10.24) | Medium |
| `0x69FE` | [Idle Speed Drop Catch Gain vs Coolant Temperature](#0x69fe-idle-speed-drop-catch-gain-vs-coolant-temperature) | % per ms (shown = stored x 100 / 16383 / 0.032) | High |
| `0x6A0C` | [Idle Speed Drop Catch Gain vs Coolant Temp (A/C On)](#0x6a0c-idle-speed-drop-catch-gain-vs-coolant-temp-ac-on) | % per ms (shown = stored x 100 / 16383 / 0.032) | High |
| `0x6A1A` | [Alternator Load Speed Factor (ELD, Idle Target Low)](#0x6a1a-alternator-load-speed-factor-eld-idle-target-low) | (shown = stored / 128) | High, carried from the P30 type |
| `0x6A26` | [Alternator Load Speed Factor (ELD, Idle Target Mid)](#0x6a26-alternator-load-speed-factor-eld-idle-target-mid) | (shown = stored / 128) | High, carried from the P30 type |
| `0x6A32` | [Alternator Load Speed Factor (ELD, Idle Target High)](#0x6a32-alternator-load-speed-factor-eld-idle-target-high) | (shown = stored / 128) | High, carried from the P30 type |
| `0x6A3E` | [Alternator Load Speed Factor (No ELD, Idle Target Low)](#0x6a3e-alternator-load-speed-factor-no-eld-idle-target-low) | (shown = stored / 128) | High, carried from the P30 type |
| `0x6A4A` | [Alternator Load Speed Factor (No ELD, Idle Target High)](#0x6a4a-alternator-load-speed-factor-no-eld-idle-target-high) | (shown = stored / 128) | High, carried from the P30 type |
| `0x6A56` | [Idle Valve Alternator Load Addition (ELD, Target Low)](#0x6a56-idle-valve-alternator-load-addition-eld-target-low) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6A68` | [Idle Valve Alternator Load Addition (ELD, Target Mid)](#0x6a68-idle-valve-alternator-load-addition-eld-target-mid) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6A7A` | [Idle Valve Alternator Load Addition (ELD, Target High)](#0x6a7a-idle-valve-alternator-load-addition-eld-target-high) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6A8C` | [Idle Valve Alternator Load Addition (No ELD, Target Low)](#0x6a8c-idle-valve-alternator-load-addition-no-eld-target-low) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6A9E` | [Idle Valve Alternator Load Addition (No ELD, Target High)](#0x6a9e-idle-valve-alternator-load-addition-no-eld-target-high) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6AB0` | [Idle Valve Alternator Load Addition Coolant Factor](#0x6ab0-idle-valve-alternator-load-addition-coolant-factor) | (shown = stored / 128) | High |
| `0x6ABA` | [Idle Valve A/C Addition vs Intake Air Temp (Automatic)](#0x6aba-idle-valve-ac-addition-vs-intake-air-temp-automatic) | % (shown = stored / 163.83) | High |
| `0x6AC9` | [Idle Valve A/C Addition vs Intake Air Temp (Manual)](#0x6ac9-idle-valve-ac-addition-vs-intake-air-temp-manual) | % (shown = stored / 163.83) | High |
| `0x6AD8` | [Idle Valve A/C Addition Speed Factor](#0x6ad8-idle-valve-ac-addition-speed-factor) | (shown = stored / 128) | High |
| `0x6B11` | [Dashpot Step vs Throttle Closing Rate (Automatic)](#0x6b11-dashpot-step-vs-throttle-closing-rate-automatic) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x6B17` | [Dashpot Step vs Throttle Closing Rate (Manual)](#0x6b17-dashpot-step-vs-throttle-closing-rate-manual) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x6B1D` | [Dashpot Maximum Opening vs Engine Speed](#0x6b1d-dashpot-maximum-opening-vs-engine-speed) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6B2C` | [Dashpot Minimum Opening vs Engine Speed (Manual)](#0x6b2c-dashpot-minimum-opening-vs-engine-speed-manual) | % (shown = stored / 163.83) | High |
| `0x6B3B` | [Dashpot Minimum Opening vs Engine Speed (Manual, A/C On)](#0x6b3b-dashpot-minimum-opening-vs-engine-speed-manual-ac-on) | % (shown = stored / 163.83) | High |
| `0x6B4A` | [Idle Valve Opening on Deceleration vs Speed (High Cam)](#0x6b4a-idle-valve-opening-on-deceleration-vs-speed-high-cam) | % (shown = stored / 163.83) | Medium |
| `0x6B62` | [Idle Valve Opening on Deceleration vs Speed (Low Cam)](#0x6b62-idle-valve-opening-on-deceleration-vs-speed-low-cam) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x6B7A` | [Idle Valve After-Start Air vs Coolant Temperature](#0x6b7a-idle-valve-after-start-air-vs-coolant-temperature) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6B8C` | [Idle Valve After-Start Air Decay Step (Fast)](#0x6b8c-idle-valve-after-start-air-decay-step-fast) | % per firing (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6B9E` | [Idle Valve After-Start Air Decay Step (Slow)](#0x6b9e-idle-valve-after-start-air-decay-step-slow) | % per firing (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6BB0` | [Idle Valve Air Addition vs Intake Air Temperature](#0x6bb0-idle-valve-air-addition-vs-intake-air-temperature) | % (shown = stored / 163.83) | Medium |
| `0x6BC2` | [Idle Valve Barometric Correction Factor](#0x6bc2-idle-valve-barometric-correction-factor) | (shown = stored / 128) | High, carried from the P30 type |
| `0x6BC6` | [Idle Valve Altitude Air Reference vs Coolant (Manual)](#0x6bc6-idle-valve-altitude-air-reference-vs-coolant-manual) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x6BE1` | [Idle Valve Altitude Air Reference vs Coolant (Automatic)](#0x6be1-idle-valve-altitude-air-reference-vs-coolant-automatic) | % (shown = stored / 163.83) | Medium, carried from the P30 type |
| `0x6BFC` | [Idle Valve Target Current vs Valve Command](#0x6bfc-idle-valve-target-current-vs-valve-command) | per column: Valve command (%): %; Target current (V at the sense input): V | High, carried from the P30 type |
| `0x6C1C` | [Idle Valve Current Sense Scale vs PWM On-Time](#0x6c1c-idle-valve-current-sense-scale-vs-pwm-on-time) | per column: On-time (µs): µs; Factor: stored/32768 | High, carried from the P30 type |
| `0x6CFC` | [Idle Ignition Correction vs Speed Error (Below Target)](#0x6cfc-idle-ignition-correction-vs-speed-error-below-target) | per column: Speed error (µs per rev): µs per rev; Correction (degrees): ° | High, carried from the P30 type |
| `0x6D0C` | [Idle Ignition Correction vs Speed Error (Above Target)](#0x6d0c-idle-ignition-correction-vs-speed-error-above-target) | per column: Speed error (µs per rev): µs per rev; Correction (degrees): ° | High, carried from the P30 type |
| `0x794D` | [Dashpot Step Gear Factor (Manual)](#0x794d-dashpot-step-gear-factor-manual) | (shown = stored / 128) | Hand-named, read from the code |
| `0x7E11` | [Idle Valve Base Opening Addition vs Coolant](#0x7e11-idle-valve-base-opening-addition-vs-coolant) | % (shown = stored / 163.83) | Hand-named, read from the code |

## 0x6829 Idle Valve Base Opening vs Coolant Temp (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x6643 of the P30 type, whose code this was read from (the tables were paired by code 4, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2B30 selects it when 216h.3 is clear (manual); same use as 665Eh: VCAL 1 with 0C1h at 2B38 stores 276h.

## 0x6844 Idle Valve Base Opening vs Coolant Temp (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x665E of the P30 type, whose code this was read from (the tables were paired by code 5, order); the RAM addresses named are that ROM's.

Code: 2B27 keeps it when 216h.3 (automatic) is set; VCAL 1 with 0C1h at 2B38 stores 276h, the base term of the valve command once the after-start phase is over (21Ah.0 set: 2EE7, 2FC2, 2E8D).

## 0x685F Idle Valve Opening While Cranking vs Coolant (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x6679 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2E62 selects it when 216h.3 is clear (manual); same use as 6694h (27Ah at 2E68).

## 0x687A Idle Valve Opening While Cranking vs Coolant (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x6694 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 2E56: while 217h.5 (cranking or stalled) is set; 2E5C when 216h.3 is set, VCAL 1 with 0C1h at 2E67 into 27Ah, plus 700h/500h from CAL 516b, stored as the command 25Eh (2EC1). 27Ah also seeds the feedback term after the start (2FAA).

## 0x6895 After-Start Idle Valve Base Opening vs Coolant (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x66AF of the P30 type, whose code this was read from (the tables were paired by code 4, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2B33 selects it when 216h.3 is clear (manual); same use as 66CAh: VCAL 1 with 0C1h at 2B3F stores 278h, the base term while 21Ah.0 is clear.

## 0x68B0 After-Start Idle Valve Base Opening vs Coolant (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x66CA of the P30 type, whose code this was read from (the tables were paired by code 4, order); the RAM addresses named are that ROM's.

Code: 2B2A/2B3F: VCAL 1 with 0C1h stores 278h, the base term instead of 276h while 21Ah.0 is clear (2EDB, 2FBD). 21Ah.0 is cleared while cranking (2AFF) and set at 2B23 by road speed, 2000 rpm, an automatic out of park/neutral, a fault, or a warm engine once counter 0E9h is full; calling that phase 'after start' is my reading. Automatic by 216h.3.

## 0x68CB Idle Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

The idle speed the engine computer aims for at each coolant temperature in normal running (0x2FD1 to 0x2FD7, 0x3076). From the code, it is used only while the engine is cold; warm, the target is one of the numbers inside the instructions from 0x2FDA (the first is 090Bh, 810 rpm), as in the P30 type.

## 0x68E0 Idle Speed vs Coolant Temperature (After Start)

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

The idle speed the engine computer aims for at each coolant temperature in the phase after starting, before flag 21Ah.0 is set (0x309D to 0x30A9, the flag set at 0x2F94 to 0x2FCE); road speed is one of the things that sets it. CROME calls this table idle speed while moving, which the code does not bear out.

## 0x6911 Off-Idle Engine Speed vs Coolant, Lower (After Start)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: engine speed, low-cam rpm code (92h cold to 4Dh hot, about 2560 to 1200 rpm); threshold used while flag 21Ah.2 is set. Breakpoints: coolant temperature. Carried from the table at 0x672B of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 59C5: X2 = table when 21Ah.0 is clear (cleared while cranking at 2AF5-2B00, set again at 2B23); 2BDE LB A,0C1h, VCAL 0 -&gt; low byte of 292h. 08F9-0903: 21Ah.2 = rpm code 236h above 292h low byte (set) or high byte (clear); the wiki describes 21Ah.2 as ECT v RPM, 1 = RPM above threshold. Also 1B4F, 30DB. tbl\_670f is the same pair for 21Ah.0 set.

## 0x691F Off-Idle Engine Speed vs Coolant, Upper (After Start)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: engine speed, low-cam rpm code (9Ah cold to 5Ah hot, about 2810 to 1400 rpm); threshold used while flag 21Ah.2 is clear. Breakpoints: coolant temperature. Carried from the table at 0x6739 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2BE4: X1 = X2 + 0Eh (second half of tbl\_672b), LB A,0C1h, VCAL 0 -&gt; high byte of 292h (2BEB-2BEE); 08FC: taken as the threshold when 21Ah.2 is clear, so it is the upper point of the hysteresis whose lower point is 672B. Selected with 672B when 21Ah.0 is clear (59BC).

## 0x692D Idle Feedback Small Error Limit vs Target (Below Target)

- Shape: grid, 7 x 2 words
- Units: per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev
- Confidence: High

Seven points of two words (read at 0x34C9 with the word-pair lookup at 0x58D3): the idle target as a crank period (rpm = 1875000 / word), falling from FFFFh, and the limit at that target. Values: crank period error word (same units as the speed error 0CAh): at or below it the small-error gains 6981h are used, above it the large-error gains 6987h. Stock 4Bh at 620 rpm and below, 33h at 750, 22h at 810, 1Ch at 1000, 0Ah at 1500 and above. Breakpoints: idle target crank period, word 25Ch (rpm = 1875000 / value); 7 points of (word x, word y). Values shown as stored.

Code: 34BB..34D1: MOV DP,#6987h ; MOV X1,#692Dh (6949h when 21Ah.4 is set) ; L A,25Ch ; CAL 58D3 (word-pair lookup) ; CMP A,0CAh ; JLT ; MOV DP,#6981h. The P30 type does the same with a curve in its code area (5D4Ch). 21Ah.4 clear = engine speed below target (as for 6CFCh/6D0Ch at 0BE6). Placeholder shape is wrong: it is a curve.

## 0x6949 Idle Feedback Small Error Limit vs Target (Above Target)

- Shape: grid, 7 x 2 words
- Units: per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev
- Confidence: High

Values: crank period error word (units of 0CAh): limit between the small-error gains 6981h and the large-error gains 6987h. Stock 48h, 48h, 32h, 2Bh, 1Ch, 0Dh, 0Dh. Breakpoints: idle target crank period, word 25Ch (rpm = 1875000 / value); 7 points of (word x, word y). Values shown as stored.

Code: 34C1..34C4: JBR 21Ah.4 ; MOV X1,#6949h selects it when the engine speed is above target; same use as 692Dh (CAL 58D3 at 34C9, CMP A,0CAh at 34CC). P30 type: code-area curve 5D68h.

## 0x6965 Idle Feedback High Speed Error Threshold vs Idle Target

- Shape: grid, 7 x 2 words
- Units: per column: Idle target (RPM): RPM; Error threshold (µs per rev): µs per rev
- Confidence: High

Values: crank period error word (units of 0CAh): with the speed above target by more than this and countdown 29Ah running, the gain set 6993h (Vehicle Moving or RPM High) is used. Stock 01EDh at 620 rpm and below, 0159h at 750, 012Bh at 810, C9h at 1000, 48h at 1700 and above. Breakpoints: idle target crank period, word 25Ch (rpm = 1875000 / value); 7 points of (word x, word y). Values shown as stored.

Code: 34D4..34EB: MOV X1,#6965h ; L A,25Ch ; CAL 58D3 ; JBR 21Ah.4 ; CMP A,0CAh ; JGE ; LB A,29Ah ; JEQ ; SUBB A,#1 ; MOV DP,#6993h with 29Ah counted down. P30 type: code-area curve 5D8Fh (2F74..2F82 there).

## 0x6981 Idle Feedback Gains (Small RPM Error)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Carried from the table at 0x6747 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown in percent of the idle valve range per millisecond of crank period error (or change, for the derivative): the word / 65536 is valve command counts (3FFFh = 100 %) per period count, and a period count is 32 us of one revolution (rpm = 1875000 / period).

Code: Selected at 2F6E when period error 0B2h is within the 5D4C/5D68 threshold (5D41..2F6C), the steady idle case; consumed by 2FED..300D into integrator 284h and command 25Ch.

## 0x6987 Idle Feedback Gains (Large RPM Error)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Carried from the table at 0x674D of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: Selected at 2F5D and kept by 2F6C when period error 0B2h exceeds the threshold curve 5D4C/5D68 looked up from target period 258h (5D41); consumed by 2FED..300D into integrator 284h and command 25Ch.

## 0x698D Idle Feedback Gains (After Start, RPM Above Target)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Carried from the table at 0x6753 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: Selected at 2F4F when the car is stationary (21Ah.3 clear), 21Ah.0 clear, run timer 0E9h &lt; 14h and crank period below target 258h (21Ah.5); consumed by 2FED..300D like the other gain sets.

## 0x6993 Idle Feedback Gains (Vehicle Moving or RPM High)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Carried from the table at 0x6759 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: Selected at 2F83 when 21Ah.3 is set (road speed above 5 km/h, 2AAB/5E0E), when the throttle is open with rpm above target (2F3B), or when rpm is above target by more than curve 5D8F with countdown 296h running (2F74..2F82); consumed by 2FED..300D.

## 0x6999 Idle Feedback Gains (Default)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Carried from the table at 0x675F of the P30 type, whose code this was read from (the tables were paired by code 5, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: DP is preset to it at 2F29 and kept when the throttle is open with rpm below target (5D33, 218h.2 set, 21Ah.5 clear) or just after start with rpm below target (2F4C); 2FED..300D multiply the words by 0B0h/0B2h and 3012..3040 add them to the idle integrator 284h, which ends in valve command 25Ch.

## 0x699F Idle Feedback Gains (After Brake Release)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Carried from the table at 0x6765 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: Selected at 2F58 while timer 2D6h is non-zero; 2D6h is loaded with 8 at 295F when input 211h.4 (brake switch per the wiki) drops; consumed by 2FED..300D.

## 0x69A5 Idle Valve Open-Loop Air Addition vs Intake Air Temp

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 6 triplets (temperature byte, little-endian word): idle valve opening word added to the base opening 264h (same units as the valve command). Stock 0180h cold to 0200h hot. Breakpoints: intake air temperature (0D8h).

Code: 3554..3577: on the path that presets the feedback integrator 288h (228h.5 set, 21Ah.3 clear, 21Ah.0 set), when timer 2E7h is zero: 2E7h = 14h ; MOV X1,#69A5h ; LB A,0D8h ; VCAL 0 ; L A,X2 (264h) ; VCAL 5 adds; 3578..3582 add the learned value [30Ch] and the alternator term 268h and store 288h/28Ah. Used when 21Bh.0 is clear (A/C clutch off, P0.0 at 4C4E). What 228h.5 and 21Ah.0 stand for was not traced, so the open-loop label is a reading. Placeholder input is right.

## 0x69B7 Idle Valve Open-Loop Air Addition vs Intake Temp (A/C On)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 6 triplets (temperature byte, little-endian word): idle valve opening word added to the base opening 264h. Stock 0180h cold, 0200h at 3Ch, 0300h at 2Eh, 0600h at 28h, 0900h hot. Breakpoints: intake air temperature (0D8h).

Code: 3569..356E: JBR 21Bh.0 ; LB A,#32h ; MOV X1,#69B7h: taken with timer value 32h instead of 14h when 21Bh.0 is set (A/C clutch on, set at 4C33 where P0.0 is driven); same use as 69A5h.

## 0x69C9 Idle Learning Vacuum Threshold Offset vs Barometer

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: counts subtracted from the manifold-vacuum (0A6h) threshold A8h (automatic) or B8h (manual). Breakpoints: barometric sample 0A4h (2 points, clamped). Carried from the table at 0x676B of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown in kPa: the manifold vacuum 0A6h is a difference of two readings on the MAP code's scale.

Code: 5A11 loads 0A4h, VCAL 2 at 308F leaves the result in r6, 3090..309F subtract it from A8h/B8h and compare with 0A6h to pick the step (40h or 10h) with which 4F51 at 30BC moves the learned idle valve position 30Ch; the purpose of the vacuum test is inferred.

## 0x69CD Idle Speed Drop Catch Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High, carried from the P30 type

Values: pairs (temperature byte, low-cam rpm code): speed the engine must fall through. Breakpoints: coolant temperature. Carried from the table at 0x676F of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2DDA/2DDF: VCAL 0 with 0C1h, compared with 236h at 2DE0 into 22Bh.6 (previous state in 22Bh.7); the catch at 2DF0 starts when the speed drops below it with 21Ah.0 set. Stock bytes equal 670Fh.

## 0x69DB Idle Speed Drop Catch Minimum Drop Rate vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: µs per rev over 3 samples (shown = stored x 32)
- Confidence: High, carried from the P30 type

Values: triplets (temperature byte, little-endian word): crank period increase over 3 samples (0B0h) that triggers the catch. Breakpoints: coolant temperature. Carried from the table at 0x677D of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as the rise of the time of one revolution over three samples (32 us per period count).

Code: 2DF0/2DF5: VCAL 1 with 0C1h, compared with 0B0h at 2DF6 (only while speed is falling, 21Bh.7 clear); a faster drop goes to 2E0A, which opens the valve.

## 0x69F0 Idle Speed Drop Catch Window vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ms (shown = stored x 10.24)
- Confidence: Medium

Values: 7 pairs (temperature byte, timer byte): reload of countdown 2C2h, timer ticks; stock FFh throughout. Breakpoints: coolant temperature (0D9h). Values shown as stored. Shown in milliseconds: the value reloads countdown 2C2h, which the 10.24 ms timer task counts down.

Code: Same table as the P30 type's 6792h, which the hint gave to 69FEh. 4584..458C: MOV X1,#69F0h ; LB A,0D9h ; CAL 5839 ; STB A,298h, next to the catch speed 69CDh (458E); 333F copies 298h to 2C2h whenever the catch is not active. Tick length not traced. Placeholder shape is wrong: it is a curve.

## 0x69FE Idle Speed Drop Catch Gain vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: % per ms (shown = stored x 100 / 16383 / 0.032)
- Confidence: High

Values: 7 pairs (temperature byte, gain byte): valve opening per count of crank period increase 0C8h, result limited to 2000h. Stock 0Ah cold to 02h hot. Breakpoints: coolant temperature (0D9h). Values shown as stored. Shown in percent of the idle valve range per millisecond of rise of the revolution time: valve counts (3FFFh = 100 %) per period count of 32 us.

Code: Same table as the P30 type's 67A0h (the hint said 6792h; the code says otherwise). 3315 MOV X2,#69FEh, kept when 21Bh.0 is clear (A/C clutch off); 334E..335C: MOV X1,X2 ; LB A,0D9h ; CAL 5839 ; r0 x 0C8h (MUL), clamped to 2000h, after the drop-rate test against 69DBh at 3334..333D.

## 0x6A0C Idle Speed Drop Catch Gain vs Coolant Temp (A/C On)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: % per ms (shown = stored x 100 / 16383 / 0.032)
- Confidence: High

Values: 7 pairs (temperature byte, gain byte): valve opening per count of crank period increase 0C8h, result limited to 2000h. Stock bytes equal 69FEh. Breakpoints: coolant temperature (0D9h). Values shown as stored.

Code: 3318..331B: JBR 21Bh.0 ; MOV X2,#6A0Ch replaces 69FEh while the A/C clutch is on (21Bh.0, set at 4C33); the catch speed [37Bh] is then also held at 53h or more (331E..3322). Same use as 69FEh at 334E. The hint (catch gain, 67A0h of the P30 type) names the right job; the P30 type has no A/C variant.

## 0x6A1A Alternator Load Speed Factor (ELD, Idle Target Low)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x67AE of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2C09: chosen when 258h is A08h or more (target 730 rpm or less) and 217h.6 is set; same use as 67C6h (2C25, 2C29).

## 0x6A26 Alternator Load Speed Factor (ELD, Idle Target Mid)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x67BA of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's.

Code: 2BFE: chosen when 258h is 964h..A07h (target 731..780 rpm) and 217h.6 is set; same use as 67C6h (2C25, 2C29). The placeholder input (coolant temperature) is wrong.

## 0x6A32 Alternator Load Speed Factor (ELD, Idle Target High)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x67C6 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 2BF3: chosen when the idle target period 258h is below 964h (target above 780 rpm) and 217h.6 (ELD in use, option 6015h; see 3CE5) is set; VCAL 0 with 236h at 2C25, MULB by 0C5h at 2C29, the product indexes 680Eh. The placeholder input (coolant temperature) is wrong.

## 0x6A3E Alternator Load Speed Factor (No ELD, Idle Target Low)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x67D2 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 2C1D: used when 217h.6 is clear and 258h is 964h or more (target 780 rpm or less); same use as 67C6h. Stock bytes equal 67BAh.

## 0x6A4A Alternator Load Speed Factor (No ELD, Idle Target High)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x67DE of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's.

Code: 2C12: replaces the ELD set when 217h.6 is clear (2C0F) and 258h is below 964h; same use as 67C6h (2C25, 2C29). Stock bytes equal 67C6h.

## 0x6A56 Idle Valve Alternator Load Addition (ELD, Target Low)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128. Carried from the table at 0x67EA of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2C0C/2C36: VCAL 1 on the product from 67AEh, then as 680Eh (5E23, 2C3A, 268h).

## 0x6A68 Idle Valve Alternator Load Addition (ELD, Target Mid)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128. Carried from the table at 0x67FC of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's.

Code: 2C01/2C36: VCAL 1 on the product from 67BAh, then as 680Eh (5E23, 2C3A, 268h).

## 0x6A7A Idle Valve Alternator Load Addition (ELD, Target High)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128. Carried from the table at 0x680E of the P30 type, whose code this was read from (the tables were paired by code 10, order); the RAM addresses named are that ROM's.

Code: 2BF6/2C36: VCAL 1 on the product from 67C6h; the result is scaled by the coolant curve 5E3Eh (5E23), halved when P0.2 is set (2C3A) and slewed into 268h, which is added to the valve command (315A). Paired with 67C6h. The placeholder input (coolant temperature) is wrong.

## 0x6A8C Idle Valve Alternator Load Addition (No ELD, Target Low)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128. Carried from the table at 0x6820 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 2C20/2C36: VCAL 1 on the product from 67D2h, then as 680Eh. The placeholder input (engine speed) is wrong.

## 0x6A9E Idle Valve Alternator Load Addition (No ELD, Target High)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128. Carried from the table at 0x6832 of the P30 type, whose code this was read from (the tables were paired by code 10, order); the RAM addresses named are that ROM's.

Code: 2C15/2C36: VCAL 1 on the product from 67DEh, then as 680Eh. The placeholder input (engine speed) is wrong: the breakpoints are the FR signal times the speed factor.

## 0x6AB0 Idle Valve Alternator Load Addition Coolant Factor

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: High

Values: 5 pairs (temperature byte, factor byte): factor / 128 multiplies the alternator load addition. Stock FFh (2.0) cold, C0h at A1h, 8Fh at 2Eh, 80h (1.0) from 28h. Breakpoints: coolant temperature (0D9h).

Code: 459D..45A5: MOV X1,#6AB0h ; LB A,0D9h ; CAL 5839 ; STB A,[37Ah]. 3109..3117: after the triplet lookup of the alternator load addition (6A56h..6A9Eh via X2, VCAL 0), MOVB r1,[37Ah] ; MUL ; doubled high word = addition x factor / 128, which goes on to 268h. Placeholder input is right. No such table in the P30 type's data area.

## 0x6ABA Idle Valve A/C Addition vs Intake Air Temp (Automatic)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: 5 triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command), before the speed factor 6AD8h. Stock 0700h cold to 1180h hot. Breakpoints: intake air temperature (0D8h).

Code: Same table as the P30 type's 6844h (hint confirmed). 7D39: only while 226h.4 is set (A/C on, set at 4C28); 7DCC/31D5: used for an automatic (216h.3) with the park/neutral input 211h.5 clear; LB A,0D8h ; VCAL 0 at 31DB..31DD, times 6AD8h at 31ED, plus the switch-on step [37Eh], stored in 282h (3224).

## 0x6AC9 Idle Valve A/C Addition vs Intake Air Temp (Manual)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: 5 triplets (temperature byte, little-endian word): idle valve opening word, before the speed factor 6AD8h. Stock bytes equal 6ABAh. Breakpoints: intake air temperature (0D8h).

Code: Same table as the P30 type's 6853h (hint confirmed). 7D3C MOV X1,#6AC9h is kept when 216h.3 is clear (manual, 7DCC -&gt; 31DB) and, in this firmware, also for an automatic in park/neutral (211h.5 set, 31D5); same use as 6ABAh. Placeholder gives no input; it is intake air temperature.

## 0x6AD8 Idle Valve A/C Addition Speed Factor

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: 5 pairs (rpm code, factor byte); factor / 128 multiplies the A/C addition. Stock FFh above 80h (2000 rpm), C0h at 66h, 80h from 53h down. Breakpoints: engine speed (low-cam rpm code 238h).

Code: Same table as the P30 type's 6862h (hint confirmed). 31E0..31ED: MOV X1,#6AD8h ; LB A,238h ; CAL 5839 ; multiplied by twice the value from 6ABAh/6AC9h (SLL at 31DE, MUL at 31ED); the high word plus [37Eh] goes into 282h (3224), the A/C term of the valve command.

## 0x6B11 Dashpot Step vs Throttle Closing Rate (Automatic)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 2 triplets (rate byte, little-endian word), input clamped to 08h..40h: step added to the dashpot term, idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: throttle movement per sample, 0BDh. Carried from the table at 0x689B of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2D88 when 216h.3 is set; VCAL 3 with 0BDh at 2D93 gives er3, which 2DA5 adds to 262h every 3 ticks (2E1h) while the car moves (21Ah.3) and the throttle is not opening (21Bh.1 clear), and 2DAA subtracts while it opens.

## 0x6B17 Dashpot Step vs Throttle Closing Rate (Manual)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 2 triplets (rate byte, little-endian word), input clamped to 08h..40h: step added to the dashpot term, idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: throttle movement per sample, 0BDh. Carried from the table at 0x68A1 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2D8E when 216h.3 is clear (manual); same use as 689Bh (VCAL 3 at 2D93, 262h at 2DA5/2DAA).

## 0x6B1D Dashpot Maximum Opening vs Engine Speed

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: triplets (rpm code, little-endian word): upper limit of the dashpot term, idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x68A7 of the P30 type, whose code this was read from (the tables were paired by order, bytes 93%); the RAM addresses named are that ROM's.

Code: 2D81/2D86: VCAL 1 with 236h into DP; 2DA6/2DC9 and 5D29 clamp the dashpot term 262h to it. 262h is added to the valve command at 3049 when idle feedback is off (228h.5 clear).

## 0x6B2C Dashpot Minimum Opening vs Engine Speed (Manual)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: 5 triplets (rpm code, little-endian word): lowest value of the dashpot opening word 26Ch while the throttle is open. Stock 0A00h above C0h, 0800h at 80h, 0500h from 60h down. Breakpoints: engine speed (low-cam rpm code 238h).

Code: 32E9..3303: manual only (216h.3 clear), with 21Ah.2 (high engine speed flag) and 218h.2 set: MOV X1,#6B2Ch ; LB A,238h ; VCAL 0 ; the dashpot value is raised to the curve (CMP A,er3 ; L A,er3), then capped by the maximum from 6B1Dh (3304) and stored in 26Ch (3309). Used with the A/C switch 211h.2 off. Not in the P30 type's data area. Placeholder input is right.

## 0x6B3B Dashpot Minimum Opening vs Engine Speed (Manual, A/C On)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: 5 triplets (rpm code, little-endian word): lowest value of the dashpot opening word 26Ch. Stock 0B00h above C0h, 0900h at 80h, 0600h from 60h down. Breakpoints: engine speed (low-cam rpm code 238h).

Code: 32F6..32F9: JBR 211h.2 ; MOV X1,#6B3Bh replaces 6B2Ch when the A/C switch input 211h.2 is on; same use (VCAL 0 at 32FE, 26Ch at 3309).

## 0x6B4A Idle Valve Opening on Deceleration vs Speed (High Cam)

- Shape: curve, 8 points of breakpoint byte + word (breakpoints: linear rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 8 triplets (rpm code, little-endian word): idle valve opening word (same units as the valve command, limited to 3FFFh), 0 = no deceleration opening. Stock 3FFFh from 55h up, 0A00h at 39h, 0 from 2Dh down. Breakpoints: engine speed (linear rpm code 0C2h, 35.21 rpm per step).

Code: Same table as the P30 type's 68B6h (hint confirmed). 33BD..33E4: with 21Ah.1 set, 26Eh zero, 21Ch.4 set, coolant below 2Eh, road speed 5 km/h or more and 22Ah.2 set; MOV X1,#6B4Ah ; LB A,0C2h, kept when 21Fh.1 (high cam) is set, else 6B62h with 238h; VCAL 0 into 272h, 228h.6 set, added to the learned value [30Ch] as 262h (33EF). What sets 21Ch.4 was not traced. Placeholder shape is wrong: it is a curve.

## 0x6B62 Idle Valve Opening on Deceleration vs Speed (Low Cam)

- Shape: curve, 8 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 8 triplets (rpm code, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh), 0 = no deceleration opening. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x68CE of the P30 type, whose code this was read from (the tables were paired by order, bytes 96%); the RAM addresses named are that ROM's.

Code: 2EAF selects it when 21Fh.1 is clear, with 236h as input (2EB2); same use as 68B6h (274h at 2EB5; 228h.6 at 2EB9 makes 3151 use it as the command).

## 0x6B7A Idle Valve After-Start Air vs Coolant Temperature

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: word added to the idle valve command (same units as 25Ch, 3FFFh = full scale). Breakpoints: coolant temperature. Carried from the table at 0x68E6 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 30C2..30CA: while cranking/stalled (217h.5) VCAL 1 with 0C1h loads the word into 27Ch, which 3104 adds to the valve command sum 280h; after start it is decayed by the two step tables.

## 0x6B8C Idle Valve After-Start Air Decay Step (Fast)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % per firing (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: word subtracted from the after-start air 27Ch per pass. Breakpoints: coolant temperature. Carried from the table at 0x68F8 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown on the idle valve opening's scale, taken off the after-start air on each pass of the engine calculation (0x3688).

Code: 30D3..30E8: with run timer 0E8h &lt; 0Ch, VCAL 1 with 0C1h gives the step subtracted from 27Ch; this table is used when feedback is active (228h.5) and rpm code 236h &gt;= 292h. The placeholder input is wrong: 236h only selects the table, the breakpoints are coolant temperature (30E2).

## 0x6B9E Idle Valve After-Start Air Decay Step (Slow)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % per firing (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

Values: word subtracted from the after-start air 27Ch per pass. Breakpoints: coolant temperature. Carried from the table at 0x690A of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 30DF..30E8: same lookup as the fast table (0C1h, VCAL 1, subtracted from 27Ch), chosen when idle feedback is off (228h.5 clear) or rpm code 236h is below 292h.

## 0x6BB0 Idle Valve Air Addition vs Intake Air Temperature

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 6 triplets (temperature byte, little-endian word): word added to the idle valve command (all zero in this ROM). Breakpoints: intake air temperature (0D8h).

Code: Same table as the P30 type's 691Ch. 46D9..46DE and 7E2C..7E2D: LB A,0D8h ; MOV X1,#6BB0h ; VCAL 0 ; stored in 27Eh, the term the P30 type adds to the valve command sum; every value is 0000h so the effect cannot be observed. Placeholder shape is wrong: it is a curve by intake air temperature.

## 0x6BC2 Idle Valve Barometric Correction Factor

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: multiplier byte / 128 (80h = 1.00 at F2h, 96h = 1.17 at 91h). Breakpoints: barometric sample 0A4h (2 points, clamped). Carried from the table at 0x692E of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3165..316B: VCAL 2 with 0A4h stores 290h; 318F..319F multiply the valve command by 290h / 128 and 3183..318D use its low 7 bits to weight the altitude term 272h before the sum goes to 25Ch.

## 0x6BC6 Idle Valve Altitude Air Reference vs Coolant (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: valve-command word; (value - learned position 30Ch) x 2 x (baro factor - 80h) / 256 is added to the command. Breakpoints: coolant temperature. Carried from the table at 0x6932 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3173..318D: same computation as the automatic table, chosen when 216h.3 is clear; result 272h is added to command 25Ch at 31A0.

## 0x6BE1 Idle Valve Altitude Air Reference vs Coolant (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: valve-command word; (value - learned position 30Ch) x 2 x (baro factor - 80h) / 256 is added to the command. Breakpoints: coolant temperature. Carried from the table at 0x694D of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 316D..318D: chosen when 216h.3 (automatic) is set; VCAL 1 with 0C1h, minus [30Ch], doubled, scaled by the low 7 bits of 290h into 272h, which 31A0 adds to command 25Ch. Reading as an altitude term rests on the 290h weighting (zero at sea level).

## 0x6BFC Idle Valve Target Current vs Valve Command

- Shape: grid, 8 x 2 words
- Units: per column: Valve command (%): %; Target current (V at the sense input): V
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: target coil current word 25Ah; 8 entries of (command word, current word), low byte first. Breakpoints: idle valve command word 25Ch (0..3FFFh). Carried from the table at 0x6968 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 31C0..31C8: command 25Ch is interpolated by 4EFE (word/word curve) and stored in 25Ah, the target that the current loop at 2889 compares with the scaled AI4 sample (table 6988) and that the valve fault check at 3C5E reads.

## 0x6C1C Idle Valve Current Sense Scale vs PWM On-Time

- Shape: grid, 8 x 2 words
- Units: per column: On-time (µs): µs; Factor: stored/32768
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 8 pairs of little-endian words (on-time descending, factor); factor / 32768 multiplies the coil-current sample 0CCh (ADCR4). Breakpoints: idle valve PWM on-time, word 0C8h (timer counts, period A00h). Carried from the table at 0x6988 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. The on-time is in counts of 0.8 us of a 2.048 ms period (about 488 Hz).

Code: 286D loads 0C8h, CAL 4efe interpolates the word pairs, 2875 multiplies by 0CCh and stores the measured valve current in 3CEh; 2889 compares it with the target current 25Ah to move the on-time 0C8h (added to TMR1 at 0148). The wiki lists 6988h as 'something to do with IACV pulse'.

## 0x6CFC Idle Ignition Correction vs Speed Error (Below Target)

- Shape: grid, 4 x 2 words
- Units: per column: Speed error (µs per rev): µs per rev; Correction (degrees): °
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: ignition advance, byte / 4 deg, limited to 8 (2 deg) by the code: 0 at error 0, 0Ch at 0136h, 0 from 0200h up. Breakpoints: idle speed error 0B2h: crank period word, actual 0ACh minus target period 258h, limited to 0300h; 4 points of (word x, word y). Carried from the table at 0x6A79 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 0BA0..0BB4: X1 = tbl\_6a79 when 21Ah.5 is clear (engine slower than the target idle period 258h) ; CAL 4efe ; min(r6,8) ; stored unnegated in 240h and added at 0EFA. eCtune IdleIgnCorrectionTable (6AECh in its ROM) is read at the same point.

## 0x6D0C Idle Ignition Correction vs Speed Error (Above Target)

- Shape: grid, 4 x 2 words
- Units: per column: Speed error (µs per rev): µs per rev; Correction (degrees): °
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: ignition retard, byte / 4 deg, limited to 8 (2 deg) by the code: 0 at error 0, 0Ch at 0100h, 0 from 0200h up. Breakpoints: idle speed error 0B2h: crank period word, target period 258h minus actual 0ACh, limited to 0300h; 4 points of (word x, word y). Carried from the table at 0x6A89 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 0B8F..0BB4: with coolant 0C1h &lt; 5Ch, idle flag 218h.0 set and SCS off, L A,0B2h ; X1 = tbl\_6a89 when 21Ah.5 is set (0ACh &lt; 258h, engine faster than target, 09AB..09AF) ; CAL 4efe ; min(r6,8) ; VCAL 7 negates ; STB A,240h, a signed term of the ignition sum (0EFA). Same routine and table shape as eCtune IdleIgnCorrectionTable (its 6AFCh/6AECh pair at 0B80..0B97 of base273).

## 0x794D Dashpot Step Gear Factor (Manual)

- Shape: grid, 1 x 6 bytes
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

Multiplier on the dashpot step by gear index 251h with the manual gearbox (0x7927 to 0x7943; the automatic uses 1.00): 1.00 changes nothing. Among the instructions (0x794D) in the ROM with number 304; the first byte, for gear index 0, is FFh in the factory ROM.

## 0x7E11 Idle Valve Base Opening Addition vs Coolant

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Hand-named, read from the code

Idle valve opening added to both base openings (264h and 266h) by coolant temperature while flag 22Bh.2 is set (0x7E06 to 0x7E0C, kept in 2FCh, added at 0x7E34 and 0x7E42). All zero in the factory ROM. Among the instructions (0x7E11) in the ROM with number 304.

Back to [[P28 type tables|P28-type-tables]].
