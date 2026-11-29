# P28 type: Limits

The 25 items of the category "Limits" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60EF` | [Speed Limiter Always On](#0x60ef-speed-limiter-always-on) | on / off | Medium |
| `0x60F2` | [Speed Limiter Disabled](#0x60f2-speed-limiter-disabled) | on / off | Medium |
| `0x60FD` | [Speed Limiter in Test Mode](#0x60fd-speed-limiter-in-test-mode) | on / off | Medium |
| `0x63B9` | [Fuel Cut Recovery Fuel Decay Step vs Coolant](#0x63b9-fuel-cut-recovery-fuel-decay-step-vs-coolant) | ms per 4 firings (shown = stored x 0.0032) | Medium, carried from the P30 type |
| `0x643F` | [Decel Fuel Cut Entry RPM vs Coolant Temp](#0x643f-decel-fuel-cut-entry-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | High |
| `0x644D` | [Decel Fuel Cut Resume RPM vs Coolant Temp](#0x644d-decel-fuel-cut-resume-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | High, carried from the P30 type |
| `0x645B` | [Decel Fuel Cut Entry RPM vs Coolant Temp (Automatic)](#0x645b-decel-fuel-cut-entry-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | High |
| `0x6469` | [Decel Fuel Cut Resume RPM vs Coolant Temp (Automatic)](#0x6469-decel-fuel-cut-resume-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | High, carried from the P30 type |
| `0x6477` | [Decel Fuel Cut MAP Threshold vs RPM (Cut Active)](#0x6477-decel-fuel-cut-map-threshold-vs-rpm-cut-active) | kPa (shown = stored x 0.36105 + 11.43) | High, carried from the P30 type |
| `0x6483` | [Decel Fuel Cut MAP Threshold vs RPM](#0x6483-decel-fuel-cut-map-threshold-vs-rpm) | kPa (shown = stored x 0.36105 + 11.43) | High, carried from the P30 type |
| `0x648F` | [Decel Fuel Cut MAP Threshold Altitude Offset](#0x648f-decel-fuel-cut-map-threshold-altitude-offset) | kPa (shown = stored x 0.36105) | High, carried from the P30 type |
| `0x6493` | [Rev Limit Resume (Low Cam) (Whole Entry)](#0x6493-rev-limit-resume-low-cam-whole-entry) | as stored | High, carried from the P30 type |
| `0x6495` | [Rev Limit Resume (Low Cam)](#0x6495-rev-limit-resume-low-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x6499` | [Rev Limit Cut (Low Cam) (Whole Entry)](#0x6499-rev-limit-cut-low-cam-whole-entry) | as stored | High, carried from the P30 type |
| `0x649B` | [Rev Limit Cut (Low Cam)](#0x649b-rev-limit-cut-low-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x649F` | [Rev Limit Resume (High Cam) (Whole Entry)](#0x649f-rev-limit-resume-high-cam-whole-entry) | as stored | High, carried from the P30 type |
| `0x64A1` | [Rev Limit Resume (High Cam)](#0x64a1-rev-limit-resume-high-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x64A5` | [Rev Limit Cut (High Cam) (Whole Entry)](#0x64a5-rev-limit-cut-high-cam-whole-entry) | as stored | High, carried from the P30 type |
| `0x64A7` | [Rev Limit Cut (High Cam)](#0x64a7-rev-limit-cut-high-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x64A9` | [Speed Limiter RPM Thresholds by Gear](#0x64a9-speed-limiter-rpm-thresholds-by-gear) | RPM (low-cam rpm code) | Medium |
| `0x66CE` | [Coolant Fuel Correction (Cylinder Cut Mode)](#0x66ce-coolant-fuel-correction-cylinder-cut-mode) | (shown = stored / 64) | Medium |
| `0x66DC` | [Torque Reduction Fuel Factor vs MAP](#0x66dc-torque-reduction-fuel-factor-vs-map) | (shown = stored / 256) | Medium |
| `0x66EA` | [Torque Reduction Request Level Thresholds](#0x66ea-torque-reduction-request-level-thresholds) | V (shown = stored x 5 / 256) | Medium |
| `0x67B6` | [Torque Reduction Fuel Cut Cylinder Pattern](#0x67b6-torque-reduction-fuel-cut-cylinder-pattern) | as stored | Medium, carried from the P30 type |
| `0x67BC` | [Cylinder Cut Recovery Fuel vs Coolant Temperature](#0x67bc-cylinder-cut-recovery-fuel-vs-coolant-temperature) | ms (shown = stored x 0.0032) | Medium, carried from the P30 type |

## 0x60EF Speed Limiter Always On

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); non-zero runs the road speed limiter even when the speed limiter flag is clear.

Code: Not in the P30 type. 1985-198C in the fuel cut routine: JBS 11Eh.2 -&gt; 198E, else LCB A,tbl\_60ef ; JEQ 19B0 skips the limiter. 198E-19AC is the limiter of the P30 type (its 1828-1846): rpm code 133h above C8h and road speed 0CCh at or above the inline FFh (1994) sets the fuel cut PSWL.5 at 19AC. 11Eh.2 is taken to be the copy of 216h.2 (as 116h.2 is in the P30 type), the flag set from 60FDh or the strap.

## 0x60F2 Speed Limiter Disabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, FF = disabled (stock), 00 = speed limiter allowed.

Code: Same table as the P30 type's 600B (the align file has it as sure; the hint 600D is wrong). Same four reads as 600B: 7B5D (non-zero forces the limiter flag 216h.2 to 0 on the strap path, P30 55E0), 600E (217h.6 from the inverted bit 7 of strap 3C7h instead of 216h.2, P30 5EE7), 6049 (non-zero keeps 216h.5 at 0, P30 562C), 5238 (zero gives specification code 02h, P30 4902). New here: 47DC non-zero skips the per-gear limiter block 47E2-4863 (table 64A9h) and 5161 the strap bit 3C9h.7 in status byte 3ACh.

## 0x60FD Speed Limiter in Test Mode

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when test mode 60FBh is non-zero; 00 (stock) clears the speed limiter flag 216h.2, FF sets it; with 60FBh = 0 the flag comes from 7BA4h, 60F2h, 7BA5h and the inverted bit 6 of strap 3CFh.

Code: Same table as the P30 type's 6013 (the align file paired 6013 with 6100h, which is wrong: 6100h is 6016). 5FCE-5FE7: r0 non-zero -&gt; LCB A,tbl\_60fd ; SLLB A ; MB 216h.2,C (P30 55D3-55EC). 216h.2 gives specification code 01h at 5233 and, as 11Eh.2, runs the speed limiter at 1985-19AC. The P30 name carries its own address (6013).

## 0x63B9 Fuel Cut Recovery Fuel Decay Step vs Coolant

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms per 4 firings (shown = stored x 0.0032)
- Confidence: Medium, carried from the P30 type

Values: word, amount subtracted per step from the added fuel 1DEh (4Bh cold, 7Dh warm). Breakpoints: coolant temperature (0C1h). Carried from the table at 0x62B8 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Taken off the fuel added after a fuel cut each time a counter reloaded to 4 runs out, so every fourth firing; the added fuel is injector time, 3.2 us per count.

Code: 3FB9..3FBF VCAL 1 (word result, stored at 1E0h); 1E6F..1E77 subtracts 1E0h from 1DEh every fourth pass (counter 17Eh); 1DEh is loaded at 1E8D..1EAD after a fuel cut (counter 17Dh, set from 11Ch.2) and copied to 142h. 3-byte entries: breakpoint, word.

## 0x643F Decel Fuel Cut Entry RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: low-cam rpm code (A0h = 3000 rpm cold, 5Bh = 1422 rpm hot). Breakpoints: coolant temperature (0D9h).

Code: Same table as the P30 type's 631F (same bytes; the align file paired 631F with 645Bh, which is the automatic one). 45E7-4606: MOV X1,#tbl\_644d (resume, already named) ; MOV X2,#tbl\_643f, kept when 216h.3 is clear (manual) ; CAL 5839 on 0D9h for X1 (low byte) then X2 (high byte) of the stored threshold word (P30 3EED-3F08, word 17Ah used by the decel fuel cut compare). Placeholder input is right.

## 0x644D Decel Fuel Cut Resume RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High, carried from the P30 type

Values: low-cam rpm code (90h = 2500 rpm cold, 40h = 1000 rpm hot). Breakpoints: coolant temperature (0C1h). Carried from the table at 0x632D of the P30 type, whose code this was read from (the tables were paired by order, bytes 93%); the RAM addresses named are that ROM's.

Code: 3EED/3EFC VCAL 0 on 0C1h, low byte of word 17Ah (5FB5); 1783 loads it when cut flag 11Ch.2 is set and 17BF compares it with rpm 12Dh. Manual gearbox: selected when 216h.3 is clear (3EF3).

## 0x645B Decel Fuel Cut Entry RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: low-cam rpm code (A0h cold, 83h/80h mid, 5Bh hot). Breakpoints: coolant temperature (0D9h).

Code: Same table as the P30 type's 633B (the align file also paired 6182 and 631F with it; those are 628Fh and 643Fh). 45ED-45F3: with 216h.3 (automatic) set MOV X1,#tbl\_6469 ; MOV X2,#tbl\_645b, then the same two CAL 5839 lookups as 643Fh (45F8, 4600). Placeholder input is right.

## 0x6469 Decel Fuel Cut Resume RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High, carried from the P30 type

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h). Carried from the table at 0x6349 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: Same use as 632D (17Ah, read at 1783); 3EF6 selects it when the automatic flag 216h.3 is set.

## 0x6477 Decel Fuel Cut MAP Threshold vs RPM (Cut Active)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High, carried from the P30 type

Values: MAP code threshold (kPa = code x 0.36105 + 11.43), lowered by the barometric offset 17Ch. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x6357 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 176D selects it while the decel fuel cut is active (11Ch.2 set); 8 counts higher than the entry table, so fuel resumes at a higher manifold pressure. Same compare at 1772-5984 into 126h.0. Also read at 1930 while the decel lean-out flag 123h.5 is set.

## 0x6483 Decel Fuel Cut MAP Threshold vs RPM

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High, carried from the P30 type

Values: MAP code threshold (kPa = code x 0.36105 + 11.43), lowered by the barometric offset 17Ch. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x6363 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 1767 selects it while no cut is active (11Ch.2 clear); VCAL 0 at 1772, minus 17Ch, compared with MAP 12Ch at 5984 into 126h.0, which blocks the decel fuel cut at 1856. Also read at 1928 (plus 2) for the 5 percent decel lean-out 154h = F3h, and at 5A9E (plus 10h).

## 0x648F Decel Fuel Cut MAP Threshold Altitude Offset

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: MAP code subtracted from the cut threshold (0 at F9h, 30h at 00h). Breakpoints: barometric sample (0A4h), 2 points, clamped. Carried from the table at 0x636F of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3EE5..3EEB VCAL 2 on 0A4h, stored in 17Ch; subtracted at 1773 and 1940 from the fuel-cut MAP threshold curves tbl\_6363/tbl\_6357 before the compare with MAP 12Ch. Layout: x high, y, x low, y.

## 0x6493 Rev Limit Resume (Low Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 3 little-endian words: [0] threshold on word 0B6h (2B1Eh), [2] crank period, rpm = 1875000 / value (0101h = 7296), [4] slope raising the period per unit of 0B6h above [0]. Carried from the table at 0x6373 of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3F36/3F45 loads word [2]; 3F51..3FA2 ramps 182h (wiki 'Actual Rev Resume') toward it, through 511D (period = [2] + (0B6h - [0]) x [4] / 65536) when warm and above the rpm gate 223h.2; 181A compares with 0ACh. Low cam = 21Fh.1 clear (3F3C). Wiki: 6375 Low Cam Rev Limit Reset. 0B6h looks like the road-speed pulse period (not proven here).

## 0x6495 Rev Limit Resume (Low Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel comes back below this engine speed while VTEC is off. Keep it below the cut.

## 0x6499 Rev Limit Cut (Low Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 3 little-endian words: [0] threshold on 0B6h, [2] crank period, rpm = 1875000 / value (00FDh = 7411), [4] slope. Carried from the table at 0x6379 of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3F39/3F4A loads word [2] of X2; 3F51..3F9F ramps 180h (wiki 'Actual Rev Cut') toward it, same 511D formula; compared with 0ACh at 181A. Low cam (21Fh.1 clear). Wiki: 637B Low Cam Rev Limit Set.

## 0x649B Rev Limit Cut (Low Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel is cut above this engine speed while VTEC is off.

## 0x649F Rev Limit Resume (High Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 3 little-endian words as the low-cam entry: threshold on 0B6h, crank period (0101h = 7296 rpm), slope. Carried from the table at 0x637F of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3F3F selects it instead of 6373 when 21Fh.1 (high-cam maps in use) is set; result in 182h. Wiki: 6381 High Cam Rev Limit Reset.

## 0x64A1 Rev Limit Resume (High Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel comes back below this engine speed while VTEC is on. Keep it below the cut.

## 0x64A5 Rev Limit Cut (High Cam) (Whole Entry)

- Shape: 4 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 3 little-endian words as the low-cam entry: threshold on 0B6h, crank period (00FDh = 7411 rpm), slope. Carried from the table at 0x6385 of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3F42 selects it instead of 6379 when 21Fh.1 is set; result in 180h. Wiki: 6387 High Cam Rev Limit Set; README binds 6387 as the rev limiter period.

## 0x64A7 Rev Limit Cut (High Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel is cut above this engine speed while VTEC is on. The engine is on the high cam at the limiter, so this is the one that matters at full power.

## 0x64A9 Speed Limiter RPM Thresholds by Gear

- Shape: grid, 6 x 2 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: 6 byte pairs indexed by the detected gear 251h (0..5): byte 0 = low-cam rpm code used while flag 234h.3 is set, byte 1 = code used while it is clear; the flag is set when the code is below the engine speed 238h. Stock 02h/01h for gear 0, FFh/FFh (never) for the rest.

Code: Not in the P30 type. 4813-4827: LB A,251h ; SLLB ; LC A,tbl\_64a9[ACC] ; CMPB ACC (or ACCH),238h ; MB 234h.3,C. Block 47DC-486C runs only with 60F2h = 0 and strap bit 3C9h.7 set and no faults: with 234h.1 (speed word 0CEh against the inline FFFFh at 47F1/47F7) and 234h.2 (0D4h against [311h] + FFh) set it sets 234h.4, which adds FFh to the ignition retard sum at 0FBF, and with 234h.3 as well it sets 12Dh.4, which cuts fuel at 1937 -&gt; 19AC. All inline thresholds are FFh in stock, so the feature is off; calling it a speed limiter rests on the 60F2h gate.

## 0x66CE Coolant Fuel Correction (Cylinder Cut Mode)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Medium

Values: fuel factor byte on the scale of the other coolant corrections (40h = 1.0); 7 pairs; stock all FFh. Breakpoints: coolant temperature (0D9h).

Code: Same table as the P30 type's 653Ah. 4670..4677: LB A,r2 (0D9h) ; MOV X1,#66CEh ; CAL 5839 ; stored in 16Eh, between the lookups of 6148h and 6156h; 1E6C..1E6E use 16Eh as the coolant fuel factor only when 125h.4 is set (torque reduction active, set at 11FB next to the cylinder mask table 67B6h). Placeholder shape is wrong: it is a curve by coolant temperature.

## 0x66DC Torque Reduction Fuel Factor vs MAP

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: (shown = stored / 256)
- Confidence: Medium

Values: fuel factor, byte / 256 (FFh = no reduction); 7 pairs; stock all FFh. Breakpoints: MAP code 132h.

Code: Same table as the P30 type's 6548h. 1A4C JBS 125h.4 -&gt; 1AA8: LB A,132h ; MOV X1,#66DCh ; CAL 5839 ; stored in 166h (1ADD), which multiplies the fuel term at 1F4F..1F58. 125h.4 is the torque-reduction state set at 11FB; the feature is off in stock (inline thresholds FFh at 10FB..115F).

## 0x66EA Torque Reduction Request Level Thresholds

- Shape: grid, 7 x 4 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: 7 rows of 4 bytes: thresholds for the analog request 0D7h (ADCR5H); the request level is 1 plus the number of rows whose threshold it exceeds. Column = 0, +2 when 131h.6 is set (rpm code 133h above an inline limit), +1 when 131h.7 is set (MAP 132h above an inline limit). Stock all FFh. Values shown as stored. Shown as the voltage of the torque reduction request input 0D7h (A/D channel 5, top eight bits of 5 V).

Code: 1152..11A2: r0 = column, ADD A,#66EAh ; MOV DP,A ; LB A,0D7h ; CMPCB A,[DP] ; ADD DP,#4 repeated up to 7 rows with r1 counting; above row 0 sets 0B8h.6 (1175), rows 2 on need 11Ah.3 and 11Ah.7 clear, row 4 is skipped by the coolant test at 1199. The level goes to 19Ch (11F9) and selects the cylinder pattern 67B6h (1211) and the retard curves 6706h/675Eh. The P30 type keeps these thresholds in its code area (584Dh). The inline CMPB 0D7h,#FFh at 115F makes the table unreachable in stock.

## 0x67B6 Torque Reduction Fuel Cut Cylinder Pattern

- Shape: grid, 1 x 6 bytes
- Units: as stored
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 6 bytes, one per request level 2..7 (index = level - 2). Each byte is a mask over 8 consecutive injection events, bit set = that injection is skipped: 00h, 00h, 11h (1 in 4), 55h (1 in 2), 77h (3 in 4), FFh (all). Carried from the table at 0x65C6 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 114D indexes it with r1-2 (request level from analog input ADCR5 in 0BFh and pin P4.6, 107C-1134) and stores the byte in 1CBh; the injection interrupt tests bit 1CCh of 1CBh at 05A2 and skips the injection at 0585. The whole block needs 116h.5, which is clear in stock (option bytes 600B/6016, 5624-5634). That the requester is a traction-control type unit is inferred, not shown.

## 0x67BC Cylinder Cut Recovery Fuel vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms (shown = stored x 0.0032)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 7 triplets (coolant byte, word); extra injection amount for a cylinder's first injection after it was cut, injector time units; all FFFFh in stock. Breakpoints: coolant temperature. Carried from the table at 0x65CC of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown in milliseconds on the scale of the injector pulse (3.2 us per count, as the dead time table).

Code: 4592: LB A,0C1h, VCAL 1, result to 144h; 0590 (injection interrupt) loads 144h into the per-cylinder addition 3B6h[X1] when flag 11Dh.4 (cylinder-cut mode, set at 1137) is on and the cylinder's cut bit in 1CBh has just cleared. Not plain data: it is a (byte, word) curve. Sits right after the cut patterns tbl\_65c6.

Back to [[P28 type tables|P28-type-tables]].
