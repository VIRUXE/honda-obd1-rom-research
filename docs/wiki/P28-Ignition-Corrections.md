# P28 type: Ignition Corrections

The 31 items of the category "Ignition Corrections" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6706` | [Torque Reduction Ignition Retard vs RPM (Knock Retard up to 7Fh)](#0x6706-torque-reduction-ignition-retard-vs-rpm-knock-retard-up-to-7fh) | ° (shown = stored / 4) | Medium |
| `0x6732` | [Torque Reduction Ignition Retard vs RPM (Knock Retard Above 7Fh)](#0x6732-torque-reduction-ignition-retard-vs-rpm-knock-retard-above-7fh) | ° (shown = stored / 4) | Medium |
| `0x675E` | [Torque Reduction Ignition Retard vs RPM (Stage 2) (Knock Retard up to 7Fh)](#0x675e-torque-reduction-ignition-retard-vs-rpm-stage-2-knock-retard-up-to-7fh) | ° (shown = stored / 4) | Medium |
| `0x678A` | [Torque Reduction Ignition Retard vs RPM (Stage 2) (Knock Retard Above 7Fh)](#0x678a-torque-reduction-ignition-retard-vs-rpm-stage-2-knock-retard-above-7fh) | ° (shown = stored / 4) | Medium |
| `0x67D1` | [Torque Reduction Base Ignition vs RPM (High Cam)](#0x67d1-torque-reduction-base-ignition-vs-rpm-high-cam) | ° BTDC (shown = stored x 0.25 - 6) | Medium, carried from the P30 type |
| `0x67FD` | [Torque Reduction Base Ignition vs RPM (Low Cam)](#0x67fd-torque-reduction-base-ignition-vs-rpm-low-cam) | ° BTDC (shown = stored x 0.25 - 6) | Medium, carried from the P30 type |
| `0x6C7A` | [Ignition Dwell vs RPM](#0x6c7a-ignition-dwell-vs-rpm) | ° crank (shown = stored x 45 / 64) | High, carried from the P30 type |
| `0x6C8A` | [Ignition Dwell Battery Voltage Factor](#0x6c8a-ignition-dwell-battery-voltage-factor) | x (shown = stored / 64) | High, carried from the P30 type |
| `0x6C9E` | [Ignition Delay Compensation Advance vs RPM](#0x6c9e-ignition-delay-compensation-advance-vs-rpm) | ° (shown = stored / 4) | High, carried from the P30 type |
| `0x6CAC` | [Part Load Ignition Retard vs Coolant Temperature](#0x6cac-part-load-ignition-retard-vs-coolant-temperature) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6CB8` | [Part Load Ignition Retard MAP Fade Points](#0x6cb8-part-load-ignition-retard-map-fade-points) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6CBA` | [Cold Engine Ignition Advance (Light Load)](#0x6cba-cold-engine-ignition-advance-light-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6CC8` | [Cold Engine Ignition Advance (High Load)](#0x6cc8-cold-engine-ignition-advance-high-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6CD6` | [Ignition Temperature Correction MAP Blend Points](#0x6cd6-ignition-temperature-correction-map-blend-points) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6CDA` | [Hot Engine Ignition Retard (Light Load)](#0x6cda-hot-engine-ignition-retard-light-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6CE6` | [Hot Engine Ignition Retard (High Load)](#0x6ce6-hot-engine-ignition-retard-high-load) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6CF2` | [Hot Intake Air Ignition Retard](#0x6cf2-hot-intake-air-ignition-retard) | ° (shown = stored / 4) | Hand-named, read from the code |
| `0x6D1C` | [Minimum Ignition Advance (High Cam)](#0x6d1c-minimum-ignition-advance-high-cam) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x6D30` | [Minimum Ignition Advance (High Cam, Torque Reduction)](#0x6d30-minimum-ignition-advance-high-cam-torque-reduction) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x6D44` | [Minimum Ignition Advance (Low Cam)](#0x6d44-minimum-ignition-advance-low-cam) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x6D58` | [Minimum Ignition Advance (Low Cam, Torque Reduction)](#0x6d58-minimum-ignition-advance-low-cam-torque-reduction) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x6D6C` | [Open-Loop Ignition Advance vs RPM](#0x6d6c-open-loop-ignition-advance-vs-rpm) | ° (shown = stored / 4) | Medium, carried from the P30 type |
| `0x6D78` | [Open-Loop Ignition Advance vs RPM (Sustained Load)](#0x6d78-open-loop-ignition-advance-vs-rpm-sustained-load) | ° (shown = stored / 4) | Medium, carried from the P30 type |
| `0x6D84` | [Tip-In Ignition Retard Throttle Limit vs Engine Speed](#0x6d84-tip-in-ignition-retard-throttle-limit-vs-engine-speed) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x6D92` | [Tip-In Ignition Retard vs Engine Speed](#0x6d92-tip-in-ignition-retard-vs-engine-speed) | ° (shown = stored / 4) | Medium |
| `0x6DA5` | [Tip-In Ignition Retard Throttle Factor](#0x6da5-tip-in-ignition-retard-throttle-factor) | (shown = stored / 128) | High |
| `0x6DB1` | [High Vacuum Ignition Retard vs RPM](#0x6db1-high-vacuum-ignition-retard-vs-rpm) | ° (shown = stored / 4) | Medium, carried from the P30 type |
| `0x6DF0` | [Knock Control Failsafe Retard (High Cam)](#0x6df0-knock-control-failsafe-retard-high-cam) | ° (shown = cell x 0.25) | Hand-named, read from the code |
| `0x6E04` | [Knock Control Failsafe Retard (Low Cam)](#0x6e04-knock-control-failsafe-retard-low-cam) | ° (shown = cell x 0.25) | Hand-named, read from the code |
| `0x7CB8` | [A/T Throttle Ignition Advance Enable](#0x7cb8-at-throttle-ignition-advance-enable) | on / off | Hand-named, read from the code |
| `0x7CB9` | [A/T Throttle Ignition Advance vs Throttle Position](#0x7cb9-at-throttle-ignition-advance-vs-throttle-position) | ° (shown = stored / 4) | Hand-named, read from the code |

## 0x6706 Torque Reduction Ignition Retard vs RPM (Knock Retard up to 7Fh)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Used while flag 221h.6 is clear, that is while the knock retard 246h is 7Fh or less (0x0D3A to 0x0D5B). Values: ignition retard, byte / 4 deg, stored in 23Dh; stock all FFh (unused). The second curve (6732h) is taken when 221h.6 is set (knock retard 246h above 7Fh). Breakpoints: engine speed, low-cam rpm code 238h; two 22-point curves of 44 bytes each.

Code: Same table as the P30 type's 656Eh (the default of the pair there too). 0D47..0D64: when the request level 19Ch is 1, MOV X1,#6706h (675Eh instead when 0B8h.6 is set) ; ADD X1,#2Ch if 221h.6 ; LB A,238h ; CAL 5839 ; STB A,23Dh (0D76), one of the retard terms summed at 0FAF. Level 3 forces FFh while the coolant byte is below FFh (0D66..0D74). Placeholder shape is wrong: these are curves.

## 0x6732 Torque Reduction Ignition Retard vs RPM (Knock Retard Above 7Fh)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Used while flag 221h.6 is set (0x0D5B adds 2Ch to the table address). Values: ignition retard, byte / 4 deg, stored in 23Dh; stock all FFh (unused). The second curve (6732h) is taken when 221h.6 is set (knock retard 246h above 7Fh). Breakpoints: engine speed, low-cam rpm code 238h; two 22-point curves of 44 bytes each.

Code: Same table as the P30 type's 656Eh (the default of the pair there too). 0D47..0D64: when the request level 19Ch is 1, MOV X1,#6706h (675Eh instead when 0B8h.6 is set) ; ADD X1,#2Ch if 221h.6 ; LB A,238h ; CAL 5839 ; STB A,23Dh (0D76), one of the retard terms summed at 0FAF. Level 3 forces FFh while the coolant byte is below FFh (0D66..0D74). Placeholder shape is wrong: these are curves.

## 0x675E Torque Reduction Ignition Retard vs RPM (Stage 2) (Knock Retard up to 7Fh)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition retard, byte / 4 deg, stored in 23Dh; stock all FFh (unused). The second curve (678Ah) is taken when 221h.6 is set. Breakpoints: engine speed, low-cam rpm code 238h; two 22-point curves of 44 bytes each.

Code: 0D50..0D55: MB C,0B8h.6 ; MOV X1,#675Eh replaces 6706h when 0B8h.6 is set, i.e. the request 0D7h is above the first threshold row of 66EAh (1175) while the level is still 1; same use as 6706h. The hint is wrong: the P30 type's 656Eh is the partner 6706h; this one corresponds to the P30 type's code-area table 5869h (taken there when 0A0h.1 is set).

## 0x678A Torque Reduction Ignition Retard vs RPM (Stage 2) (Knock Retard Above 7Fh)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Values: ignition retard, byte / 4 deg, stored in 23Dh; stock all FFh (unused). The second curve (678Ah) is taken when 221h.6 is set. Breakpoints: engine speed, low-cam rpm code 238h; two 22-point curves of 44 bytes each.

Code: 0D50..0D55: MB C,0B8h.6 ; MOV X1,#675Eh replaces 6706h when 0B8h.6 is set, i.e. the request 0D7h is above the first threshold row of 66EAh (1175) while the level is still 1; same use as 6706h. The hint is wrong: the P30 type's 656Eh is the partner 6706h; this one corresponds to the P30 type's code-area table 5869h (taken there when 0A0h.1 is set).

## 0x67D1 Torque Reduction Base Ignition vs RPM (High Cam)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: ° BTDC (shown = stored x 0.25 - 6)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: base ignition byte that replaces the map value in 244h (map scale, byte x 0.25 - 6 deg); stock all FFh (unused). Breakpoints: engine speed, linear rpm code 0AAh (35.21 rpm per step), 22 points. Carried from the table at 0x65E1 of the P30 type, whose code this was read from (the tables were paired by code 4, order); the RAM addresses named are that ROM's.

Code: 0B36 JBS 21Dh.4 -&gt; 0B7E: LB A,0AAh ; MOV X1,#tbl\_65e1 ; (21Fh.1 set) VCAL 0 ; STB A,244h instead of the 2-D lookup at 0B78. 21Dh.4 is the copy of 11Dh.4, set at 1137 when the request level 1CAh from analog input ADCR5H (0BFh) / P4.6 is 2 or more (107C..1164); the same state cuts cylinders with the masks at 65C6h (1143..1154, 0594..05A5). What sends the request (traction control or similar) is not shown by the code; the whole block needs option flag 116h.5 and inline thresholds that are FFh here. Placeholder shape is wrong: it is a 22-pair curve.

## 0x67FD Torque Reduction Base Ignition vs RPM (Low Cam)

- Shape: curve, 22 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° BTDC (shown = stored x 0.25 - 6)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: base ignition byte that replaces the map value in 244h (map scale, byte x 0.25 - 6 deg); stock all FFh (unused). Breakpoints: engine speed, low-cam rpm code 236h, 22 points. Carried from the table at 0x660D of the P30 type, whose code this was read from (the tables were paired by code 5, order); the RAM addresses named are that ROM's.

Code: 0B83..0B8C: with 21Dh.4 set and 21Fh.1 clear (low cam) LB A,236h ; MOV X1,#tbl\_660d ; VCAL 0 ; STB A,244h. Same feature and same limits of evidence as 65E1; 21Fh.1 selects between the two. Placeholder shape is wrong: it is a 22-pair curve.

## 0x6C7A Ignition Dwell vs RPM

- Shape: curve, 8 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: ° crank (shown = stored x 45 / 64)
- Confidence: High, carried from the P30 type

Values: dwell angle factor, unknown units: 10h up to 387 rpm rising to B8h at 8976 rpm; multiplied by the battery voltage factor 24Bh (from 69F6h, 3EE2) to give the dwell angle 24Ch/24Dh. Breakpoints: engine speed, linear rpm code 0AAh (35.21 rpm per step), 8 points. Carried from the table at 0x69E6 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as crank degrees of coil charge with the battery factor at 1.00: the dwell angle is this value x the battery factor. Measured in the emulator from 800 to 3500 rpm, the coil charged for table x battery factor x 45/4096 degrees to within 0.4% (the battery factor is 40h, 1.00, at 14 V); at 5400 rpm it came out 7% shorter.

Code: 0E87..0EB0: LB A,0AAh ; MOV X1,#tbl\_69e6 ; VCAL 0 ; STB A,24Ah ; MULB with 24Bh ; CAL 532d ; ST A,24Ch (and half of it to 24Dh), which CAL 4e2f at 0FB9/0FD9/0FF9 turns into the coil-on timer values next to the spark angle. eCtune names the same table DwellRpm2Table (6A56h, read at 0DC4 of base273) and the battery one DwellBatteryTable. Placeholder input is right.

## 0x6C8A Ignition Dwell Battery Voltage Factor

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: battery voltage, V)
- Units: x (shown = stored / 64)
- Confidence: High, carried from the P30 type

Values: dwell multiplier byte; 8 real pairs (FF..3F), the remaining 10 pairs are padding repeating 00,D9. Breakpoints: battery voltage (0C3h). Carried from the table at 0x69F6 of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Shown as a factor, 40h = 1.00 (about 14 V).

Code: 3EDC..3EE2 VCAL 0 on 0C3h, stored in 24Bh; 0E8F..0E9A multiplies it by the rpm dwell curve tbl\_69e6 (24Ah) and stores the dwell word 24Ch. eCtune DwellBatteryTable follows DwellRpm2Table in the same order.

## 0x6C9E Ignition Delay Compensation Advance vs RPM

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: linear rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: High, carried from the P30 type

Values: ignition advance, byte / 4 deg, added after all limits: 0 up to 669 rpm, 02h at 986, 09h at 1972, 17h at 3979, 25h at 5986, 3Bh (14.75 deg) at 8976; close to a constant 0.25 ms. Breakpoints: engine speed, linear rpm code 0AAh (35.21 rpm per step), 7 points. Carried from the table at 0x6A1A of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 0E7F..0E85: LB A,0AAh ; MOV X1,#tbl\_6a1a ; VCAL 0 ; STB A,245h; 0F9E and 0FAB add 245h to the final advance to give 246h/247h, the angles passed to the timer set-up (CAL 4e2f). CROME lists 0x6A1A for rtP30 as 'Base Ignition Table ... added ALL THE TIME'; eCtune reads its counterpart (6A7Ah, DwellRpmTable) at 0DBA of base273. 'Delay compensation' is my reading of the linear-in-rpm values. Placeholder input is right.

## 0x6CAC Part Load Ignition Retard vs Coolant Temperature

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out by coolant temperature at part load (0x45DE, kept in 256h). It applies only with option flag 227h.7 on, above low-cam rpm code 70h (78h to start), with the intake air byte under B5h, flag 21Ah.2 set and 21Ah.3, 21Dh.5 and 213h.1 clear; it comes in a degree at a time (0x0C62 to 0x0C6C, kept in 23Ah) and fades out between the two manifold pressures of Part Load Ignition Retard MAP Fade Points. CROME calls the matching P30 curve retard when the intake air is cold.

## 0x6CB8 Part Load Ignition Retard MAP Fade Points

- Shape: grid, 1 x 2 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The Part Load Ignition Retard is whole at the lower manifold pressure and below, and gone at the upper one and above (0x0C5C, blend at 0x5821). Unlike the P30 type, the two bytes are next to each other.

## 0x6CBA Cold Engine Ignition Advance (Light Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition advance added while the engine is not hot, by coolant temperature, at light load; blended with the High Load curve by manifold pressure (0x45C7). CROME calls the matching P30 curve advance 2.

## 0x6CC8 Cold Engine Ignition Advance (High Load)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition advance added while the engine is not hot (coolant byte 23h or more), by coolant temperature, at high load; blended with the Light Load curve by manifold pressure between the cold pair of Ignition Temperature Correction MAP Blend Points (0x45C4, 0x0C16 to 0x0C2F, kept in 242h). It is added only while flag 221h.3 is set. CROME calls the matching P30 curve advance 1.

## 0x6CD6 Ignition Temperature Correction MAP Blend Points

- Shape: grid, 2 x 2 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The manifold pressures between which the Light Load and High Load curves of the hot retard and of the cold advance are blended: at the high point and above the High Load curve is used alone, at the low point and below the Light Load one (0x0C16 to 0x0C28 with the blend at 0x5821, which reads the two bytes of a row together). The first row is used while the engine is hot (221h.2 set), the second otherwise.

## 0x6CDA Hot Engine Ignition Retard (Light Load)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out while the engine is hot (coolant byte under 23h), by coolant temperature, at light load; blended with the High Load curve by manifold pressure (0x45BD, kept in 254h). CROME calls the matching P30 curve retard 2.

## 0x6CE6 Hot Engine Ignition Retard (High Load)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out while the engine is hot (coolant byte under 23h, about 86 °C), by coolant temperature, at high load; blended with the Light Load curve by manifold pressure between the hot pair of Ignition Temperature Correction MAP Blend Points, then negated (0x45BA to 0x45D9, 0x0C16 to 0x0C2F, kept in 242h). All zero in the factory ROM. CROME calls the matching P30 curve retard 1.

## 0x6CF2 Hot Intake Air Ignition Retard

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out by intake air temperature (0x470B to 0x4713, kept in 23Ch). It applies only with flags 221h.0 and 221h.1 set (manifold pressure code 237h over a limit near 9Ch) and 213h.1 clear. CROME calls the matching P30 curve retard by intake air temperature.

## 0x6D1C Minimum Ignition Advance (High Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x7028)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

The lowest ignition angle the engine computer will give after all corrections, for each row of the high-cam maps (read at 0x0F66 with row index 1C7h and fraction 1C4h, interpolated at 0x5A46, kept in 24Ch). -6.00 is the bottom of the scale, so it limits nothing.

## 0x6D30 Minimum Ignition Advance (High Cam, Torque Reduction)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x7028)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Used in place of Minimum Ignition Advance (High Cam) while flag 21Dh.4 is set (0x0F79 adds 14h to the table address). The same numbers in the factory ROM.

## 0x6D44 Minimum Ignition Advance (Low Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x7014)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

The lowest ignition angle the engine computer will give after all corrections, for each row of the low-cam maps (read at 0x0F71 with row index 1C6h and fraction 1C2h, kept in 24Ch). In the P30 type this table lies among the instructions.

## 0x6D58 Minimum Ignition Advance (Low Cam, Torque Reduction)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x7014)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Used in place of Minimum Ignition Advance (Low Cam) while flag 21Dh.4 is set (0x0F79). Its last byte, 0x6D6B, is also the address the start-up code adds a RAM address to (0x2817, 0x2939), which is why the listing puts a label there.

## 0x6D6C Open-Loop Ignition Advance vs RPM

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium, carried from the P30 type

Values: ignition advance, byte / 4 deg: 0 up to 1500 rpm, 04h at 2000, 0Ch (3 deg) from 2500. Breakpoints: engine speed, low-cam rpm code 236h, 6 points. Carried from the table at 0x6AC1 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 0D08..0D31: when 21Dh.5 is set and rpm code is above 3Ah/40h (93h/97h when the barometric sample 0A4h &lt; DBh), MOV X1,#tbl\_6ac1 ; LB A,236h ; VCAL 0 ; STB A,23Eh, added unsigned at 0EF1. 21Dh.5 copies 11Dh.5, set at 1703/174F where the fuel routine leaves closed loop for the enrichment target (tables 744Ch/7514h); that reading of the flag is the inferred part. Placeholder input is right.

## 0x6D78 Open-Loop Ignition Advance vs RPM (Sustained Load)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium, carried from the P30 type

Values: ignition advance, byte / 4 deg; stock identical to 6AC1. Breakpoints: engine speed, low-cam rpm code 236h, 6 points. Carried from the table at 0x6ACD of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 0D28..0D31: same code as 6AC1; JBR 21Eh.3 keeps tbl\_6ac1, otherwise tbl\_6acd. 21Eh.3 copies 11Eh.3, set at 1673 once MAP has stayed above the lower open-loop threshold for the delay counted in 185h/187h (162D..1670), or always when option flag 116h.1 is clear.

## 0x6D84 Tip-In Ignition Retard Throttle Limit vs Engine Speed

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: throttle position, raw 8-bit sample 0BBh (5Ah to 40h); above it no new retard is started. Breakpoints: engine speed (low-cam rpm code). Carried from the table at 0x6AD9 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 5AC5: LB A,236h, VCAL 0, CMPB A,0BBh, carry to 231h.6. 0DD0: with 231h.6 set a new retard is not triggered (only the running value 237h continues); clear, a rising throttle (21Bh.1, 0BDh &gt;= 10h) starts it at 0DE3. 231h.6 also gates 5CC5. Manual gearbox only (0DA9), 5-120 km/h, coolant warm.

## 0x6D92 Tip-In Ignition Retard vs Engine Speed

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium

Its last byte, 0x6D9F, is also the hold count for gear index 0 of Tip-In Ignition Retard Hold Count by Gear. Values: 7 pairs (rpm code, retard byte): ignition retard before gear scaling, byte / 4 degrees (15h to 40h); result = value x gear factor 252h / 128. The 14th byte of the curve is 6D9Fh, shared with the first entry of the hold-count table. Breakpoints: engine speed (low-cam rpm code 238h).

Code: Same table as the P30 type's 6AE7h (hint confirmed). 0E7D..0E92: MOV X1,#6D92h ; LB A,238h ; CAL 5839 ; MOVB r0,252h (gear factor from 6DCFh, 47B6) ; MULB ; SLL ; high byte to 239h (0ED3). Manual only (0E2D), coolant warm, 5..120 km/h, rpm code 40h..C0h. Placeholder length 13 is one short: the pair lookup reads 14 bytes.

## 0x6DA5 Tip-In Ignition Retard Throttle Factor

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: (shown = stored / 128)
- Confidence: High

Values: 6 pairs (throttle byte, factor byte): factor / 128 scales the tip-in retard 239h. Stock 80h (1.0) from A0h up, 60h at 67h, 40h at 4Dh, 0 from 40h down. Breakpoints: throttle position (0D1h).

Code: 0F8A..0FA0: when 220h.1 is set (retard running, 0ED5), LB A,0D1h ; MOV X1,#6DA5h ; CAL 5839 ; MOVB r0,239h ; MULB ; SLL ; high byte into r6 (er3), the start of the retard sum that 0FA3..0FAF add to. The P30 type keeps this curve in its code area (5B34h). Placeholder gives no input; it is throttle position.

## 0x6DB1 High Vacuum Ignition Retard vs RPM

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: ° (shown = stored / 4)
- Confidence: Medium, carried from the P30 type

Values: ignition retard, byte / 4 deg: 0 up to 2500 rpm, 0Dh at 2750..2906, 11h (4.25 deg) at 3000..3406, 0 from 3719 rpm. Breakpoints: engine speed, low-cam rpm code 236h, 9 points. Carried from the table at 0x6AF5 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 0D7B..0D9A: when manifold vacuum 0A6h (barometric minus MAP) is at or above 49h/51h (222h.3), coolant 0C1h &lt; 2Eh and 21Dh.5 clear: LB A,236h ; MOV X1,#tbl\_6af5 ; VCAL 0 ; STB A,23Dh, a retard term summed at 0EE9. Why Honda retards in this band at light load is not shown. Placeholder input is right.

## 0x6DF0 Knock Control Failsafe Retard (High Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x7028)
- Units: ° (shown = cell x 0.25)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out for each row of the high-cam maps when knock control falls back on a fixed retard (0x0D22 to 0x0D38, kept in 246h): only with knock control switched on (flag 227h.6) and the knock input faulty (0EAh low nibble 0Fh, or 214h.7 set).

## 0x6E04 Knock Control Failsafe Retard (Low Cam)

- Shape: map, 1 rows x 20 columns (rows: , fixed labels (not stored); columns: RPM at 0x7014)
- Units: ° (shown = cell x 0.25)
- Confidence: Hand-named, read from the code

Degrees of ignition taken out for each row of the low-cam maps when knock control falls back on a fixed retard (0x0D32). Its last 6 bytes lie past the label the listing puts at 0x6E12.

## 0x7CB8 A/T Throttle Ignition Advance Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: with the automatic gearbox, the advance of A/T Throttle Ignition Advance vs Throttle Position can be added (0x7C14 to 0x7C8A). Its other conditions (engine speed and throttle above FEh, coolant byte under 01h) can hardly be met with the factory numbers in the code. Off in the factory ROM. Among the instructions (0x7CB8) in the ROM with number 304.

## 0x7CB9 A/T Throttle Ignition Advance vs Throttle Position

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: ° (shown = stored / 4)
- Confidence: Hand-named, read from the code

Ignition advance by throttle position added to the ignition sum (0x7C83 to 0x7C8A, kept in 2FFh, added at 0x7C94) while A/T Throttle Ignition Advance Enable is on and its conditions hold. All zero in the factory ROM. Among the instructions (0x7CB9) in the ROM with number 304.

Back to [[P28 type tables|P28-type-tables]].
