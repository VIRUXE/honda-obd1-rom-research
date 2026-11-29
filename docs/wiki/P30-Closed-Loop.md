# P30 type: Closed Loop

The 8 items of the category "Closed Loop" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60BC` | [Long Term Fuel Trim Learning Rates](#0x60bc-long-term-fuel-trim-learning-rates) | of the gap per step (shown = stored / 65536) | Medium |
| `0x60C8` | [Closed Loop Min Coolant Temp vs Intake Temp (Stopped)](#0x60c8-closed-loop-min-coolant-temp-vs-intake-temp-stopped) | °C (temperature byte) | Medium |
| `0x60CC` | [Closed Loop Min Coolant Temp vs Intake Temp (Moving)](#0x60cc-closed-loop-min-coolant-temp-vs-intake-temp-moving) | °C (temperature byte) | Medium |
| `0x60D0` | [Closed Loop Integral Update Interval (Lean, Rich)](#0x60d0-closed-loop-integral-update-interval-lean-rich) | as stored (firings) | High |
| `0x60D2` | [Closed Loop Integral Step](#0x60d2-closed-loop-integral-step) | % (shown = stored / 327.68) | High |
| `0x60EA` | [Closed Loop Proportional Step](#0x60ea-closed-loop-proportional-step) | % (shown = stored / 327.68) | High |
| `0x63A3` | [Closed Loop Step by Adjustment Input](#0x63a3-closed-loop-step-by-adjustment-input) | % (shown = stored / 327.68) | Medium |
| `0x63D3` | [Closed Loop Step by Adjustment Input (Automatic)](#0x63d3-closed-loop-step-by-adjustment-input-automatic) | % (shown = stored / 327.68) | Medium |

## 0x60BC Long Term Fuel Trim Learning Rates

- Shape: grid, 3 x 2 words
- Units: of the gap per step (shown = stored / 65536)
- Confidence: Medium

Values: 6 little-endian words: gain applied to (short-term correction - stored trim) when updating a long-term trim cell. Pairs for the cells at RAM 300h (idle), 304h (off idle) and 308h (just after idle); first word of each pair for cold coolant, second for coolant code below 2Eh (hot). Stock 0001h cold, 0100h/0200h/0400h hot. Values shown as stored. The fraction of the difference between the short-term correction and the stored cell that is added to the cell on each learning step (closed-loop integral steps only).

Code: 1C28-1C53 choose the cell (X1 = 300h/304h/308h by idle flag 118h.0 and timer 18Eh) and add 2 when coolant 0C1h &lt; 2Eh; 1C55 reads the word, CAL 4F51 at 1C5F multiplies it with the difference to the cell and CAL 50D5 at 1C62 stores the cell limited to 7133h..9862h. The cell roles are read from the flags, not confirmed.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x60C8 Closed Loop Min Coolant Temp vs Intake Temp (Stopped)

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: °C (temperature byte)
- Confidence: Medium

Values: coolant sensor byte the coolant must be below, i.e. warmer than (28h at AEh, 5Ch at A1h). Breakpoints: intake air temperature (0C0h), 2 points, clamped.

Code: 4046..4058: VCAL 2 on 0C0h, then CMPB 0C1h, A sets 219h.2; 1A73 holds the feedback at 8000h (open loop) while 119h.2 is clear, and 41C6 uses it in the oxygen-sensor heater logic. Selected when road speed 0B4h is below 15 km/h (4049).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x60CC Closed Loop Min Coolant Temp vs Intake Temp (Moving)

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: °C (temperature byte)
- Confidence: Medium

Values: coolant sensor byte the coolant must be below (2Eh at B5h, 87h at A9h). Breakpoints: intake air temperature (0C0h), 2 points, clamped.

Code: Same use as 60C8 (219h.2, 1A73, 41C6); 404F selects it when 0B4h is 15 km/h or more.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x60D0 Closed Loop Integral Update Interval (Lean, Rich)

- Shape: grid, 1 x 2 bytes
- Units: as stored (firings)
- Confidence: High

Values: 2 bytes: number of passes between integral steps while the oxygen sensor reads lean (byte 0, counter 16Ah) and rich (byte 1, counter 16Bh). Values shown as stored. Counted on each pass of the engine calculation (0x1AD2, which ran twice per revolution in every leg of the emulator's drives).

Code: 1AD2 loads both bytes into the counters 16Ah/16Bh when closed loop starts; 1B36-1B4B decrement the counter for the current sensor state (125h.2, rich picks byte 1 at 7815) and allow an integral step only when it reaches zero, then reload it.

In the emulator: With its values raised by a quarter: injector time +15 % at hot air and -7 % at coast (second warm drive) (and in 16 more legs).

## 0x60D2 Closed Loop Integral Step

- Shape: grid, 2 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: High

Values: 12 little-endian words, 6 for manual then 6 for automatic (116h.3): step added to (lean) or subtracted from (rich) the short-term correction 148h (8000h = 1.0) per update. Index 0: above about 3900 rpm; 1: rpm code 86h and above; 2: 40h and above; 3: below 40h; 4: idle; 5: correction at its limit (11Eh.4 clear).

Code: 1B5A-1B6C and 781F-782E build the index, 1B7F selects this table when the sensor has not just switched, 1B93-1BA2 add the automatic offset and read the word, 1BF5/1BFF add or subtract it from er1, limited at 1C07-5F58 and stored in 148h at 1C68. With 116h.0 clear the code reads a second copy 1713h bytes higher (1B9D). The base ROM of eCtune has the same step logic at 1BC0-1C20.

In the emulator: With its values raised by a quarter: injector time -6 % at hot air and -6 % at tip in (and in 12 more legs).

## 0x60EA Closed Loop Proportional Step

- Shape: grid, 2 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: High

Values: 12 little-endian words, 6 for manual then 6 for automatic, same index as the integral step table: jump applied to the short-term correction 148h (8000h = 1.0) when the oxygen sensor switches. Only the first 24 bytes are read; the remaining 32 are zero filler.

Code: 1B89 selects it when the sensor state has just changed (125h.1 set, 1B86) and PSWL.5 is clear; same index, offset and read at 1B93-1BA2, added or subtracted at 1BF5/1BFF, result in 148h at 1C68.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x63A3 Closed Loop Step by Adjustment Input

- Shape: grid, 4 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: Medium

Values: two 12-word sets (the first when 216h.0 is set, the second, at +18h, when clear); in each, words 0..5 indexed by input / 48 and words 6..11 by the folded remainder; step added to the feedback word, / 32768 (0400h = 3.1 %).

Code: 40CF..4144: analog input 3CBh split by DIVB 30h; the two words go to 166h and 168h. 1BEB..1BF5 adds 168h (166h when MAP 12Ch is below 64h) to the oxygen feedback er1 (stored in 148h at 1C68) on the timed step at 1BA9 when MAP is under AEh/A3h. Manual: 216h.3 clear (411F). Which hardware input 3CBh is, is not established.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x63D3 Closed Loop Step by Adjustment Input (Automatic)

- Shape: grid, 4 x 6 words
- Units: % (shown = stored / 327.68)
- Confidence: Medium

Values: same layout as the manual table: two 12-word sets by 216h.0, each 6 words by input / 48 and 6 by folded remainder; step / 32768.

Code: 4122 selects it instead of 63A3 when the automatic flag 216h.3 is set; same path to 166h/168h and 1BEB..1BF5. Bytes identical to 63A3.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

Back to [[P30 type tables|P30-type-tables]].
