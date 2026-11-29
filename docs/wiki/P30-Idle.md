# P30 type: Idle

The 58 items of the category "Idle" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x5D4C` | [Idle Feedback Small Error Limit vs Target (Below Target)](#0x5d4c-idle-feedback-small-error-limit-vs-target-below-target) | per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev | Hand-named, read from the code |
| `0x5D68` | [Idle Feedback Small Error Limit vs Target (Above Target)](#0x5d68-idle-feedback-small-error-limit-vs-target-above-target) | per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev | Hand-named, read from the code |
| `0x5D8F` | [Idle Feedback High Speed Error Threshold vs Idle Target](#0x5d8f-idle-feedback-high-speed-error-threshold-vs-idle-target) | per column: Idle target (RPM): RPM; Error threshold (µs per rev): µs per rev | Hand-named, read from the code |
| `0x5DFC` | [Idle Valve Open-Loop Air Addition vs Intake Air Temp](#0x5dfc-idle-valve-open-loop-air-addition-vs-intake-air-temp) | % (shown = stored / 163.83) | Hand-named, read from the code |
| `0x5E3E` | [Idle Valve Alternator Load Addition Coolant Factor](#0x5e3e-idle-valve-alternator-load-addition-coolant-factor) | (shown = stored / 128) | Hand-named, read from the code |
| `0x6639` | [Idle Control Switch Thresholds (Alternator FR Signal)](#0x6639-idle-control-switch-thresholds-alternator-fr-signal) | V (shown = stored x 5 / 256) | High |
| `0x663B` | [Idle Control Switch Thresholds (Engine Speed)](#0x663b-idle-control-switch-thresholds-engine-speed) | RPM (low-cam rpm code) | High |
| `0x663F` | [Idle Control Switch Thresholds (Electrical Load)](#0x663f-idle-control-switch-thresholds-electrical-load) | V (shown = stored x 5 / 256) | High |
| `0x6643` | [Idle Valve Base Opening vs Coolant Temp (Manual)](#0x6643-idle-valve-base-opening-vs-coolant-temp-manual) | % (shown = stored / 163.83) | High |
| `0x665E` | [Idle Valve Base Opening vs Coolant Temp (Automatic)](#0x665e-idle-valve-base-opening-vs-coolant-temp-automatic) | % (shown = stored / 163.83) | High |
| `0x6679` | [Idle Valve Opening While Cranking vs Coolant (Manual)](#0x6679-idle-valve-opening-while-cranking-vs-coolant-manual) | % (shown = stored / 163.83) | High |
| `0x6694` | [Idle Valve Opening While Cranking vs Coolant (Automatic)](#0x6694-idle-valve-opening-while-cranking-vs-coolant-automatic) | % (shown = stored / 163.83) | High |
| `0x66AF` | [After-Start Idle Valve Base Opening vs Coolant (Manual)](#0x66af-after-start-idle-valve-base-opening-vs-coolant-manual) | % (shown = stored / 163.83) | Medium |
| `0x66CA` | [After-Start Idle Valve Base Opening vs Coolant (Automatic)](#0x66ca-after-start-idle-valve-base-opening-vs-coolant-automatic) | % (shown = stored / 163.83) | Medium |
| `0x66E5` | [Idle Speed vs Coolant Temperature](#0x66e5-idle-speed-vs-coolant-temperature) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x66FA` | [Idle Speed vs Coolant Temperature (After Start)](#0x66fa-idle-speed-vs-coolant-temperature-after-start) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x672B` | [Off-Idle Engine Speed vs Coolant, Lower (After Start)](#0x672b-off-idle-engine-speed-vs-coolant-lower-after-start) | RPM (low-cam rpm code) | Medium |
| `0x6739` | [Off-Idle Engine Speed vs Coolant, Upper (After Start)](#0x6739-off-idle-engine-speed-vs-coolant-upper-after-start) | RPM (low-cam rpm code) | Medium |
| `0x6747` | [Idle Feedback Gains (Small RPM Error)](#0x6747-idle-feedback-gains-small-rpm-error) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | High |
| `0x674D` | [Idle Feedback Gains (Large RPM Error)](#0x674d-idle-feedback-gains-large-rpm-error) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | High |
| `0x6753` | [Idle Feedback Gains (After Start, RPM Above Target)](#0x6753-idle-feedback-gains-after-start-rpm-above-target) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium |
| `0x6759` | [Idle Feedback Gains (Vehicle Moving or RPM High)](#0x6759-idle-feedback-gains-vehicle-moving-or-rpm-high) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium |
| `0x675F` | [Idle Feedback Gains (Default)](#0x675f-idle-feedback-gains-default) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium |
| `0x6765` | [Idle Feedback Gains (After Brake Release)](#0x6765-idle-feedback-gains-after-brake-release) | % per ms (shown = stored x 100 / 65536 / 16383 / 0.032) | Medium |
| `0x676B` | [Idle Learning Vacuum Threshold Offset vs Barometer](#0x676b-idle-learning-vacuum-threshold-offset-vs-barometer) | kPa (shown = stored x 0.36105) | Medium |
| `0x676F` | [Idle Speed Drop Catch Speed vs Coolant Temperature](#0x676f-idle-speed-drop-catch-speed-vs-coolant-temperature) | RPM (low-cam rpm code) | High |
| `0x677D` | [Idle Speed Drop Catch Minimum Drop Rate vs Coolant Temp](#0x677d-idle-speed-drop-catch-minimum-drop-rate-vs-coolant-temp) | µs per rev over 3 samples (shown = stored x 32) | High |
| `0x6792` | [Idle Speed Drop Catch Window vs Coolant Temperature](#0x6792-idle-speed-drop-catch-window-vs-coolant-temperature) | ms (shown = stored x 10.24) | Medium |
| `0x67A0` | [Idle Speed Drop Catch Gain vs Coolant Temperature](#0x67a0-idle-speed-drop-catch-gain-vs-coolant-temperature) | % per ms (shown = stored x 100 / 16383 / 0.032) | High |
| `0x67AE` | [Alternator Load Speed Factor (ELD, Idle Target Low)](#0x67ae-alternator-load-speed-factor-eld-idle-target-low) | (shown = stored / 128) | High |
| `0x67BA` | [Alternator Load Speed Factor (ELD, Idle Target Mid)](#0x67ba-alternator-load-speed-factor-eld-idle-target-mid) | (shown = stored / 128) | High |
| `0x67C6` | [Alternator Load Speed Factor (ELD, Idle Target High)](#0x67c6-alternator-load-speed-factor-eld-idle-target-high) | (shown = stored / 128) | High |
| `0x67D2` | [Alternator Load Speed Factor (No ELD, Idle Target Low)](#0x67d2-alternator-load-speed-factor-no-eld-idle-target-low) | (shown = stored / 128) | High |
| `0x67DE` | [Alternator Load Speed Factor (No ELD, Idle Target High)](#0x67de-alternator-load-speed-factor-no-eld-idle-target-high) | (shown = stored / 128) | High |
| `0x67EA` | [Idle Valve Alternator Load Addition (ELD, Target Low)](#0x67ea-idle-valve-alternator-load-addition-eld-target-low) | % (shown = stored / 163.83) | High |
| `0x67FC` | [Idle Valve Alternator Load Addition (ELD, Target Mid)](#0x67fc-idle-valve-alternator-load-addition-eld-target-mid) | % (shown = stored / 163.83) | High |
| `0x680E` | [Idle Valve Alternator Load Addition (ELD, Target High)](#0x680e-idle-valve-alternator-load-addition-eld-target-high) | % (shown = stored / 163.83) | High |
| `0x6820` | [Idle Valve Alternator Load Addition (No ELD, Target Low)](#0x6820-idle-valve-alternator-load-addition-no-eld-target-low) | % (shown = stored / 163.83) | High |
| `0x6832` | [Idle Valve Alternator Load Addition (No ELD, Target High)](#0x6832-idle-valve-alternator-load-addition-no-eld-target-high) | % (shown = stored / 163.83) | High |
| `0x6844` | [Idle Valve A/C Addition vs Intake Air Temp (Automatic)](#0x6844-idle-valve-ac-addition-vs-intake-air-temp-automatic) | % (shown = stored / 163.83) | High |
| `0x6853` | [Idle Valve A/C Addition vs Intake Air Temp (Manual)](#0x6853-idle-valve-ac-addition-vs-intake-air-temp-manual) | % (shown = stored / 163.83) | High |
| `0x6862` | [Idle Valve A/C Addition Speed Factor](#0x6862-idle-valve-ac-addition-speed-factor) | (shown = stored / 128) | High |
| `0x689B` | [Dashpot Step vs Throttle Closing Rate (Automatic)](#0x689b-dashpot-step-vs-throttle-closing-rate-automatic) | % (shown = stored / 163.83) | Medium |
| `0x68A1` | [Dashpot Step vs Throttle Closing Rate (Manual)](#0x68a1-dashpot-step-vs-throttle-closing-rate-manual) | % (shown = stored / 163.83) | Medium |
| `0x68A7` | [Dashpot Maximum Opening vs Engine Speed](#0x68a7-dashpot-maximum-opening-vs-engine-speed) | % (shown = stored / 163.83) | High |
| `0x68B6` | [Idle Valve Opening on Deceleration vs Speed (High Cam)](#0x68b6-idle-valve-opening-on-deceleration-vs-speed-high-cam) | % (shown = stored / 163.83) | Medium |
| `0x68CE` | [Idle Valve Opening on Deceleration vs Speed (Low Cam)](#0x68ce-idle-valve-opening-on-deceleration-vs-speed-low-cam) | % (shown = stored / 163.83) | Medium |
| `0x68E6` | [Idle Valve After-Start Air vs Coolant Temperature](#0x68e6-idle-valve-after-start-air-vs-coolant-temperature) | % (shown = stored / 163.83) | High |
| `0x68F8` | [Idle Valve After-Start Air Decay Step (Fast)](#0x68f8-idle-valve-after-start-air-decay-step-fast) | % per firing (shown = stored / 163.83) | High |
| `0x690A` | [Idle Valve After-Start Air Decay Step (Slow)](#0x690a-idle-valve-after-start-air-decay-step-slow) | % per firing (shown = stored / 163.83) | High |
| `0x691C` | [Idle Valve Air Addition vs Intake Air Temperature](#0x691c-idle-valve-air-addition-vs-intake-air-temperature) | % (shown = stored / 163.83) | Medium |
| `0x692E` | [Idle Valve Barometric Correction Factor](#0x692e-idle-valve-barometric-correction-factor) | (shown = stored / 128) | High |
| `0x6932` | [Idle Valve Altitude Air Reference vs Coolant (Manual)](#0x6932-idle-valve-altitude-air-reference-vs-coolant-manual) | % (shown = stored / 163.83) | Medium |
| `0x694D` | [Idle Valve Altitude Air Reference vs Coolant (Automatic)](#0x694d-idle-valve-altitude-air-reference-vs-coolant-automatic) | % (shown = stored / 163.83) | Medium |
| `0x6968` | [Idle Valve Target Current vs Valve Command](#0x6968-idle-valve-target-current-vs-valve-command) | per column: Valve command (%): %; Target current (V at the sense input): V | High |
| `0x6988` | [Idle Valve Current Sense Scale vs PWM On-Time](#0x6988-idle-valve-current-sense-scale-vs-pwm-on-time) | per column: On-time (µs): µs; Factor: stored/32768 | High |
| `0x6A79` | [Idle Ignition Correction vs Speed Error (Below Target)](#0x6a79-idle-ignition-correction-vs-speed-error-below-target) | per column: Speed error (µs per rev): µs per rev; Correction (degrees): ° | High |
| `0x6A89` | [Idle Ignition Correction vs Speed Error (Above Target)](#0x6a89-idle-ignition-correction-vs-speed-error-above-target) | per column: Speed error (µs per rev): µs per rev; Correction (degrees): ° | High |

## 0x5D4C Idle Feedback Small Error Limit vs Target (Below Target)

- Shape: grid, 7 x 2 words
- Units: per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev
- Confidence: Hand-named, read from the code

Seven points of two words (0x2F60 to 0x2F69, lookup at 0x4EFE): the idle target as a crank period (rpm = 1875000 / word), falling from FFFFh, and the speed error at or below which the small-error gains are used. Among the instructions (0x5D4C) in the ROM with number 230; the P28 type keeps it at 0x692D.

## 0x5D68 Idle Feedback Small Error Limit vs Target (Above Target)

- Shape: grid, 7 x 2 words
- Units: per column: Idle target (RPM): RPM; Error limit (µs per rev): µs per rev
- Confidence: Hand-named, read from the code

The same while the engine speed is above the target (flag 21Ah.5, 0x2F63). Among the instructions (0x5D68) in the ROM with number 230; the P28 type keeps it at 0x6949.

## 0x5D8F Idle Feedback High Speed Error Threshold vs Idle Target

- Shape: grid, 7 x 2 words
- Units: per column: Idle target (RPM): RPM; Error threshold (µs per rev): µs per rev
- Confidence: Hand-named, read from the code

Seven points of two words (0x5D84 to 0x5D8C): the idle target as a crank period and the speed error above which the gain set for a moving car or high engine speed is used. Among the instructions (0x5D8F) in the ROM with number 230; the P28 type keeps it at 0x6965.

## 0x5DFC Idle Valve Open-Loop Air Addition vs Intake Air Temp

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Hand-named, read from the code

Idle valve opening added to the base opening by intake air temperature, while the idle valve runs without feedback (0x5DEF to 0x5DF9). Among the instructions (0x5DFC) in the ROM with number 230; the P28 type keeps it at 0x69A5 with the same bytes.

## 0x5E3E Idle Valve Alternator Load Addition Coolant Factor

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

Multiplier by coolant temperature on the idle valve opening added for alternator load (0x5E23 to 0x5E35): 1.00 keeps it whole. Among the instructions (0x5E3E) in the ROM with number 230; the P28 type keeps it at 0x6AB0.

## 0x6639 Idle Control Switch Thresholds (Alternator FR Signal)

- Shape: grid, 1 x 2 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: 5 byte pairs (level used while the flag is set, level used while clear): [0-1] alternator FR signal 0C5h, flag 22Ah.0 set above F0h, cleared at or below E0h; [2-3] low-cam rpm code, 22Ah.1 set above 73h, cleared at 66h; [4-5] low-cam rpm code, 22Ah.2 set above E0h, cleared at DDh; [6-7] filtered ELD signal 0F7h, 22Ah.3 set below 30h, cleared at 38h; [8-9] ELD signal, 22Ah.4 set below 70h, cleared at 78h.

Code: 2AB1..56E9 run the comparator array CAL 5277 three times with inputs 0C5h (ADCR2H), 236h and 0F7h. 22Ah.0 blocks the alternator step at 2C4A, 22Ah.1 enables the deceleration valve opening (2EA4), 22Ah.2 forces the fixed command 11EBh (2E6F), 22Ah.3 and 22Ah.4 raise the idle target to 810 and 750 rpm (5E7F, 5E97).

In the emulator: With its values raised by a quarter: spark +1.9° at stop in gear (automatic drive) and +1.8° at idle in gear (automatic drive) (and in 6 more legs); idle valve duty +5.3 points at full throttle (second warm drive) and +5.2 points at full throttle (and in 26 more legs).

## 0x663B Idle Control Switch Thresholds (Engine Speed)

- Shape: grid, 2 x 2 bytes
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: 5 byte pairs (level used while the flag is set, level used while clear): [0-1] alternator FR signal 0C5h, flag 22Ah.0 set above F0h, cleared at or below E0h; [2-3] low-cam rpm code, 22Ah.1 set above 73h, cleared at 66h; [4-5] low-cam rpm code, 22Ah.2 set above E0h, cleared at DDh; [6-7] filtered ELD signal 0F7h, 22Ah.3 set below 30h, cleared at 38h; [8-9] ELD signal, 22Ah.4 set below 70h, cleared at 78h.

Code: 2AB1..56E9 run the comparator array CAL 5277 three times with inputs 0C5h (ADCR2H), 236h and 0F7h. 22Ah.0 blocks the alternator step at 2C4A, 22Ah.1 enables the deceleration valve opening (2EA4), 22Ah.2 forces the fixed command 11EBh (2E6F), 22Ah.3 and 22Ah.4 raise the idle target to 810 and 750 rpm (5E7F, 5E97).

In the emulator: With its values raised by a quarter: spark +1.9° at stop in gear (automatic drive) and +1.8° at idle in gear (automatic drive) (and in 6 more legs); idle valve duty +5.3 points at full throttle (second warm drive) and +5.2 points at full throttle (and in 26 more legs).

## 0x663F Idle Control Switch Thresholds (Electrical Load)

- Shape: grid, 2 x 2 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: 5 byte pairs (level used while the flag is set, level used while clear): [0-1] alternator FR signal 0C5h, flag 22Ah.0 set above F0h, cleared at or below E0h; [2-3] low-cam rpm code, 22Ah.1 set above 73h, cleared at 66h; [4-5] low-cam rpm code, 22Ah.2 set above E0h, cleared at DDh; [6-7] filtered ELD signal 0F7h, 22Ah.3 set below 30h, cleared at 38h; [8-9] ELD signal, 22Ah.4 set below 70h, cleared at 78h.

Code: 2AB1..56E9 run the comparator array CAL 5277 three times with inputs 0C5h (ADCR2H), 236h and 0F7h. 22Ah.0 blocks the alternator step at 2C4A, 22Ah.1 enables the deceleration valve opening (2EA4), 22Ah.2 forces the fixed command 11EBh (2E6F), 22Ah.3 and 22Ah.4 raise the idle target to 810 and 750 rpm (5E7F, 5E97).

In the emulator: With its values raised by a quarter: spark +1.9° at stop in gear (automatic drive) and +1.8° at idle in gear (automatic drive) (and in 6 more legs); idle valve duty +5.3 points at full throttle (second warm drive) and +5.2 points at full throttle (and in 26 more legs).

## 0x6643 Idle Valve Base Opening vs Coolant Temp (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2B30 selects it when 216h.3 is clear (manual); same use as 665Eh: VCAL 1 with 0C1h at 2B38 stores 276h.

In the emulator: With its values raised by a quarter: idle valve duty +1.0 points at tepid idle (cold drive) and +1.0 points at cold cruise (cold drive) (and in 4 more legs).

## 0x665E Idle Valve Base Opening vs Coolant Temp (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2B27 keeps it when 216h.3 (automatic) is set; VCAL 1 with 0C1h at 2B38 stores 276h, the base term of the valve command once the after-start phase is over (21Ah.0 set: 2EE7, 2FC2, 2E8D).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6679 Idle Valve Opening While Cranking vs Coolant (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2E62 selects it when 216h.3 is clear (manual); same use as 6694h (27Ah at 2E68).

In the emulator: With its values raised by a quarter: idle valve duty +3.6 points at cranking (cold drive) and +3.1 points at after start (cold drive) (and in 5 more legs).

## 0x6694 Idle Valve Opening While Cranking vs Coolant (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2E56: while 217h.5 (cranking or stalled) is set; 2E5C when 216h.3 is set, VCAL 1 with 0C1h at 2E67 into 27Ah, plus 700h/500h from CAL 516b, stored as the command 25Eh (2EC1). 27Ah also seeds the feedback term after the start (2FAA).

In the emulator: With its values raised by a quarter: idle valve duty +1.0 points at idle neutral (automatic drive) and +0.7 points at after start (automatic drive) (and in 1 more leg).

## 0x66AF After-Start Idle Valve Base Opening vs Coolant (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2B33 selects it when 216h.3 is clear (manual); same use as 66CAh: VCAL 1 with 0C1h at 2B3F stores 278h, the base term while 21Ah.0 is clear.

In the emulator: With its values raised by a quarter: idle valve duty +0.4 points at idle ac.

## 0x66CA After-Start Idle Valve Base Opening vs Coolant (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2B2A/2B3F: VCAL 1 with 0C1h stores 278h, the base term instead of 276h while 21Ah.0 is clear (2EDB, 2FBD). 21Ah.0 is cleared while cranking (2AFF) and set at 2B23 by road speed, 2000 rpm, an automatic out of park/neutral, a fault, or a warm engine once counter 0E9h is full; calling that phase 'after start' is my reading. Automatic by 216h.3.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x66E5 Idle Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

The idle speed the engine computer aims for at each coolant temperature in normal running. From the code, it is used only while the engine is cold; warm, the target is one of four numbers inside the instructions at 0x2B5C to 0x2BAB (810, 750, 700 and 665 rpm).

In the emulator: With its values raised by a quarter: spark -1.3° at tepid idle (cold drive); idle valve duty -6.6 points at tepid idle (cold drive) and -2.0 points at cool idle (cold drive).

## 0x66FA Idle Speed vs Coolant Temperature (After Start)

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

The idle speed the engine computer aims for at each coolant temperature in the phase after starting, before a flag (21Ah.0) is set; road speed is one of the things that sets it. CROME calls this table idle speed while moving, which the code does not bear out.

In the emulator: With its values raised by a quarter: spark +0.9° at after start (second warm drive) and +0.9° at after start (automatic drive) (and in 1 more leg); idle valve duty -4.2 points at cold idle (cold drive) and -2.4 points at after start (cold drive) (and in 5 more legs).

## 0x672B Off-Idle Engine Speed vs Coolant, Lower (After Start)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: engine speed, low-cam rpm code (92h cold to 4Dh hot, about 2560 to 1200 rpm); threshold used while flag 21Ah.2 is set. Breakpoints: coolant temperature.

Code: 59C5: X2 = table when 21Ah.0 is clear (cleared while cranking at 2AF5-2B00, set again at 2B23); 2BDE LB A,0C1h, VCAL 0 -&gt; low byte of 292h. 08F9-0903: 21Ah.2 = rpm code 236h above 292h low byte (set) or high byte (clear); the wiki describes 21Ah.2 as ECT v RPM, 1 = RPM above threshold. Also 1B4F, 30DB. tbl\_670f is the same pair for 21Ah.0 set.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6739 Off-Idle Engine Speed vs Coolant, Upper (After Start)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: engine speed, low-cam rpm code (9Ah cold to 5Ah hot, about 2810 to 1400 rpm); threshold used while flag 21Ah.2 is clear. Breakpoints: coolant temperature.

Code: 2BE4: X1 = X2 + 0Eh (second half of tbl\_672b), LB A,0C1h, VCAL 0 -&gt; high byte of 292h (2BEB-2BEE); 08FC: taken as the threshold when 21Ah.2 is clear, so it is the upper point of the hysteresis whose lower point is 672B. Selected with 672B when 21Ah.0 is clear (59BC).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6747 Idle Feedback Gains (Small RPM Error)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: High

Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Values shown as stored. Shown in percent of the idle valve range per millisecond of crank period error (or change, for the derivative): the word / 65536 is valve command counts (3FFFh = 100 %) per period count, and a period count is 32 us of one revolution (rpm = 1875000 / period).

Code: Selected at 2F6E when period error 0B2h is within the 5D4C/5D68 threshold (5D41..2F6C), the steady idle case; consumed by 2FED..300D into integrator 284h and command 25Ch.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x674D Idle Feedback Gains (Large RPM Error)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: High

Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Values shown as stored.

Code: Selected at 2F5D and kept by 2F6C when period error 0B2h exceeds the threshold curve 5D4C/5D68 looked up from target period 258h (5D41); consumed by 2FED..300D into integrator 284h and command 25Ch.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6753 Idle Feedback Gains (After Start, RPM Above Target)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium

Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Values shown as stored.

Code: Selected at 2F4F when the car is stationary (21Ah.3 clear), 21Ah.0 clear, run timer 0E9h &lt; 14h and crank period below target 258h (21Ah.5); consumed by 2FED..300D like the other gain sets.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6759 Idle Feedback Gains (Vehicle Moving or RPM High)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium

Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Values shown as stored.

Code: Selected at 2F83 when 21Ah.3 is set (road speed above 5 km/h, 2AAB/5E0E), when the throttle is open with rpm above target (2F3B), or when rpm is above target by more than curve 5D8F with countdown 296h running (2F74..2F82); consumed by 2FED..300D.

In the emulator: With its values raised by a quarter: idle valve duty +4.4 points at cold lift off (cold drive).

## 0x675F Idle Feedback Gains (Default)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium

Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Values shown as stored.

Code: DP is preset to it at 2F29 and kept when the throttle is open with rpm below target (5D33, 218h.2 set, 21Ah.5 clear) or just after start with rpm below target (2F4C); 2FED..300D multiply the words by 0B0h/0B2h and 3012..3040 add them to the idle integrator 284h, which ends in valve command 25Ch.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6765 Idle Feedback Gains (After Brake Release)

- Shape: grid, 1 x 3 words
- Units: % per ms (shown = stored x 100 / 65536 / 16383 / 0.032)
- Confidence: Medium

Values: 3 words, low byte first: derivative gain (x crank-period change 0B0h), proportional gain (x crank-period error 0B2h), integral gain (x 0B2h, summed into 284h:288h); each word / 65536 valve-command counts per period count. Values shown as stored.

Code: Selected at 2F58 while timer 2D6h is non-zero; 2D6h is loaded with 8 at 295F when input 211h.4 (brake switch per the wiki) drops; consumed by 2FED..300D.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x676B Idle Learning Vacuum Threshold Offset vs Barometer

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: Medium

Values: counts subtracted from the manifold-vacuum (0A6h) threshold A8h (automatic) or B8h (manual). Breakpoints: barometric sample 0A4h (2 points, clamped). Values shown as stored. Shown in kPa: the manifold vacuum 0A6h is a difference of two readings on the MAP code's scale.

Code: 5A11 loads 0A4h, VCAL 2 at 308F leaves the result in r6, 3090..309F subtract it from A8h/B8h and compare with 0A6h to pick the step (40h or 10h) with which 4F51 at 30BC moves the learned idle valve position 30Ch; the purpose of the vacuum test is inferred.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in the cold drive, with the automatic gearbox.

## 0x676F Idle Speed Drop Catch Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: pairs (temperature byte, low-cam rpm code): speed the engine must fall through. Breakpoints: coolant temperature.

Code: 2DDA/2DDF: VCAL 0 with 0C1h, compared with 236h at 2DE0 into 22Bh.6 (previous state in 22Bh.7); the catch at 2DF0 starts when the speed drops below it with 21Ah.0 set. Stock bytes equal 670Fh.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x677D Idle Speed Drop Catch Minimum Drop Rate vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: µs per rev over 3 samples (shown = stored x 32)
- Confidence: High

Values: triplets (temperature byte, little-endian word): crank period increase over 3 samples (0B0h) that triggers the catch. Breakpoints: coolant temperature. Values shown as stored. Shown as the rise of the time of one revolution over three samples (32 us per period count).

Code: 2DF0/2DF5: VCAL 1 with 0C1h, compared with 0B0h at 2DF6 (only while speed is falling, 21Bh.7 clear); a faster drop goes to 2E0A, which opens the valve.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6792 Idle Speed Drop Catch Window vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ms (shown = stored x 10.24)
- Confidence: Medium

Values: pairs (temperature byte, timer byte): reload of countdown 2E0h, timer ticks. Breakpoints: coolant temperature. Values shown as stored. Shown in milliseconds: the value is loaded into 2E0h (0x2DFB), which the 10.24 ms timer task counts down.

Code: 2DCC/2DD1: VCAL 0 with 0C1h into 294h, copied to 2E0h at 2DFB whenever the catch is not active; the catch term 260h is kept only while 2E0h is not zero (2E25). The tick length of 2E0h was not traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x67A0 Idle Speed Drop Catch Gain vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: % per ms (shown = stored x 100 / 16383 / 0.032)
- Confidence: High

Values: pairs (temperature byte, gain byte): valve opening per count of crank period increase 0B0h, result limited to 2000h. Breakpoints: coolant temperature. Values shown as stored. Shown in percent of the idle valve range per millisecond of rise of the revolution time: valve counts (3FFFh = 100 %) per period count of 32 us.

Code: 2E0A/2E0F: VCAL 0 with 0C1h, multiplied by 0B0h at 2E15, clamped to 2000h and stored in 260h (2E2C), which is added to the valve command at 3044 and 2E8A.

In the emulator: With its values raised by a quarter: idle valve duty +2.1 points at idle neutral 2 (automatic drive).

## 0x67AE Alternator Load Speed Factor (ELD, Idle Target Low)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code).

Code: 2C09: chosen when 258h is A08h or more (target 730 rpm or less) and 217h.6 is set; same use as 67C6h (2C25, 2C29).

In the emulator: With its values raised by a quarter: idle valve duty +0.8 points at low battery and +0.7 points at stall test (automatic drive) (and in 11 more legs).

## 0x67BA Alternator Load Speed Factor (ELD, Idle Target Mid)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code).

Code: 2BFE: chosen when 258h is 964h..A07h (target 731..780 rpm) and 217h.6 is set; same use as 67C6h (2C25, 2C29). The placeholder input (coolant temperature) is wrong.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x67C6 Alternator Load Speed Factor (ELD, Idle Target High)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code).

Code: 2BF3: chosen when the idle target period 258h is below 964h (target above 780 rpm) and 217h.6 (ELD in use, option 6015h; see 3CE5) is set; VCAL 0 with 236h at 2C25, MULB by 0C5h at 2C29, the product indexes 680Eh. The placeholder input (coolant temperature) is wrong.

In the emulator: With its values raised by a quarter: idle valve duty +1.4 points at after start (cold drive) and +0.9 points at cold lift off (cold drive) (and in 21 more legs).

## 0x67D2 Alternator Load Speed Factor (No ELD, Idle Target Low)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code).

Code: 2C1D: used when 217h.6 is clear and 258h is 964h or more (target 780 rpm or less); same use as 67C6h. Stock bytes equal 67BAh.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x67DE Alternator Load Speed Factor (No ELD, Idle Target High)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: pairs (rpm code, factor byte); factor / 128 multiplies the alternator FR signal 0C5h. Breakpoints: engine speed (low-cam rpm code).

Code: 2C12: replaces the ELD set when 217h.6 is clear (2C0F) and 258h is below 964h; same use as 67C6h (2C25, 2C29). Stock bytes equal 67C6h.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x67EA Idle Valve Alternator Load Addition (ELD, Target Low)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128.

Code: 2C0C/2C36: VCAL 1 on the product from 67AEh, then as 680Eh (5E23, 2C3A, 268h).

In the emulator: With its values raised by a quarter: idle valve duty +0.5 points at idle brake (second warm drive) and +0.5 points at idle again (second warm drive) (and in 1 more leg).

## 0x67FC Idle Valve Alternator Load Addition (ELD, Target Mid)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128.

Code: 2C01/2C36: VCAL 1 on the product from 67BAh, then as 680Eh (5E23, 2C3A, 268h).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x680E Idle Valve Alternator Load Addition (ELD, Target High)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128.

Code: 2BF6/2C36: VCAL 1 on the product from 67C6h; the result is scaled by the coolant curve 5E3Eh (5E23), halved when P0.2 is set (2C3A) and slewed into 268h, which is added to the valve command (315A). Paired with 67C6h. The placeholder input (coolant temperature) is wrong.

In the emulator: With its values raised by a quarter: idle valve duty +0.8 points at after start (cold drive) and +0.6 points at cold idle (cold drive) (and in 5 more legs).

## 0x6820 Idle Valve Alternator Load Addition (No ELD, Target Low)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128.

Code: 2C20/2C36: VCAL 1 on the product from 67D2h, then as 680Eh. The placeholder input (engine speed) is wrong.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6832 Idle Valve Alternator Load Addition (No ELD, Target High)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (load byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: alternator load = FR signal x speed factor / 128.

Code: 2C15/2C36: VCAL 1 on the product from 67DEh, then as 680Eh. The placeholder input (engine speed) is wrong: the breakpoints are the FR signal times the speed factor.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6844 Idle Valve A/C Addition vs Intake Air Temp (Automatic)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh), before the speed factor 6862h. Breakpoints: intake air temperature.

Code: 2CBA: only while 226h.4 is set (A/C switch 211h.2 on, set at 4309 beside the A/C clutch output P0.0); 2CBD when 216h.3 is set, VCAL 1 with 0C0h at 2CC8, times 6862h, plus the switch-on step [3D0h], stored in 266h and added to the command at 3107.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6853 Idle Valve A/C Addition vs Intake Air Temp (Manual)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh), before the speed factor 6862h. Breakpoints: intake air temperature.

Code: 2CC3 selects it when 216h.3 is clear (manual); same use as 6844h. Stock bytes equal 6844h.

In the emulator: With its values raised by a quarter: idle valve duty +0.6 points at idle ac.

## 0x6862 Idle Valve A/C Addition Speed Factor

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: (shown = stored / 128)
- Confidence: High

Values: pairs (rpm code, factor byte); factor / 128 multiplies the A/C addition. Breakpoints: engine speed (low-cam rpm code).

Code: 2CCB/2CD0: VCAL 0 with 236h, multiplied at 2CD7 by twice the value from 6844h/6853h; the high word goes into 266h (2D0E), the A/C term of the valve command.

In the emulator: With its values raised by a quarter: idle valve duty +0.6 points at idle ac.

## 0x689B Dashpot Step vs Throttle Closing Rate (Automatic)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 2 triplets (rate byte, little-endian word), input clamped to 08h..40h: step added to the dashpot term, idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: throttle movement per sample, 0BDh.

Code: 2D88 when 216h.3 is set; VCAL 3 with 0BDh at 2D93 gives er3, which 2DA5 adds to 262h every 3 ticks (2E1h) while the car moves (21Ah.3) and the throttle is not opening (21Bh.1 clear), and 2DAA subtracts while it opens.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x68A1 Dashpot Step vs Throttle Closing Rate (Manual)

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: as stored)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 2 triplets (rate byte, little-endian word), input clamped to 08h..40h: step added to the dashpot term, idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: throttle movement per sample, 0BDh.

Code: 2D8E when 216h.3 is clear (manual); same use as 689Bh (VCAL 3 at 2D93, 262h at 2DA5/2DAA).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x68A7 Dashpot Maximum Opening vs Engine Speed

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: triplets (rpm code, little-endian word): upper limit of the dashpot term, idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: engine speed (low-cam rpm code).

Code: 2D81/2D86: VCAL 1 with 236h into DP; 2DA6/2DC9 and 5D29 clamp the dashpot term 262h to it. 262h is added to the valve command at 3049 when idle feedback is off (228h.5 clear).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x68B6 Idle Valve Opening on Deceleration vs Speed (High Cam)

- Shape: curve, 8 points of breakpoint byte + word (breakpoints: linear rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: triplets (rpm code, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh), 0 = no deceleration opening. Breakpoints: engine speed (linear rpm code 0AAh, 35.21 rpm per step).

Code: 2E95..2EA7: with the high-speed flag 21Ah.2 set, 21Ch.4 set, coolant below 2Eh, road speed 5 km/h or more and 22Ah.1 set; used when 21Fh.1 (high cam) is set, VCAL 1 with 0AAh at 2EB4 into 274h, added to the learned value [30Ch] as command 25Eh. What sets 21Ch.4 was not traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x68CE Idle Valve Opening on Deceleration vs Speed (Low Cam)

- Shape: curve, 8 points of breakpoint byte + word (breakpoints: low-cam rpm code, RPM)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: 8 triplets (rpm code, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh), 0 = no deceleration opening. Breakpoints: engine speed (low-cam rpm code).

Code: 2EAF selects it when 21Fh.1 is clear, with 236h as input (2EB2); same use as 68B6h (274h at 2EB5; 228h.6 at 2EB9 makes 3151 use it as the command).

In the emulator: With its values raised by a quarter: idle valve duty +1.5 points at lift off (automatic drive) and +1.3 points at coast 2 (second warm drive) (and in 2 more legs).

## 0x68E6 Idle Valve After-Start Air vs Coolant Temperature

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: word added to the idle valve command (same units as 25Ch, 3FFFh = full scale). Breakpoints: coolant temperature.

Code: 30C2..30CA: while cranking/stalled (217h.5) VCAL 1 with 0C1h loads the word into 27Ch, which 3104 adds to the valve command sum 280h; after start it is decayed by the two step tables.

In the emulator: With its values raised by a quarter: idle valve duty +1.9 points at cranking (cold drive) and +1.7 points at after start (cold drive) (and in 13 more legs).

## 0x68F8 Idle Valve After-Start Air Decay Step (Fast)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % per firing (shown = stored / 163.83)
- Confidence: High

Values: word subtracted from the after-start air 27Ch per pass. Breakpoints: coolant temperature. Values shown as stored. Shown on the idle valve opening's scale, taken off the after-start air 27Ch on each pass of the engine calculation (0x30D3, twice per revolution).

Code: 30D3..30E8: with run timer 0E8h &lt; 0Ch, VCAL 1 with 0C1h gives the step subtracted from 27Ch; this table is used when feedback is active (228h.5) and rpm code 236h &gt;= 292h. The placeholder input is wrong: 236h only selects the table, the breakpoints are coolant temperature (30E2).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x690A Idle Valve After-Start Air Decay Step (Slow)

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % per firing (shown = stored / 163.83)
- Confidence: High

Values: word subtracted from the after-start air 27Ch per pass. Breakpoints: coolant temperature. Values shown as stored.

Code: 30DF..30E8: same lookup as the fast table (0C1h, VCAL 1, subtracted from 27Ch), chosen when idle feedback is off (228h.5 clear) or rpm code 236h is below 292h.

In the emulator: With its values raised by a quarter: idle valve duty +4.5 points at cold lift off (cold drive) and -1.2 points at idle in gear (automatic drive) (and in 10 more legs).

## 0x691C Idle Valve Air Addition vs Intake Air Temperature

- Shape: curve, 6 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: word added to the idle valve command (all zero in this ROM). Breakpoints: intake air temperature.

Code: 30ED..30F3: VCAL 1 with 0C0h stores 27Eh, which 3101 adds to the valve command sum 280h; every value is 0000h so the effect cannot be observed.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x692E Idle Valve Barometric Correction Factor

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: (shown = stored / 128)
- Confidence: High

Values: multiplier byte / 128 (80h = 1.00 at F2h, 96h = 1.17 at 91h). Breakpoints: barometric sample 0A4h (2 points, clamped).

Code: 3165..316B: VCAL 2 with 0A4h stores 290h; 318F..319F multiply the valve command by 290h / 128 and 3183..318D use its low 7 bits to weight the altitude term 272h before the sum goes to 25Ch.

In the emulator: With its values raised by a quarter: idle valve duty +13.2 points at cold tip in (cold drive) and +13.2 points at cold lift off (cold drive) (and in 42 more legs).

## 0x6932 Idle Valve Altitude Air Reference vs Coolant (Manual)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: valve-command word; (value - learned position 30Ch) x 2 x (baro factor - 80h) / 256 is added to the command. Breakpoints: coolant temperature.

Code: 3173..318D: same computation as the automatic table, chosen when 216h.3 is clear; result 272h is added to command 25Ch at 31A0.

In the emulator: With its values raised by a quarter: idle valve duty +0.7 points at cranking (cold drive) and +0.7 points at after start (cold drive) (and in 5 more legs).

## 0x694D Idle Valve Altitude Air Reference vs Coolant (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: Medium

Values: valve-command word; (value - learned position 30Ch) x 2 x (baro factor - 80h) / 256 is added to the command. Breakpoints: coolant temperature.

Code: 316D..318D: chosen when 216h.3 (automatic) is set; VCAL 1 with 0C1h, minus [30Ch], doubled, scaled by the low 7 bits of 290h into 272h, which 31A0 adds to command 25Ch. Reading as an altitude term rests on the 290h weighting (zero at sea level).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6968 Idle Valve Target Current vs Valve Command

- Shape: grid, 8 x 2 words
- Units: per column: Valve command (%): %; Target current (V at the sense input): V
- Confidence: High

Values: target coil current word 25Ah; 8 entries of (command word, current word), low byte first. Breakpoints: idle valve command word 25Ch (0..3FFFh). Values shown as stored.

Code: 31C0..31C8: command 25Ch is interpolated by 4EFE (word/word curve) and stored in 25Ah, the target that the current loop at 2889 compares with the scaled AI4 sample (table 6988) and that the valve fault check at 3C5E reads.

In the emulator: With its values raised by a quarter: idle valve duty +6.9 points at cold lift off (cold drive) and +3.8 points at low battery (and in 43 more legs).

## 0x6988 Idle Valve Current Sense Scale vs PWM On-Time

- Shape: grid, 8 x 2 words
- Units: per column: On-time (µs): µs; Factor: stored/32768
- Confidence: High

Values: 8 pairs of little-endian words (on-time descending, factor); factor / 32768 multiplies the coil-current sample 0CCh (ADCR4). Breakpoints: idle valve PWM on-time, word 0C8h (timer counts, period A00h). Values shown as stored. The on-time is in counts of 0.8 us of a 2.048 ms period (about 488 Hz).

Code: 286D loads 0C8h, CAL 4efe interpolates the word pairs, 2875 multiplies by 0CCh and stores the measured valve current in 3CEh; 2889 compares it with the target current 25Ah to move the on-time 0C8h (added to TMR1 at 0148). The wiki lists 6988h as 'something to do with IACV pulse'.

In the emulator: With its values raised by a quarter: idle valve duty -4.8 points at lift off and -4.6 points at after start (cold drive) (and in 42 more legs).

## 0x6A79 Idle Ignition Correction vs Speed Error (Below Target)

- Shape: grid, 4 x 2 words
- Units: per column: Speed error (µs per rev): µs per rev; Correction (degrees): °
- Confidence: High

Values: ignition advance, byte / 4 deg, limited to 8 (2 deg) by the code: 0 at error 0, 0Ch at 0136h, 0 from 0200h up. Breakpoints: idle speed error 0B2h: crank period word, actual 0ACh minus target period 258h, limited to 0300h; 4 points of (word x, word y). Values shown as stored.

Code: 0BA0..0BB4: X1 = tbl\_6a79 when 21Ah.5 is clear (engine slower than the target idle period 258h) ; CAL 4efe ; min(r6,8) ; stored unnegated in 240h and added at 0EFA. eCtune IdleIgnCorrectionTable (6AECh in its ROM) is read at the same point.

In the emulator: With its values raised by a quarter: spark +0.4° at tepid idle (cold drive); dwell -1 % at tepid idle (cold drive).

## 0x6A89 Idle Ignition Correction vs Speed Error (Above Target)

- Shape: grid, 4 x 2 words
- Units: per column: Speed error (µs per rev): µs per rev; Correction (degrees): °
- Confidence: High

Values: ignition retard, byte / 4 deg, limited to 8 (2 deg) by the code: 0 at error 0, 0Ch at 0100h, 0 from 0200h up. Breakpoints: idle speed error 0B2h: crank period word, target period 258h minus actual 0ACh, limited to 0300h; 4 points of (word x, word y). Values shown as stored.

Code: 0B8F..0BB4: with coolant 0C1h &lt; 5Ch, idle flag 218h.0 set and SCS off, L A,0B2h ; X1 = tbl\_6a89 when 21Ah.5 is set (0ACh &lt; 258h, engine faster than target, 09AB..09AF) ; CAL 4efe ; min(r6,8) ; VCAL 7 negates ; STB A,240h, a signed term of the ignition sum (0EFA). Same routine and table shape as eCtune IdleIgnCorrectionTable (its 6AFCh/6AECh pair at 0B80..0B97 of base273).

In the emulator: With its values raised by a quarter: spark -1.4° at low battery and -1.4° at idle brake (second warm drive) (and in 6 more legs).

Back to [[P30 type tables|P30-type-tables]].
