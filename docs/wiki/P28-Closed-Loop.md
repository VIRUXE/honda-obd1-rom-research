# P28 type: Closed Loop

The 11 items of the category "Closed Loop" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60EB` | [Oxygen Sensor Enabled](#0x60eb-oxygen-sensor-enabled) | on / off | Medium |
| `0x61B7` | [Long Term Fuel Trim Learning Rates](#0x61b7-long-term-fuel-trim-learning-rates) | of the gap per step (shown = stored / 65536) | Medium, carried from the P30 type |
| `0x61C3` | [Closed Loop Min Coolant Temp vs Intake Temp (Stopped)](#0x61c3-closed-loop-min-coolant-temp-vs-intake-temp-stopped) | °C (temperature byte) | Medium |
| `0x61C7` | [Closed Loop Min Coolant Temp vs Intake Temp (Moving)](#0x61c7-closed-loop-min-coolant-temp-vs-intake-temp-moving) | °C (temperature byte) | Medium |
| `0x61CB` | [Closed Loop Min Coolant Temp vs Intake Temp (Above 56 km/h)](#0x61cb-closed-loop-min-coolant-temp-vs-intake-temp-above-56-kmh) | °C (temperature byte) | Medium |
| `0x61CF` | [Closed Loop Integral Step](#0x61cf-closed-loop-integral-step) | % (shown = stored / 327.68) | High |
| `0x61E7` | [Closed Loop Proportional Step](#0x61e7-closed-loop-proportional-step) | % (shown = stored / 327.68) | High |
| `0x61FF` | [Closed Loop Integral Step (Second Set)](#0x61ff-closed-loop-integral-step-second-set) | % (shown = stored / 327.68) | High |
| `0x6217` | [Closed Loop Proportional Step (Second Set)](#0x6217-closed-loop-proportional-step-second-set) | % (shown = stored / 327.68) | High |
| `0x64CD` | [Closed Loop Step by Adjustment Input](#0x64cd-closed-loop-step-by-adjustment-input) | % (shown = stored / 327.68) | Medium, carried from the P30 type |
| `0x64FD` | [Closed Loop Step by Adjustment Input (Automatic)](#0x64fd-closed-loop-step-by-adjustment-input-automatic) | % (shown = stored / 327.68) | Medium, carried from the P30 type |

## 0x60EB Oxygen Sensor Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, FF = on (stock), 00 = off; sets flag 219h.3 (copy 121h.3).

Code: Same table as the P30 type's 6005 (flag 219h.1 there, 219h.3 here). 5F5E: SLLB A, MB 219h.3,C, at the place of 6005 in the P30 routine (5581). 219h.3 clear gives specification code 40h at 5215-5217 (P30 48DF-48E1 with 219h.1), skips the closed-loop steps at 1B55/1BD1 and the block at 4A5C. The P30 name carries its own address (6005); here the byte is 60EBh.

## 0x61B7 Long Term Fuel Trim Learning Rates

- Shape: grid, 3 x 2 words
- Units: of the gap per step (shown = stored / 65536)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 6 little-endian words: gain applied to (short-term correction - stored trim) when updating a long-term trim cell. Pairs for the cells at RAM 300h (idle), 304h (off idle) and 308h (just after idle); first word of each pair for cold coolant, second for coolant code below 2Eh (hot). Stock 0001h cold, 0100h/0200h/0400h hot. Carried from the table at 0x60BC of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. The fraction of the difference between the short-term correction and the stored cell that is added to the cell on each learning step (closed-loop integral steps only).

Code: 1C28-1C53 choose the cell (X1 = 300h/304h/308h by idle flag 118h.0 and timer 18Eh) and add 2 when coolant 0C1h &lt; 2Eh; 1C55 reads the word, CAL 4F51 at 1C5F multiplies it with the difference to the cell and CAL 50D5 at 1C62 stores the cell limited to 7133h..9862h. The cell roles are read from the flags, not confirmed.

## 0x61C3 Closed Loop Min Coolant Temp vs Intake Temp (Stopped)

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: °C (temperature byte)
- Confidence: Medium

Values: coolant sensor byte the coolant must be below, i.e. warmer than (3Ch at DDh, 5Ch at A9h); layout x high, y, x low, y. Breakpoints: intake air temperature (0D8h), 2 points, clamped.

Code: Same job as the P30 type's 60C8 (hint confirmed). 4921-493C: MOV X1,#tbl\_61c3 kept when road speed 0CCh is below 0Fh (15 km/h) ; LB A,0D8h ; VCAL 1 (the two-point lookup of this ROM) ; CMPB 0D9h,A ; MB 219h.1,C. 219h.1 (121h.1) is tested at 1C02 and 1E06 in the closed-loop routine and at 4AC7; that it is the closed-loop permission is carried from the P30 type's 219h.2.

## 0x61C7 Closed Loop Min Coolant Temp vs Intake Temp (Moving)

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: °C (temperature byte)
- Confidence: Medium

Values: coolant sensor byte the coolant must be below (44h at DDh, A1h at A9h). Breakpoints: intake air temperature (0D8h), 2 points, clamped.

Code: Same job as the P30 type's 60CC (hint confirmed), but here it covers only 15 to 55 km/h: 4924-4931 select it when 0CCh is 0Fh or more and below 38h; same use as 61C3h (VCAL 1 on 0D8h at 4938, 219h.1 at 493C).

## 0x61CB Closed Loop Min Coolant Temp vs Intake Temp (Above 56 km/h)

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: °C (temperature byte)
- Confidence: Medium

Values: coolant sensor byte the coolant must be below (57h at DDh, 94h at A9h). Breakpoints: intake air temperature (0D8h), 2 points, clamped.

Code: Third curve of the set, not in the P30 type (it has two): 492D-4933 select it when road speed 0CCh is 38h (56 km/h) or more; same use as 61C3h (VCAL 1 on 0D8h at 4938, CMPB 0D9h,A, 219h.1 at 493C).

## 0x61CF Closed Loop Integral Step

- Shape: grid, 2 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: High

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 12 little-endian words, 6 for manual then 6 for automatic: step added to (lean) or subtracted from (rich) the short-term correction 148h (8000h = 1.0) per update. Index 0: above about 3900 rpm; 1: from about 2200 rpm; 2: from about 1000 rpm; 3: below; 4: idle; 5: correction at its limit. This set is used while flag 216h.0 is set; a second set of the same layout lies 30h bytes on (0x61FF), read while it is clear (0x1D3C to 0x1D5F: +0Ch for automatic with 11Eh.3, +30h with 11Eh.0 clear; 11Eh is a copy of 216h made at 0x0406). Name carried from the P30 type's table at 0x60D2 or 0x60EA; the layout and the two sets were read from this ROM's code.

Code: 1B5A-1B6C and 781F-782E build the index, 1B7F selects this table when the sensor has not just switched, 1B93-1BA2 add the automatic offset and read the word, 1BF5/1BFF add or subtract it from er1, limited at 1C07-5F58 and stored in 148h at 1C68. With 116h.0 clear the code reads a second copy 1713h bytes higher (1B9D). The base ROM of eCtune has the same step logic at 1BC0-1C20.

## 0x61E7 Closed Loop Proportional Step

- Shape: grid, 2 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: High

This ROM keeps two sets of the closed-loop steps: this one is used while flag 216h.0 is set (the strap or debug switch that the P30 type calls the calibration set select); 30h bytes further on is the second set (0x1D3C to 0x1D5F). Values: 12 little-endian words, 6 for manual then 6 for automatic, same index as the integral step table: jump applied to the short-term correction 148h (8000h = 1.0) when the oxygen sensor switches (0x1D46, selected when the sensor state has just changed). Used while flag 216h.0 is set; the second set at 0x6217 while it is clear. The 72 bytes from 0x61E7 hold this table, the second integral step set (0x61FF) and the second proportional step set (0x6217). Name carried from the P30 type's table at 0x60D2 or 0x60EA; the layout and the two sets were read from this ROM's code.

Code: 1B89 selects it when the sensor state has just changed (125h.1 set, 1B86) and PSWL.5 is clear; same index, offset and read at 1B93-1BA2, added or subtracted at 1BF5/1BFF, result in 148h at 1C68.

## 0x61FF Closed Loop Integral Step (Second Set)

- Shape: grid, 2 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: High

Used in place of Closed Loop Integral Step while flag 216h.0 is clear (0x1D57 adds 30h to the table address). Flag 216h.0 comes from a strap input, or from a switch byte in debug mode (0x5FE7 to 0x5FFC, 0x7B80). The same numbers as the first set in the factory ROM. Values: 12 little-endian words, 6 for manual then 6 for automatic, same index as the integral step table: jump applied to the short-term correction 148h (8000h = 1.0) when the oxygen sensor switches (0x1D46, selected when the sensor state has just changed). Used while flag 216h.0 is set; the second set at 0x6217 while it is clear. The 72 bytes from 0x61E7 hold this table, the second integral step set (0x61FF) and the second proportional step set (0x6217). Name carried from the P30 type's table at 0x60D2 or 0x60EA; the layout and the two sets were read from this ROM's code.

Code: 1B89 selects it when the sensor state has just changed (125h.1 set, 1B86) and PSWL.5 is clear; same index, offset and read at 1B93-1BA2, added or subtracted at 1BF5/1BFF, result in 148h at 1C68.

## 0x6217 Closed Loop Proportional Step (Second Set)

- Shape: grid, 2 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: High

Used in place of Closed Loop Proportional Step while flag 216h.0 is clear (0x1D57). The same numbers as the first set in the factory ROM. Values: 12 little-endian words, 6 for manual then 6 for automatic, same index as the integral step table: jump applied to the short-term correction 148h (8000h = 1.0) when the oxygen sensor switches (0x1D46, selected when the sensor state has just changed). Used while flag 216h.0 is set; the second set at 0x6217 while it is clear. The 72 bytes from 0x61E7 hold this table, the second integral step set (0x61FF) and the second proportional step set (0x6217). Name carried from the P30 type's table at 0x60D2 or 0x60EA; the layout and the two sets were read from this ROM's code.

Code: 1B89 selects it when the sensor state has just changed (125h.1 set, 1B86) and PSWL.5 is clear; same index, offset and read at 1B93-1BA2, added or subtracted at 1BF5/1BFF, result in 148h at 1C68.

## 0x64CD Closed Loop Step by Adjustment Input

- Shape: grid, 4 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: two 12-word sets (the first when 216h.0 is set, the second, at +18h, when clear); in each, words 0..5 indexed by input / 48 and words 6..11 by the folded remainder; step added to the feedback word, / 32768 (0400h = 3.1 %). Carried from the table at 0x63A3 of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's.

Code: 40CF..4144: analog input 3CBh split by DIVB 30h; the two words go to 166h and 168h. 1BEB..1BF5 adds 168h (166h when MAP 12Ch is below 64h) to the oxygen feedback er1 (stored in 148h at 1C68) on the timed step at 1BA9 when MAP is under AEh/A3h. Manual: 216h.3 clear (411F). Which hardware input 3CBh is, is not established.

## 0x64FD Closed Loop Step by Adjustment Input (Automatic)

- Shape: grid, 4 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: same layout as the manual table: two 12-word sets by 216h.0, each 6 words by input / 48 and 6 by folded remainder; step / 32768. Carried from the table at 0x63D3 of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's.

Code: 4122 selects it instead of 63A3 when the automatic flag 216h.3 is set; same path to 166h/168h and 1BEB..1BF5. Bytes identical to 63A3.

Back to [[P28 type tables|P28-type-tables]].
