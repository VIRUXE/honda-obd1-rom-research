# P30 type: VTEC

The 5 items of the category "VTEC" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x11CA` | [VTEC Minimum Coolant Temperature](#0x11ca-vtec-minimum-coolant-temperature) | °C (temperature byte) | Hand-named, read from the code |
| `0x6432` | [VTEC Switch Points](#0x6432-vtec-switch-points) | RPM (low-cam rpm code) | Hand-named, read from the code |
| `0x643A` | [VTEC Load Threshold (Copy 1)](#0x643a-vtec-load-threshold-copy-1) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6448` | [VTEC Load Threshold (Copy 2)](#0x6448-vtec-load-threshold-copy-2) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6456` | [VTEC MAP Threshold Altitude Offset](#0x6456-vtec-map-threshold-altitude-offset) | kPa (shown = stored x 0.36105) | High |

## 0x11CA VTEC Minimum Coolant Temperature

- Shape: one byte
- Units: °C (temperature byte)
- Confidence: Hand-named, read from the code

VTEC comes on only when the coolant is warmer than this. This number is inside an instruction (CMPB 0C1h at 0x11C7) of the ROM with number 230; do not use it on another ROM without checking.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6432 VTEC Switch Points

- Shape: grid, 2 x 4 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Hand-named, read from the code

Engine speeds at which VTEC switches. Under load: VTEC comes on above On when the manifold pressure is over the VTEC Load Threshold. At any load: VTEC comes on above On whatever the load. It always goes off below the lowest Off. The ROM keeps two copies and a strap on the board chooses one, so change both rows.

In the emulator: With its values raised by a quarter: injector time -2 % at coast 2 (second warm drive) and -2 % at lift off (and in 2 more legs); output VTEC solenoid high 27 to 0 % of the time at lift off and 62 to 0 % of the time at full throttle (second warm drive) (and in 2 more legs).

## 0x643A VTEC Load Threshold (Copy 1)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The manifold pressure VTEC needs between the two On speeds, by engine speed. Goes with Copy 1 of VTEC Switch Points.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6448 VTEC Load Threshold (Copy 2)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The manifold pressure VTEC needs between the two On speeds, by engine speed. Goes with Copy 2 of VTEC Switch Points.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6456 VTEC MAP Threshold Altitude Offset

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: High

Values: MAP code subtracted from the threshold (0 at EEh, 65h at 88h). Breakpoints: barometric sample (0A4h), 2 points, clamped.

Code: 3FDA..3FE0 VCAL 2 on 0A4h, stored in 159h; 11EA..11F8 subtracts it from 158h (the VTEC load threshold from tbl\_643a, stored at 11A7) before the compare with MAP 12Ch that lets VTEC engage.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

Back to [[P30 type tables|P30-type-tables]].
