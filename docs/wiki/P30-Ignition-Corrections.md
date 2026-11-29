# P30 type: Ignition Corrections

The 30 items of the category "Ignition Corrections" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x5869` | [Torque Reduction Ignition Retard vs RPM (Stage 2, Flag 223h.4 Clear)](#0x5869-torque-reduction-ignition-retard-vs-rpm-stage-2-flag-223h4-clear) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x5895` | [Torque Reduction Ignition Retard vs RPM (Stage 2, Flag 223h.4 Set)](#0x5895-torque-reduction-ignition-retard-vs-rpm-stage-2-flag-223h4-set) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x58E6` | [Minimum Ignition Advance (Low Cam)](#0x58e6-minimum-ignition-advance-low-cam) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x58FA` | [Minimum Ignition Advance (Low Cam, Torque Reduction)](#0x58fa-minimum-ignition-advance-low-cam-torque-reduction) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x5B2E` | [Tip-In Ignition Retard Hold Count by Gear](#0x5b2e-tip-in-ignition-retard-hold-count-by-gear) | as stored (firings) | Hand-named, read from the code |
| `0x5B34` | [Tip-In Ignition Retard Throttle Factor](#0x5b34-tip-in-ignition-retard-throttle-factor) | (shown = stored / 128) | Hand-named, read from the code |
| `0x656E` | [Torque Reduction Ignition Retard vs RPM (Flag 223h.4 Clear)](#0x656e-torque-reduction-ignition-retard-vs-rpm-flag-223h4-clear) | ° (shown = stored / 4) | Medium |
| `0x659A` | [Torque Reduction Ignition Retard vs RPM (Flag 223h.4 Set)](#0x659a-torque-reduction-ignition-retard-vs-rpm-flag-223h4-set) | ° (shown = stored / 4) | Medium |
| `0x65E1` | [Torque Reduction Base Ignition vs RPM (High Cam)](#0x65e1-torque-reduction-base-ignition-vs-rpm-high-cam) | ° BTDC (shown = stored x 0.25 - 6) | Medium |
| `0x660D` | [Torque Reduction Base Ignition vs RPM (Low Cam)](#0x660d-torque-reduction-base-ignition-vs-rpm-low-cam) | ° BTDC (shown = stored x 0.25 - 6) | Medium |
| `0x69E6` | [Ignition Dwell vs RPM](#0x69e6-ignition-dwell-vs-rpm) | ° crank (shown = stored x 45 / 64) | High |
| `0x69F6` | [Ignition Dwell Battery Voltage Factor](#0x69f6-ignition-dwell-battery-voltage-factor) | x (shown = stored / 64) | High |
| `0x6A1A` | [Ignition Delay Compensation Advance vs RPM](#0x6a1a-ignition-delay-compensation-advance-vs-rpm) | ° (shown = stored / 4) | High |
| `0x6A28` | [Part Load Ignition Retard vs Coolant Temperature](#0x6a28-part-load-ignition-retard-vs-coolant-temperature) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6A34` | [Part Load Ignition Retard MAP Fade Points](#0x6a34-part-load-ignition-retard-map-fade-points) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6A37` | [Cold Engine Ignition Advance (Light Load)](#0x6a37-cold-engine-ignition-advance-light-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6A45` | [Cold Engine Ignition Advance (High Load)](#0x6a45-cold-engine-ignition-advance-high-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6A53` | [Ignition Temperature Correction MAP Blend Points](#0x6a53-ignition-temperature-correction-map-blend-points) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6A57` | [Hot Engine Ignition Retard (Light Load)](#0x6a57-hot-engine-ignition-retard-light-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6A63` | [Hot Engine Ignition Retard (High Load)](#0x6a63-hot-engine-ignition-retard-high-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6A6F` | [Hot Intake Air Ignition Retard](#0x6a6f-hot-intake-air-ignition-retard) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6A99` | [Minimum Ignition Advance (High Cam)](#0x6a99-minimum-ignition-advance-high-cam) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x6AAD` | [Minimum Ignition Advance (High Cam, Torque Reduction)](#0x6aad-minimum-ignition-advance-high-cam-torque-reduction) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x6AC1` | [Open-Loop Ignition Advance vs RPM](#0x6ac1-open-loop-ignition-advance-vs-rpm) | ° (shown = stored / 4) | Medium |
| `0x6ACD` | [Open-Loop Ignition Advance vs RPM (Sustained Load)](#0x6acd-open-loop-ignition-advance-vs-rpm-sustained-load) | ° (shown = stored / 4) | Medium |
| `0x6AD9` | [Tip-In Ignition Retard Throttle Limit vs Engine Speed](#0x6ad9-tip-in-ignition-retard-throttle-limit-vs-engine-speed) | V (shown = stored x 5 / 256) | Medium |
| `0x6AE7` | [Tip-In Ignition Retard vs Engine Speed](#0x6ae7-tip-in-ignition-retard-vs-engine-speed) | ° (shown = stored / 4) | Medium |
| `0x6AF5` | [High Vacuum Ignition Retard vs RPM](#0x6af5-high-vacuum-ignition-retard-vs-rpm) | ° (shown = stored / 4) | Medium |
| `0x6B34` | [Knock Control Failsafe Retard (High Cam)](#0x6b34-knock-control-failsafe-retard-high-cam) | ° (shown = cell x 0.25) | Hand-named, read from the code |
| `0x6B48` | [Knock Control Failsafe Retard (Low Cam)](#0x6b48-knock-control-failsafe-retard-low-cam) | ° (shown = cell x 0.25) | Hand-named, read from the code |

## 0x5869 Torque Reduction Ignition Retard vs RPM (Stage 2, Flag 223h.4 Clear)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Ignition retard during torque reduction once the request is above the first threshold row (flag 0A0h.1 set, 0x5810 to 0x5822), in place of Torque Reduction Ignition Retard vs RPM. All FFh in the factory ROM. Among the instructions (0x5869) in the ROM with number 230; the P28 type keeps it at 0x675E.

## 0x5895 Torque Reduction Ignition Retard vs RPM (Stage 2, Flag 223h.4 Set)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

The same while flag 223h.4 is set (0x581B adds 2Ch to the table address). Among the instructions (0x5895) in the ROM with number 230.

## 0x58E6 Minimum Ignition Advance (Low Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x700A)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

The lowest ignition angle the engine computer will give after all corrections, for each row of the low-cam maps. This table is among the instructions (0x58E6), not in the calibration area, in the ROM with number 230; do not use it on another ROM without checking.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x58FA Minimum Ignition Advance (Low Cam, Torque Reduction)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x700A)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Used in place of Minimum Ignition Advance (Low Cam) while flag 21Dh.4 is set (0x58C1). Among the instructions (0x58FA) in the ROM with number 230; do not use it on another ROM without checking.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x5B2E Tip-In Ignition Retard Hold Count by Gear

- Shape: grid, 1 x 6 bytes
- Units: as stored (firings)
- Confidence: Hand-named, read from the code

Number of passes the tip-in ignition retard is held before it decays, by the gear index 24Fh (read at 0x5ADC). Among the instructions (0x5B2E) in the ROM with number 230; the P28 type keeps it at 0x6D9F. Loaded into 24Eh, which the engine calculation counts down at 0x0E12.

## 0x5B34 Tip-In Ignition Retard Throttle Factor

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: (shown = stored / 128)
- Confidence: Hand-named, read from the code

Multiplier on the tip-in ignition retard by throttle position (0x5B18 to 0x5B25, multiplied with 237h): 1.00 keeps it whole, 0 removes it. Among the instructions (0x5B34) in the ROM with number 230; the P28 type keeps it at 0x6DA5.

## 0x656E Torque Reduction Ignition Retard vs RPM (Flag 223h.4 Clear)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition retard, byte / 4 deg, stored in 23Bh; stock all FFh (unused). The second curve (659Ah) is taken when 223h.4 is set. Breakpoints: engine speed, low-cam rpm code 236h; two 22-point curves of 44 bytes each.

Code: 597A..0C92..5825: when the request level 1CAh is 1, MOV X1,#tbl\_656e (tbl\_5869 instead when 0A0h.1 is set, +2Ch when 223h.4 = knock retard 243h above 7Fh) ; LB A,236h ; VCAL 0 ; STB A,23Bh (0C9D), one of the retard terms summed at 0EE1 and negated at 5CF3. Level 3 forces FFh (0C95). Level comes from ADCR5H (0BFh) / P4.6 at 107C..1164; who sends it is not shown by the code. Placeholder shape is wrong: these are curves.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x659A Torque Reduction Ignition Retard vs RPM (Flag 223h.4 Set)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition retard, byte / 4 deg, stored in 23Bh; stock all FFh (unused). The second curve (659Ah) is taken when 223h.4 is set. Breakpoints: engine speed, low-cam rpm code 236h; two 22-point curves of 44 bytes each.

Code: 597A..0C92..5825: when the request level 1CAh is 1, MOV X1,#tbl\_656e (tbl\_5869 instead when 0A0h.1 is set, +2Ch when 223h.4 = knock retard 243h above 7Fh) ; LB A,236h ; VCAL 0 ; STB A,23Bh (0C9D), one of the retard terms summed at 0EE1 and negated at 5CF3. Level 3 forces FFh (0C95). Level comes from ADCR5H (0BFh) / P4.6 at 107C..1164; who sends it is not shown by the code. Placeholder shape is wrong: these are curves.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x65E1 Torque Reduction Base Ignition vs RPM (High Cam)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: ° BTDC (shown = stored x 0.25 - 6)
- Confidence: Medium

Values: base ignition byte that replaces the map value in 244h (map scale, byte x 0.25 - 6 deg); stock all FFh (unused). Breakpoints: engine speed, linear rpm code 0AAh (35.21 rpm per step), 22 points.

Code: 0B36 JBS 21Dh.4 -&gt; 0B7E: LB A,0AAh ; MOV X1,#tbl\_65e1 ; (21Fh.1 set) VCAL 0 ; STB A,244h instead of the 2-D lookup at 0B78. 21Dh.4 is the copy of 11Dh.4, set at 1137 when the request level 1CAh from analog input ADCR5H (0BFh) / P4.6 is 2 or more (107C..1164); the same state cuts cylinders with the masks at 65C6h (1143..1154, 0594..05A5). What sends the request (traction control or similar) is not shown by the code; the whole block needs option flag 116h.5 and inline thresholds that are FFh here. Placeholder shape is wrong: it is a 22-pair curve.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x660D Torque Reduction Base Ignition vs RPM (Low Cam)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° BTDC (shown = stored x 0.25 - 6)
- Confidence: Medium

Values: base ignition byte that replaces the map value in 244h (map scale, byte x 0.25 - 6 deg); stock all FFh (unused). Breakpoints: engine speed, low-cam rpm code 236h, 22 points.

Code: 0B83..0B8C: with 21Dh.4 set and 21Fh.1 clear (low cam) LB A,236h ; MOV X1,#tbl\_660d ; VCAL 0 ; STB A,244h. Same feature and same limits of evidence as 65E1; 21Fh.1 selects between the two. Placeholder shape is wrong: it is a 22-pair curve.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x69E6 Ignition Dwell vs RPM

- Shape: curve, 8 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: ° crank (shown = stored x 45 / 64)
- Confidence: High

Values: dwell angle factor, unknown units: 10h up to 387 rpm rising to B8h at 8976 rpm; multiplied by the battery voltage factor 24Bh (from 69F6h, 3EE2) to give the dwell angle 24Ch/24Dh. Breakpoints: engine speed, linear rpm code 0AAh (35.21 rpm per step), 8 points. Values shown as stored. Shown as crank degrees of coil charge with the battery factor at 1.00: the dwell angle is this value x the battery factor. Measured in the emulator from 800 to 3500 rpm, the coil charged for table x battery factor x 45/4096 degrees to within 0.4% (the battery factor is 40h, 1.00, at 14 V); at 5400 rpm it came out 7% shorter.

Code: 0E87..0EB0: LB A,0AAh ; MOV X1,#tbl\_69e6 ; VCAL 0 ; STB A,24Ah ; MULB with 24Bh ; CAL 532d ; ST A,24Ch (and half of it to 24Dh), which CAL 4e2f at 0FB9/0FD9/0FF9 turns into the coil-on timer values next to the spark angle. eCtune names the same table DwellRpm2Table (6A56h, read at 0DC4 of base273) and the battery one DwellBatteryTable. Placeholder input is right.

In the emulator: With its values raised by a quarter: spark +0.5° at stall test (automatic drive); dwell +27 % at stop in gear (automatic drive) and +27 % at idle in gear (automatic drive) (and in 39 more legs).

## 0x69F6 Ignition Dwell Battery Voltage Factor

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: battery voltage, V)
- Units: x (shown = stored / 64)
- Confidence: High

Values: dwell multiplier byte; 8 real pairs (FF..3F), the remaining 10 pairs are padding repeating 00,D9. Breakpoints: battery voltage (0C3h). Shown as a factor, 40h = 1.00 (about 14 V).

Code: 3EDC..3EE2 VCAL 0 on 0C3h, stored in 24Bh; 0E8F..0E9A multiplies it by the rpm dwell curve tbl\_69e6 (24Ah) and stores the dwell word 24Ch. eCtune DwellBatteryTable follows DwellRpm2Table in the same order.

In the emulator: With its values raised by a quarter: spark +0.5° at stall test (automatic drive); dwell +25 % at cold cruise (cold drive) and +25 % at steady load (second warm drive) (and in 39 more legs).

## 0x6A1A Ignition Delay Compensation Advance vs RPM

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: High

Values: ignition advance, byte / 4 deg, added after all limits: 0 up to 669 rpm, 02h at 986, 09h at 1972, 17h at 3979, 25h at 5986, 3Bh (14.75 deg) at 8976; close to a constant 0.25 ms. Breakpoints: engine speed, linear rpm code 0AAh (35.21 rpm per step), 7 points.

Code: 0E7F..0E85: LB A,0AAh ; MOV X1,#tbl\_6a1a ; VCAL 0 ; STB A,245h; 0F9E and 0FAB add 245h to the final advance to give 246h/247h, the angles passed to the timer set-up (CAL 4e2f). CROME lists 0x6A1A for rtP30 as 'Base Ignition Table ... added ALL THE TIME'; eCtune reads its counterpart (6A7Ah, DwellRpmTable) at 0DBA of base273. 'Delay compensation' is my reading of the linear-in-rpm values. Placeholder input is right.

In the emulator: With its values raised by a quarter: spark +2.0° at full throttle (second warm drive) and +2.0° at full throttle (and in 37 more legs); dwell -1 % at tepid idle (cold drive).

## 0x6A28 Part Load Ignition Retard vs Coolant Temperature

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out by coolant temperature at part load. It applies only with the option byte 6007 on, above about 1900 rpm, with the intake air warmer than about 12 °C and the flags 21Ah.3 set and 21Ah.4, 21Dh.5 and 213h.1 clear; it comes in a degree at a time and fades out between the two manifold pressures of Part Load Ignition Retard MAP Fade Points (0x0BF6 to 0x0C25). CROME calls this one retard when the intake air is cold.

In the emulator: With its values raised by a quarter: spark -0.4° at cruise rich and -0.4° at cruise lean (and in 2 more legs).

## 0x6A34 Part Load Ignition Retard MAP Fade Points

- Shape: grid, 1 x 3 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The Part Load Ignition Retard is whole at the lower manifold pressure and below, and gone at the upper one and above. The byte between the two is not used.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6A37 Cold Engine Ignition Advance (Light Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition advance added while the engine is not hot (coolant under about 86 °C), by coolant temperature, at light load. Between the two manifold pressures of Ignition Temperature Correction MAP Blend Points the code blends this curve with the High Load one (0x3DEC, 0x0BD0). It is added only while flag 221h.3 is set. CROME calls this one advance 2.

In the emulator: With its values raised by a quarter: spark +3.3° at cool idle (cold drive) and +3.1° at cold idle (cold drive) (and in 28 more legs); dwell +2 % at cold idle (cold drive) and +1 % at after start (cold drive); idle valve duty +4.5 points at cold lift off (cold drive).

## 0x6A45 Cold Engine Ignition Advance (High Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition advance added while the engine is not hot, by coolant temperature, at high load; blended with the Light Load curve by manifold pressure. CROME calls this one advance 1.

In the emulator: With its values raised by a quarter: spark +4.4° at cold tip in (cold drive) and +1.6° at cold pull (cold drive) (and in 4 more legs).

## 0x6A53 Ignition Temperature Correction MAP Blend Points

- Shape: grid, 1 x 4 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The manifold pressures between which the Light Load and High Load curves of the cold advance and of the hot retard are blended: at the high point and above the High Load curve is used alone, at the low point and below the Light Load one (0x0BD0, 0x4E4E).

In the emulator: With its values raised by a quarter: spark +2.1° at cold tip in (cold drive).

## 0x6A57 Hot Engine Ignition Retard (Light Load)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out while the engine is hot (coolant over about 86 °C), by coolant temperature, at light load; blended with the High Load curve by manifold pressure. All zero in the factory ROM. Read from the code only (0x3DEE, 0x0BE4): the emulator's drives never got the engine that hot. CROME calls this one retard 2.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6A63 Hot Engine Ignition Retard (High Load)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out while the engine is hot (coolant over about 86 °C), by coolant temperature, at high load. Read from the code only: the emulator's drives never got the engine that hot. CROME calls this one retard 1.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6A6F Hot Intake Air Ignition Retard

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out by intake air temperature. It applies above about 1800 rpm with the manifold pressure over about 68 kPa (0x3E14 to 0x3E3C). CROME calls this one retard by intake air temperature.

In the emulator: With its values raised by a quarter: spark -0.5° at tip in and -0.5° at steady load (second warm drive) (and in 6 more legs); dwell -3 % at steady load (second warm drive).

## 0x6A99 Minimum Ignition Advance (High Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x701E)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

The lowest ignition angle the engine computer will give after all corrections, for each row of the high-cam maps (read at 0x0EB2, interpolated by row at 0x5079, kept in 249h). -6.00 is the bottom of the scale, so it limits nothing.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6AAD Minimum Ignition Advance (High Cam, Torque Reduction)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x701E)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Used in place of Minimum Ignition Advance (High Cam) while flag 21Dh.4 is set (0x58C1), which the names of the neighbouring tables tie to torque reduction. The same numbers in the factory ROM.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6AC1 Open-Loop Ignition Advance vs RPM

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition advance, byte / 4 deg: 0 up to 1500 rpm, 04h at 2000, 0Ch (3 deg) from 2500. Breakpoints: engine speed, low-cam rpm code 236h, 6 points.

Code: 0D08..0D31: when 21Dh.5 is set and rpm code is above 3Ah/40h (93h/97h when the barometric sample 0A4h &lt; DBh), MOV X1,#tbl\_6ac1 ; LB A,236h ; VCAL 0 ; STB A,23Eh, added unsigned at 0EF1. 21Dh.5 copies 11Dh.5, set at 1703/174F where the fuel routine leaves closed loop for the enrichment target (tables 744Ch/7514h); that reading of the flag is the inferred part. Placeholder input is right.

In the emulator: With its values raised by a quarter: spark +0.7° at kick down (automatic drive) and +0.7° at full throttle.

## 0x6ACD Open-Loop Ignition Advance vs RPM (Sustained Load)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition advance, byte / 4 deg; stock identical to 6AC1. Breakpoints: engine speed, low-cam rpm code 236h, 6 points.

Code: 0D28..0D31: same code as 6AC1; JBR 21Eh.3 keeps tbl\_6ac1, otherwise tbl\_6acd. 21Eh.3 copies 11Eh.3, set at 1673 once MAP has stayed above the lower open-loop threshold for the delay counted in 185h/187h (162D..1670), or always when option flag 116h.1 is clear.

In the emulator: With its values raised by a quarter: spark +0.7° at steady load (second warm drive) and +0.7° at full throttle (second warm drive).

## 0x6AD9 Tip-In Ignition Retard Throttle Limit vs Engine Speed

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: throttle position, raw 8-bit sample 0BBh (5Ah to 40h); above it no new retard is started. Breakpoints: engine speed (low-cam rpm code).

Code: 5AC5: LB A,236h, VCAL 0, CMPB A,0BBh, carry to 231h.6. 0DD0: with 231h.6 set a new retard is not triggered (only the running value 237h continues); clear, a rising throttle (21Bh.1, 0BDh &gt;= 10h) starts it at 0DE3. 231h.6 also gates 5CC5. Manual gearbox only (0DA9), 5-120 km/h, coolant warm.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6AE7 Tip-In Ignition Retard vs Engine Speed

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition retard before gear scaling, byte / 4 degrees (15h to 40h); result = value x gear factor 250h / 128. Breakpoints: engine speed (low-cam rpm code).

Code: 5AE4 -&gt; 0DF3: LB A,236h, VCAL 0, MULB with r0 = 250h (gear correction), SLL, high byte to 237h (0E30); hold count 24Eh from tbl\_5b2e[gear]. 237h is scaled by a throttle curve (tbl\_5b34, 5B18) into er3 before the terms that are negated at 5CF3, so it retards. The placeholder gives no input; it is engine speed.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6AF5 High Vacuum Ignition Retard vs RPM

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition retard, byte / 4 deg: 0 up to 2500 rpm, 0Dh at 2750..2906, 11h (4.25 deg) at 3000..3406, 0 from 3719 rpm. Breakpoints: engine speed, low-cam rpm code 236h, 9 points.

Code: 0D7B..0D9A: when manifold vacuum 0A6h (barometric minus MAP) is at or above 49h/51h (222h.3), coolant 0C1h &lt; 2Eh and 21Dh.5 clear: LB A,236h ; MOV X1,#tbl\_6af5 ; VCAL 0 ; STB A,23Dh, a retard term summed at 0EE9. Why Honda retards in this band at light load is not shown. Placeholder input is right.

In the emulator: With its values raised by a quarter: spark -0.9° at cruise 100 (automatic drive) and -0.6° at lift off (automatic drive) (and in 20 more legs).

## 0x6B34 Knock Control Failsafe Retard (High Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x701E)
- Units: ° (shown = cell x 0.25)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out for each row of the high-cam maps when knock control falls back on a fixed retard (read at 0x0CF5, kept in 243h and subtracted from the ignition at 0x0F0A).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6B48 Knock Control Failsafe Retard (Low Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x700A)
- Units: ° (shown = cell x 0.25)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out for each row of the low-cam maps when knock control falls back on a fixed retard (read at 0x0D00).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

Back to [[P30 type tables|P30-type-tables]].
