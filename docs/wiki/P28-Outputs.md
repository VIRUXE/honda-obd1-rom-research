# P28 type: Outputs

The 5 items of the category "Outputs" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60F9` | [Fan Output Coolant Temperature Control Disable](#0x60f9-fan-output-coolant-temperature-control-disable) | on / off | Low |
| `0x6535` | [EGR Command Scaling by Analog Input](#0x6535-egr-command-scaling-by-analog-input) | (shown = stored / 128) | Low, carried from the P30 type |
| `0x653A` | [EGR Map Switch-On Delay vs MAP](#0x653a-egr-map-switch-on-delay-vs-map) | as stored (firings) | Medium, carried from the P30 type |
| `0x653E` | [EGR Map Switch-Off Delay vs MAP](#0x653e-egr-map-switch-off-delay-vs-map) | as stored (firings) | Medium, carried from the P30 type |
| `0x76E0` | [EGR Valve Lift Target Map](#0x76e0-egr-valve-lift-target-map) | (shown = cell x 1) | Hand-named, read from the code |

## 0x60F9 Fan Output Coolant Temperature Control Disable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Low

Values: option byte, FF = disabled (stock); 00 = output P0.3 is also driven low on a stored coolant sensor fault or when the raw coolant sample 3D0h is below the inline threshold at 4CF0/4CFA (FFh in stock).

Code: Not in the P30 type (its 439A-43A9 has no such test). 4CDC-4D09: SB PSWL.4 ; needs 217h.6 set and 217h.4 clear ; LCB A,tbl\_60f9 ; JNE 4D09 skips ; else JBS 212h.5 (fault bit, code 6 by position) or [3D0h] below the threshold (latched in 2BDh) -&gt; RB PSWL.4. PSWL.4 is written to P0.3 at 4DB1-4DB3. That P0.3 is the radiator fan output is the wiki's name; 3D0h is the coolant A/D slot (3C8h in the P30 type) by the +8 shift. The same PSWL.4 is cleared by the electrical-load logic at 4D32/4D4B, so the output role is not certain.

## 0x6535 EGR Command Scaling by Analog Input

- Shape: grid, 1 x 5 bytes
- Units: (shown = stored / 128)
- Confidence: Low, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 5 bytes, factor = byte / 128, indexed by (analog sample 3C4h + 1Fh) / 64, with index 4 when that sum overflows. Stock FFh x4, 80h. Carried from the table at 0x6417 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2190-21A3 build the index from the multiplexed analog sample 3C4h and read the byte; 21A8-21B1 multiply it with the EGR lift target from map 75DC plus trim 2F1h (2158-218F) and 21B7 stores the command 2F3h. Runs only with the EGR option 116h.7 (off in stock). Which sensor 3C4h is was not found; it is read nowhere else.

## 0x653A EGR Map Switch-On Delay vs MAP

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: as stored (firings)
- Confidence: Medium, carried from the P30 type

Values: delay in passes of the engine calculation (counted down once per pass at 0A8A), loaded into 386h; stock FFh at both points (VCAL 2 layout: x high, y, x low, y). Breakpoints: MAP code 235h, two points (FFh and 00h). Carried from the table at 0x641C of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's. Values shown as stored. Counted down at 0x0AB8, in the engine calculation (0x0A9A ran twice per revolution in the emulator).

Code: 0A72..0A83: on a change of 226h.5 (EGR lift 2F2h above the inline threshold at 0A48, FFh in this calibration) with 226h.5 now set, LB A,235h ; VCAL 2 loads timer 386h; while it runs 219h.6 keeps its old state (0A84..0A8F). 219h.6 selects the 11-row alternative fuel and ignition maps 71D6h/73DEh (1259, 0B61). Only runs with 216h.7 (option 6009h, 00 here) and 216h.3 set. EGR is inferred from ADCR3H -&gt; 2F5h/2F2h (29A1..29E6), code 12 and the wiki's name for 6009h. Placeholder input is right.

## 0x653E EGR Map Switch-Off Delay vs MAP

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: as stored (firings)
- Confidence: Medium, carried from the P30 type

Values: delay in passes of the engine calculation, loaded into 387h; stock FFh at both points (VCAL 2 layout). Breakpoints: MAP code 235h, two points (FFh and 00h). Carried from the table at 0x6420 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: 0A75..0A83: same code as 641C; selected when 226h.5 has just cleared (JBS 226h.5 skips INC DP / MOV X1,#tbl\_6420), timer 387h, during which 219h.6 stays set so the alternative maps stay in use. Same conditions and same inference as 641C.

## 0x76E0 EGR Valve Lift Target Map

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x703C; columns: MAP kPa at 0x700A)
- Units: (shown = cell x 1)
- Confidence: Hand-named, read from the code

How far the EGR valve is asked to open at each engine speed and load, with axes of its own. All zero in the factory ROM, which has EGR switched off. Shown as stored.

Back to [[P28 type tables|P28-type-tables]].
