# P30 type: Automatic Gearbox

The 26 items of the category "Automatic Gearbox" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x609F` | [After-Start Enrichment Decay Rates (Auto, In Gear)](#0x609f-after-start-enrichment-decay-rates-auto-in-gear) | per firing (shown = stored / 2097152) | Medium |
| `0x6403` | [Gear Detection Thresholds](#0x6403-gear-detection-thresholds) | km/h per 1000 rpm (shown = stored x 256000 / 1875000) | High |
| `0x645A` | [Lock-Up Speed, RPM and Throttle Switch Points (Road Speed)](#0x645a-lock-up-speed-rpm-and-throttle-switch-points-road-speed) | km/h (shown = stored) | Medium |
| `0x647C` | [Lock-Up Speed, RPM and Throttle Switch Points (Engine Speed)](#0x647c-lock-up-speed-rpm-and-throttle-switch-points-engine-speed) | RPM (low-cam rpm code) | Medium |
| `0x647E` | [Lock-Up Speed, RPM and Throttle Switch Points (Throttle)](#0x647e-lock-up-speed-rpm-and-throttle-switch-points-throttle) | V (shown = stored x 5 / 256) | Medium |
| `0x6480` | [Lock-Up Throttle Line Margin vs Road Speed](#0x6480-lock-up-throttle-line-margin-vs-road-speed) | V (shown = stored x 5 / 256) | Medium |
| `0x648E` | [Lock-Up Release Throttle vs Road Speed (D3)](#0x648e-lock-up-release-throttle-vs-road-speed-d3) | V (shown = stored x 5 / 256) | High |
| `0x64A6` | [Lock-Up Re-Engage Throttle vs Road Speed (D3)](#0x64a6-lock-up-re-engage-throttle-vs-road-speed-d3) | V (shown = stored x 5 / 256) | High |
| `0x64BE` | [Lock-Up Release Throttle vs Road Speed (D4)](#0x64be-lock-up-release-throttle-vs-road-speed-d4) | V (shown = stored x 5 / 256) | High |
| `0x64D6` | [Lock-Up Re-Engage Throttle vs Road Speed (D4)](#0x64d6-lock-up-re-engage-throttle-vs-road-speed-d4) | V (shown = stored x 5 / 256) | High |
| `0x64EE` | [Lock-Up Throttle Open Threshold vs Road Speed (Clear)](#0x64ee-lock-up-throttle-open-threshold-vs-road-speed-clear) | V above closed (shown = stored x 5 / 1024) | High |
| `0x64F8` | [Lock-Up Throttle Open Threshold vs Road Speed (Set)](#0x64f8-lock-up-throttle-open-threshold-vs-road-speed-set) | V above closed (shown = stored x 5 / 1024) | High |
| `0x6502` | [Lock-Up Slip Control Throttle Low Limit (3rd Gear)](#0x6502-lock-up-slip-control-throttle-low-limit-3rd-gear) | V (shown = stored x 5 / 256) | Medium |
| `0x6510` | [Lock-Up Slip Control Throttle High Limit (3rd Gear)](#0x6510-lock-up-slip-control-throttle-high-limit-3rd-gear) | V (shown = stored x 5 / 256) | Medium |
| `0x651E` | [Lock-Up Slip Control Throttle Low Limit (4th Gear)](#0x651e-lock-up-slip-control-throttle-low-limit-4th-gear) | V (shown = stored x 5 / 256) | Medium |
| `0x652C` | [Lock-Up Slip Control Throttle High Limit (4th Gear)](#0x652c-lock-up-slip-control-throttle-high-limit-4th-gear) | V (shown = stored x 5 / 256) | Medium |
| `0x686C` | [Idle Valve In-Gear Addition vs Coolant Temp (Automatic)](#0x686c-idle-valve-in-gear-addition-vs-coolant-temp-automatic) | % (shown = stored / 163.83) | High |
| `0x6887` | [Idle Valve In-Gear Addition vs Idle Target (Automatic)](#0x6887-idle-valve-in-gear-addition-vs-idle-target-automatic) | per column: Idle target (RPM): RPM; Opening (%): % | High |
| `0x69A8` | [Shift-Up Indicator Condition Thresholds (Vacuum)](#0x69a8-shift-up-indicator-condition-thresholds-vacuum) | kPa (shown = stored x 0.36105) | Medium |
| `0x69B0` | [Shift-Up Indicator Condition Thresholds (Manifold Pressure)](#0x69b0-shift-up-indicator-condition-thresholds-manifold-pressure) | kPa (shown = stored x 0.36105 + 11.43) | Medium |
| `0x69B2` | [Shift-Up Indicator Condition Thresholds (Throttle)](#0x69b2-shift-up-indicator-condition-thresholds-throttle) | V (shown = stored x 5 / 256) | Medium |
| `0x69B4` | [Shift-Up Indicator Condition Thresholds (Engine Speed)](#0x69b4-shift-up-indicator-condition-thresholds-engine-speed) | RPM (low-cam rpm code) | Medium |
| `0x69B8` | [Shift-Up Indicator Condition Thresholds (Road Speed)](#0x69b8-shift-up-indicator-condition-thresholds-road-speed) | km/h (shown = stored) | Medium |
| `0x69BE` | [Shift-Up Indicator Road Speed by Gear and Condition](#0x69be-shift-up-indicator-road-speed-by-gear-and-condition) | km/h (shown = stored) | Medium |
| `0x6B07` | [A/T Brake Stall Ignition Retard vs Throttle](#0x6b07-at-brake-stall-ignition-retard-vs-throttle) | ° (shown = stored / 4) | High |
| `0x6B13` | [Tip-In Ignition Retard Gear Factor](#0x6b13-tip-in-ignition-retard-gear-factor) | (shown = stored / 128) | High |

## 0x609F After-Start Enrichment Decay Rates (Auto, In Gear)

- Shape: grid, 1 x 4 words
- Units: per firing (shown = stored / 2097152)
- Confidence: Medium

Values: 4 little-endian 8.8 fixed-point words, same layout as the manual table. Values shown as stored. Shown as the step taken off the after-start factor on each firing, as in the manual table.

Code: 151F selects it when 116h.3 (automatic) is set and input flag 111h.5 is clear; used by 1522-1552 exactly as the manual table. The meaning of 111h.5 (gear position input) is taken from the pgmfi.org wiki.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x6403 Gear Detection Thresholds

- Shape: grid, 1 x 4 words
- Units: km/h per 1000 rpm (shown = stored x 256000 / 1875000)
- Confidence: High

Values: 4 words, ascending: road speed km/h x crank period / 256 (about 7324 x km/h per rpm); upper limits of gears 1 to 4, above the last = gear 5. Values shown as stored. Shown as road speed per 1000 rpm: the stored word is km/h x crank period / 256, and rpm = 1875000 / period.

Code: 3EB6..3ECB multiplies 0B4h by crank period 0ACh and counts the words it exceeds; 3ED4 stores gear number 1..5 in 24Fh (wiki 'Current gear'). eCtune GearRatioTable (4 words) agrees. Skipped (gear 1) on speed-sensor fault flags 217h.5/214h.0; automatic (216h.3) forces 5.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x645A Lock-Up Speed, RPM and Throttle Switch Points (Road Speed)

- Shape: grid, 17 x 2 bytes
- Units: km/h (shown = stored)
- Confidence: Medium

Values: 19 pairs (clear threshold, set threshold): pairs 0-7 road speed km/h for flags 22Ch.0-7, pairs 8-15 road speed for 22Dh.0-7, pair 16 road speed for 22Eh.0, pair 17 low-cam rpm code 236h for 22Eh.1, pair 18 throttle byte 0B9h for 22Eh.2.

Code: 3272..32A1 walk it with helper 5277 (flag set when the value exceeds the second byte, cleared below the first) against 0B4h, 236h and 0B9h; the flags gate the lock-up routine 32A8..3384 (P0.4). The role of each individual flag was not traced.

In the emulator: With its values raised by a quarter: output lock-up high 48 to 61 % of the time at lift off (automatic drive). The code read this table only with the automatic gearbox.

## 0x647C Lock-Up Speed, RPM and Throttle Switch Points (Engine Speed)

- Shape: grid, 1 x 2 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: 19 pairs (clear threshold, set threshold): pairs 0-7 road speed km/h for flags 22Ch.0-7, pairs 8-15 road speed for 22Dh.0-7, pair 16 road speed for 22Eh.0, pair 17 low-cam rpm code 236h for 22Eh.1, pair 18 throttle byte 0B9h for 22Eh.2.

Code: 3272..32A1 walk it with helper 5277 (flag set when the value exceeds the second byte, cleared below the first) against 0B4h, 236h and 0B9h; the flags gate the lock-up routine 32A8..3384 (P0.4). The role of each individual flag was not traced.

In the emulator: With its values raised by a quarter: output lock-up high 48 to 61 % of the time at lift off (automatic drive). The code read this table only with the automatic gearbox.

## 0x647E Lock-Up Speed, RPM and Throttle Switch Points (Throttle)

- Shape: grid, 1 x 2 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: 19 pairs (clear threshold, set threshold): pairs 0-7 road speed km/h for flags 22Ch.0-7, pairs 8-15 road speed for 22Dh.0-7, pair 16 road speed for 22Eh.0, pair 17 low-cam rpm code 236h for 22Eh.1, pair 18 throttle byte 0B9h for 22Eh.2.

Code: 3272..32A1 walk it with helper 5277 (flag set when the value exceeds the second byte, cleared below the first) against 0B4h, 236h and 0B9h; the flags gate the lock-up routine 32A8..3384 (P0.4). The role of each individual flag was not traced.

In the emulator: With its values raised by a quarter: output lock-up high 48 to 61 % of the time at lift off (automatic drive). The code read this table only with the automatic gearbox.

## 0x6480 Lock-Up Throttle Line Margin vs Road Speed

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: throttle sensor counts (0B9h) subtracted from the lock-up throttle lines. Breakpoints: road speed km/h.

Code: 31DE..31E4 look it up with 0B4h into r4; 3200/3220 subtract it from the D3/D4 throttle lines before comparing with 0B9h to set 22Eh.4/22Eh.6, which reload hold timer 2CEh at 33BB..33C6 in the lock-up solenoid routine (P0.4 at 3387).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x648E Lock-Up Release Throttle vs Road Speed (D3)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle sensor byte 0B9h above which lock-up is released (FAh = never). Breakpoints: road speed km/h.

Code: 31E5..31F8: looked up with 0B4h, compared with 0B9h while 22Eh.5 is clear, sets 22Eh.5; with selector input 211h.6 (D3) 22Eh.5 reloads timer 2CDh at 336B, which blocks lock-up solenoid A (P0.4, 3387).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x64A6 Lock-Up Re-Engage Throttle vs Road Speed (D3)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle sensor byte 0B9h below which lock-up is allowed again. Breakpoints: road speed km/h.

Code: 31EC..31F8: looked up with 0B4h, compared with 0B9h while 22Eh.5 is set (hysteresis partner of the D3 release line), clears 22Eh.5 used at 336B for P0.4.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x64BE Lock-Up Release Throttle vs Road Speed (D4)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle sensor byte 0B9h above which lock-up is released (FAh = never). Breakpoints: road speed km/h.

Code: 3205..3218: looked up with 0B4h, compared with 0B9h while 22Eh.7 is clear, sets 22Eh.7; with 211h.6 clear (D4) 22Eh.7 reloads timer 2CDh at 335C..335F, which blocks lock-up solenoid A (P0.4, 3387).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x64D6 Lock-Up Re-Engage Throttle vs Road Speed (D4)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle sensor byte 0B9h below which lock-up is allowed again. Breakpoints: road speed km/h.

Code: 320C..3218: looked up with 0B4h, compared with 0B9h while 22Eh.7 is set (hysteresis partner of the D4 release line), clears 22Eh.7 used at 335C for P0.4.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x64EE Lock-Up Throttle Open Threshold vs Road Speed (Clear)

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V above closed (shown = stored x 5 / 1024)
- Confidence: High

Values: scaled throttle counts (0BCh) above the learned closed position [311h]. Breakpoints: road speed km/h. Values shown as stored. Throttle sensor volts above the learned closed position (10-bit counts of 5 / 1024 V).

Code: 325B..326F: used while 22Eh.3 is set; value + [311h] is compared with 0BCh and the result written to 22Eh.3 (throttle open), which selects the powered or coasting lock-up conditions at 3335 for P0.4.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x64F8 Lock-Up Throttle Open Threshold vs Road Speed (Set)

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V above closed (shown = stored x 5 / 1024)
- Confidence: High

Values: scaled throttle counts (0BCh) above the learned closed position [311h]. Breakpoints: road speed km/h. Values shown as stored.

Code: 3263..326F: used while 22Eh.3 is clear (the higher, switch-on side of the hysteresis); value + [311h] compared with 0BCh sets 22Eh.3, tested at 3335.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x6502 Lock-Up Slip Control Throttle Low Limit (3rd Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: throttle sensor byte 0B9h, lower edge of the slip-control window. Breakpoints: road speed km/h.

Code: 3228..322C store it in 29Fh; 3235..323E set 22Fh.3 when 29Fh &lt; 0B9h &lt;= 2A0h, and 3413/342E use 29Fh - 0B9h to shape the slip target for lock-up solenoid B duty (298h -&gt; 0DFh at 35A0). Used when 22Fh.7 is set, whose speed ratio constant 397Eh against 57D6h (34E4) gives 1.53 = 3rd/4th; the gear label is inferred from that.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x6510 Lock-Up Slip Control Throttle High Limit (3rd Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: throttle sensor byte 0B9h, upper edge of the slip-control window. Breakpoints: road speed km/h.

Code: 322E..3233 store it in 2A0h; 3235..323E use it as the upper bound of 22Fh.3 and 3539/3549 use 2A0h - 0B9h for the solenoid B duty when 22Fh.7 is set.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x651E Lock-Up Slip Control Throttle Low Limit (4th Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: throttle sensor byte 0B9h, lower edge of the slip-control window. Breakpoints: road speed km/h.

Code: 3241..3246: input is road speed (r4 = 0B4h saved at 3227), stored in 2A1h; 324F..3258 set 22Fh.4 when 2A1h &lt; 0B9h &lt;= 2A2h, and 3422 uses 2A1h when 22Fh.7 is clear (ratio constant 57D6h).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x652C Lock-Up Slip Control Throttle High Limit (4th Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: throttle sensor byte 0B9h, upper edge of the slip-control window. Breakpoints: road speed km/h.

Code: 3248..324D: input is road speed (r4 = 0B4h), stored in 2A2h; upper bound of 22Fh.4 at 324F and read at 3543 for the solenoid B duty when 22Fh.7 is clear.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x686C Idle Valve In-Gear Addition vs Coolant Temp (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High

Values: 9 triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature.

Code: 2D39: reached only for an automatic (2D12) with the park/neutral input 211h.5 clear (5CF8); VCAL 1 with 0C1h; the result, or the larger value from 6887h when warm, is stored in 264h and added to the command at 30F5.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x6887 Idle Valve In-Gear Addition vs Idle Target (Automatic)

- Shape: grid, 5 x 2 words
- Units: per column: Idle target (RPM): RPM; Opening (%): %
- Confidence: High

Values: 5 pairs of little-endian words (target period descending, value): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: idle target crank period, word 258h (rpm = 1875000 / value). Values shown as stored.

Code: 2D44: when coolant 0C1h is below 34h (warm), CAL 4efe interpolates the word pairs with 258h; 2D4C keeps the larger of this and the 686Ch value, stored in 264h (2D51).

In the emulator: With its values raised by a quarter: idle valve duty +1.9 points at kick down (automatic drive) and +1.8 points at cruise 100 (automatic drive) (and in 6 more legs). The code read this table only with the automatic gearbox.

## 0x69A8 Shift-Up Indicator Condition Thresholds (Vacuum)

- Shape: grid, 4 x 2 bytes
- Units: kPa (shown = stored x 0.36105)
- Confidence: Medium

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused).

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the shift-up indicator switched on.

## 0x69B0 Shift-Up Indicator Condition Thresholds (Manifold Pressure)

- Shape: grid, 1 x 2 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Medium

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused).

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the shift-up indicator switched on.

## 0x69B2 Shift-Up Indicator Condition Thresholds (Throttle)

- Shape: grid, 1 x 2 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused).

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the shift-up indicator switched on.

## 0x69B4 Shift-Up Indicator Condition Thresholds (Engine Speed)

- Shape: grid, 2 x 2 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused).

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the shift-up indicator switched on.

## 0x69B8 Shift-Up Indicator Condition Thresholds (Road Speed)

- Shape: grid, 3 x 2 bytes
- Units: km/h (shown = stored)
- Confidence: Medium

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused).

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the shift-up indicator switched on.

## 0x69BE Shift-Up Indicator Road Speed by Gear and Condition

- Shape: grid, 10 x 4 bytes
- Units: km/h (shown = stored)
- Confidence: Medium

Values: 40 road-speed bytes (km/h): index = condition offset (0, 4, 8, 0Ch, 10h, 14h, 18h, 1Ch or 22h, chosen from coolant/intake temperature, vacuum flags and 216h.0) + gear - 1 (+2 in two cases); all FFh in stock.

Code: 4768: ADD A,#tbl\_69be with A = X1 offset + gear 24Fh - 1 (4740-4763), byte stored in 3A9h and compared with road speed 0B4h at 4795 (flag 22Fh.6), which with neutral switch 211h.5 and brake 211h.4 timers decides P0.5 at 47E8.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the shift-up indicator switched on.

## 0x6B07 A/T Brake Stall Ignition Retard vs Throttle

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: ° (shown = stored / 4)
- Confidence: High

Values: ignition retard, byte / 4 deg: 0 at 00h, 15h at 26h, 2Ah at 33h, 40h (16 deg) at 4Dh, 0Ch at 9Ah, 0 at FFh. Breakpoints: throttle position (0B9h, high byte of the throttle sample), 6 points.

Code: 0D55..0D79: automatic (216h.3), not in park/neutral (211h.5 clear), brake switch on (211h.4), vehicle stopped (21Ah.3 clear), coolant 0C1h &lt; 2Eh, rpm code above 5Ah/60h (222h.1) and throttle inside 24h/26h..9Ah/97h (222h.2): LB A,0B9h ; MOV X1,#tbl\_6b07 ; VCAL 0 ; STB A,23Ch, a retard term summed at 0EE5. Placeholder gave no input: it is throttle, not engine speed.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6B13 Tip-In Ignition Retard Gear Factor

- Shape: grid, 1 x 5 bytes
- Units: (shown = stored / 128)
- Confidence: High

Values: one byte per gear 1..5 (factor / 128: 0, 1.0, 0.8, 0.5, 0.25), then 3 unused FF bytes.

Code: 3ED6 reads it with the gear index and stores 250h; 0DF3..0E03 multiplies the rpm curve tbl\_6ae7 (VCAL 0 on 236h) by 250h / 128 inside the tip-in retard block 0DA1..0E2E (manual only, warm, 5..120 km/h, 1000..4000 rpm). Matched mechanically to eCtune TpsRetardParamC.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

Back to [[P30 type tables|P30-type-tables]].
