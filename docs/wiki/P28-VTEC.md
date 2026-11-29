# P28 type: VTEC

The 5 items of the category "VTEC" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60FA` | [VTEC Speed Check Disabled](#0x60fa-vtec-speed-check-disabled) | on / off | High |
| `0x6542` | [VTEC Switch Points](#0x6542-vtec-switch-points) | RPM (low-cam rpm code) | Hand-named, read from the code |
| `0x654A` | [VTEC Load Threshold (Copy 1)](#0x654a-vtec-load-threshold-copy-1) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6558` | [VTEC Load Threshold (Copy 2)](#0x6558-vtec-load-threshold-copy-2) | kPa (shown = stored x 0.36105 + 11.43) | Hand-named, read from the code |
| `0x6566` | [VTEC MAP Threshold Altitude Offset](#0x6566-vtec-map-threshold-altitude-offset) | kPa (shown = stored x 0.36105) | High, carried from the P30 type |

## 0x60FA VTEC Speed Check Disabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte, 00 = off (stock): VTEC waits for the road speed flag; non-zero = no road speed condition.

Code: Same table as the P30 type's 6010 (align: sure). 1295-129B in the VTEC routine: LCB A,tbl\_60fa ; JNE 129E ; JBR 131h.0 -&gt; 12AA (RB P1.0, VTEC off). Reached with coolant 0D9h below 44h and 0F3h at or above 32h; 129E-12A7 go on to the load test (131h.1) and the switch (127h.1, P1.0).

## 0x6542 VTEC Switch Points

- Shape: grid, 2 x 4 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Hand-named, read from the code

Engine speeds at which VTEC switches. Under load: VTEC comes on above On when the manifold pressure is over the VTEC Load Threshold. At any load: VTEC comes on above On whatever the load. It always goes off below the lowest Off. The ROM keeps two copies and a strap on the board chooses one, so change both rows.

## 0x654A VTEC Load Threshold (Copy 1)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The manifold pressure VTEC needs between the two On speeds, by engine speed. Goes with Copy 1 of VTEC Switch Points.

## 0x6558 VTEC Load Threshold (Copy 2)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Hand-named, read from the code

The manifold pressure VTEC needs between the two On speeds, by engine speed. Goes with Copy 2 of VTEC Switch Points.

## 0x6566 VTEC MAP Threshold Altitude Offset

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: MAP code subtracted from the threshold (0 at EEh, 65h at 88h). Breakpoints: barometric sample (0A4h), 2 points, clamped. Carried from the table at 0x6456 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3FDA..3FE0 VCAL 2 on 0A4h, stored in 159h; 11EA..11F8 subtracts it from 158h (the VTEC load threshold from tbl\_643a, stored at 11A7) before the compare with MAP 12Ch that lets VTEC engage.

Back to [[P28 type tables|P28-type-tables]].
