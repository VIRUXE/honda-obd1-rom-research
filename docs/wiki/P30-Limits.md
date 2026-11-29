# P30 type: Limits

The 24 items of the category "Limits" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x1831` | [Speed Limit](#0x1831-speed-limit) | km/h (shown = stored) | Hand-named, read from the code |
| `0x584D` | [Torque Reduction Request Level Thresholds](#0x584d-torque-reduction-request-level-thresholds) | V (shown = stored x 5 / 256) | Hand-named, read from the code |
| `0x6013` | [Debug Mode: Speed Limiter Variant](#0x6013-debug-mode-speed-limiter-variant) | on / off | High |
| `0x62B8` | [Fuel Cut Recovery Fuel Decay Step vs Coolant](#0x62b8-fuel-cut-recovery-fuel-decay-step-vs-coolant) | ms per 4 firings (shown = stored x 0.0032) | Medium |
| `0x631F` | [Decel Fuel Cut Entry RPM vs Coolant Temp](#0x631f-decel-fuel-cut-entry-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | High |
| `0x632D` | [Decel Fuel Cut Resume RPM vs Coolant Temp](#0x632d-decel-fuel-cut-resume-rpm-vs-coolant-temp) | RPM (low-cam rpm code) | High |
| `0x633B` | [Decel Fuel Cut Entry RPM vs Coolant Temp (Automatic)](#0x633b-decel-fuel-cut-entry-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | High |
| `0x6349` | [Decel Fuel Cut Resume RPM vs Coolant Temp (Automatic)](#0x6349-decel-fuel-cut-resume-rpm-vs-coolant-temp-automatic) | RPM (low-cam rpm code) | High |
| `0x6357` | [Decel Fuel Cut MAP Threshold vs RPM (Cut Active)](#0x6357-decel-fuel-cut-map-threshold-vs-rpm-cut-active) | kPa (shown = stored x 0.36105 + 11.43) | High |
| `0x6363` | [Decel Fuel Cut MAP Threshold vs RPM](#0x6363-decel-fuel-cut-map-threshold-vs-rpm) | kPa (shown = stored x 0.36105 + 11.43) | High |
| `0x636F` | [Decel Fuel Cut MAP Threshold Altitude Offset](#0x636f-decel-fuel-cut-map-threshold-altitude-offset) | kPa (shown = stored x 0.36105) | High |
| `0x6373` | [Rev Limit Resume (Low Cam) (Whole Entry)](#0x6373-rev-limit-resume-low-cam-whole-entry) | as stored | High |
| `0x6375` | [Rev Limit Resume (Low Cam)](#0x6375-rev-limit-resume-low-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x6379` | [Rev Limit Cut (Low Cam) (Whole Entry)](#0x6379-rev-limit-cut-low-cam-whole-entry) | as stored | High |
| `0x637B` | [Rev Limit Cut (Low Cam)](#0x637b-rev-limit-cut-low-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x637F` | [Rev Limit Resume (High Cam) (Whole Entry)](#0x637f-rev-limit-resume-high-cam-whole-entry) | as stored | High |
| `0x6381` | [Rev Limit Resume (High Cam)](#0x6381-rev-limit-resume-high-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x6385` | [Rev Limit Cut (High Cam) (Whole Entry)](#0x6385-rev-limit-cut-high-cam-whole-entry) | as stored | High |
| `0x6387` | [Rev Limit Cut (High Cam)](#0x6387-rev-limit-cut-high-cam) | RPM (shown = 1875000 / stored) | Hand-named, read from the code |
| `0x653A` | [Coolant Fuel Correction (Cylinder Cut Mode)](#0x653a-coolant-fuel-correction-cylinder-cut-mode) | (shown = stored / 64) | Low |
| `0x6548` | [Torque Reduction Fuel Factor vs MAP](#0x6548-torque-reduction-fuel-factor-vs-map) | (shown = stored / 256) | Medium |
| `0x65C6` | [Torque Reduction Fuel Cut Cylinder Pattern](#0x65c6-torque-reduction-fuel-cut-cylinder-pattern) | as stored | Medium |
| `0x65CC` | [Cylinder Cut Recovery Fuel vs Coolant Temperature](#0x65cc-cylinder-cut-recovery-fuel-vs-coolant-temperature) | ms (shown = stored x 0.0032) | Medium |
| `0x7A4D` | [Speed Limiter Always On](#0x7a4d-speed-limiter-always-on) | on / off | Hand-named, read from the code |

## 0x1831 Speed Limit

- Shape: one byte
- Units: km/h (shown = stored)
- Confidence: Hand-named, read from the code

Road speed of the speed limiter, in km/h. 255 means none. This number is inside an instruction (CMPB 0B4h at 0x182E) of the ROM with number 230; do not use it on another ROM without checking.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x584D Torque Reduction Request Level Thresholds

- Shape: grid, 7 x 4 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: Hand-named, read from the code

Thresholds for the torque reduction request input 0BFh: the request level is 1 plus the number of rows whose threshold it exceeds (0x10D2 to 0x10E3 with the comparisons at 0x5828). The column depends on engine speed and manifold pressure flags. FFh throughout in the factory ROM, so the request never rises. Among the instructions (0x584D) in the ROM with number 230; the P28 type keeps this table at 0x66EA. Shown as the voltage of the torque reduction request input 0BFh (an A/D channel, top eight bits of 5 V).

## 0x6013 Debug Mode: Speed Limiter Variant

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte used only when 6011 is non-zero; bit 7 becomes flag 216h.2, the variant that has the road speed limiter (0x7A3E, 0x1828); with 6011 = 0 the flag is the inverted bit 6 of the gearbox strap input, or 0 when 600B is non-zero.

Code: 0x55D3 to 0x55EC: when r0 (byte 6011) is not zero, LCB A, tbl\_6013; SLLB A; MB 216h.2, C; otherwise RC, and with 600B = 0 the strap sample shifted twice and inverted

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x62B8 Fuel Cut Recovery Fuel Decay Step vs Coolant

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms per 4 firings (shown = stored x 0.0032)
- Confidence: Medium

Values: word, amount subtracted per step from the added fuel 1DEh (4Bh cold, 7Dh warm). Breakpoints: coolant temperature (0C1h). Values shown as stored. Taken off the fuel added after a fuel cut each time a counter reloaded to 4 runs out, so every fourth firing; the added fuel is injector time, 3.2 us per count.

Code: 3FB9..3FBF VCAL 1 (word result, stored at 1E0h); 1E6F..1E77 subtracts 1E0h from 1DEh every fourth pass (counter 17Eh); 1DEh is loaded at 1E8D..1EAD after a fuel cut (counter 17Dh, set from 11Ch.2) and copied to 142h. 3-byte entries: breakpoint, word.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x631F Decel Fuel Cut Entry RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: low-cam rpm code (A0h = 3000 rpm cold, 5Bh = 1422 rpm hot). Breakpoints: coolant temperature (0C1h).

Code: 3EF0/3F00 VCAL 0 on 0C1h, high byte of 17Ah (17Bh); 177C loads it while the cut is not active (11Ch.2 clear), compared with 12Dh at 17BF. Manual gearbox (216h.3 clear).

In the emulator: With its values raised by a quarter: injector time -3 % at cold lift off (cold drive); fuel cut stop 3880 resume 2519 became - rpm at cold lift off (cold drive); number of injections 239 to 622 at cold lift off (cold drive).

## 0x632D Decel Fuel Cut Resume RPM vs Coolant Temp

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: low-cam rpm code (90h = 2500 rpm cold, 40h = 1000 rpm hot). Breakpoints: coolant temperature (0C1h).

Code: 3EED/3EFC VCAL 0 on 0C1h, low byte of word 17Ah (5FB5); 1783 loads it when cut flag 11Ch.2 is set and 17BF compares it with rpm 12Dh. Manual gearbox: selected when 216h.3 is clear (3EF3).

In the emulator: With its values raised by a quarter: injector time -4 % at coast 2 (second warm drive) and -3 % at cold lift off (cold drive) (and in 1 more leg); fuel cut stop 3880 resume 2519 became stop 3880 resume 3649 rpm at cold lift off (cold drive) and stop 4872 resume 905 became stop 4872 resume 1079 rpm at coast 2 (second warm drive) (and in 1 more leg); number of injections 4 to 12 at coast 2 (second warm drive) and 239 to 520 at cold lift off (cold drive) (and in 1 more leg).

## 0x633B Decel Fuel Cut Entry RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h).

Code: Same use as 631F (17Bh, read at 177C); 3EF9 selects it when 216h.3 is set. Bytes identical to 631F.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only with the automatic gearbox.

## 0x6349 Decel Fuel Cut Resume RPM vs Coolant Temp (Automatic)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: High

Values: low-cam rpm code. Breakpoints: coolant temperature (0C1h).

Code: Same use as 632D (17Ah, read at 1783); 3EF6 selects it when the automatic flag 216h.3 is set.

In the emulator: With its values raised by a quarter: fuel cut stop 3370 resume 911 became stop 3370 resume 1075 rpm at lift off (automatic drive); number of injections 38 to 58 at lift off (automatic drive). The code read this table only with the automatic gearbox.

## 0x6357 Decel Fuel Cut MAP Threshold vs RPM (Cut Active)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High

Values: MAP code threshold (kPa = code x 0.36105 + 11.43), lowered by the barometric offset 17Ch. Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 176D selects it while the decel fuel cut is active (11Ch.2 set); 8 counts higher than the entry table, so fuel resumes at a higher manifold pressure. Same compare at 1772-5984 into 126h.0. Also read at 1930 while the decel lean-out flag 123h.5 is set.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6363 Decel Fuel Cut MAP Threshold vs RPM

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: High

Values: MAP code threshold (kPa = code x 0.36105 + 11.43), lowered by the barometric offset 17Ch. Breakpoints: engine speed (low-cam rpm code 12Dh).

Code: 1767 selects it while no cut is active (11Ch.2 clear); VCAL 0 at 1772, minus 17Ch, compared with MAP 12Ch at 5984 into 126h.0, which blocks the decel fuel cut at 1856. Also read at 1928 (plus 2) for the 5 percent decel lean-out 154h = F3h, and at 5A9E (plus 10h).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x636F Decel Fuel Cut MAP Threshold Altitude Offset

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: barometric pressure (MAP code scale), kPa)
- Units: kPa (shown = stored x 0.36105)
- Confidence: High

Values: MAP code subtracted from the cut threshold (0 at F9h, 30h at 00h). Breakpoints: barometric sample (0A4h), 2 points, clamped.

Code: 3EE5..3EEB VCAL 2 on 0A4h, stored in 17Ch; subtracted at 1773 and 1940 from the fuel-cut MAP threshold curves tbl\_6363/tbl\_6357 before the compare with MAP 12Ch. Layout: x high, y, x low, y.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6373 Rev Limit Resume (Low Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High

Values: 3 little-endian words: [0] threshold on word 0B6h (2B1Eh), [2] crank period, rpm = 1875000 / value (0101h = 7296), [4] slope raising the period per unit of 0B6h above [0]. Values shown as stored.

Code: 3F36/3F45 loads word [2]; 3F51..3FA2 ramps 182h (wiki 'Actual Rev Resume') toward it, through 511D (period = [2] + (0B6h - [0]) x [4] / 65536) when warm and above the rpm gate 223h.2; 181A compares with 0ACh. Low cam = 21Fh.1 clear (3F3C). Wiki: 6375 Low Cam Rev Limit Reset. 0B6h looks like the road-speed pulse period (not proven here).

In the emulator: With every byte raised by 2: fuel cut stop 3880 resume 2519 became stop 3880 resume 2428 rpm at cold lift off (cold drive).

## 0x6375 Rev Limit Resume (Low Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel comes back below this engine speed while VTEC is off. Keep it below the cut.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6379 Rev Limit Cut (Low Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High

Values: 3 little-endian words: [0] threshold on 0B6h, [2] crank period, rpm = 1875000 / value (00FDh = 7411), [4] slope. Values shown as stored.

Code: 3F39/3F4A loads word [2] of X2; 3F51..3F9F ramps 180h (wiki 'Actual Rev Cut') toward it, same 511D formula; compared with 0ACh at 181A. Low cam (21Fh.1 clear). Wiki: 637B Low Cam Rev Limit Set.

In the emulator: With every byte raised by 2: injector time +403 % at lift off (automatic drive) and +219 % at cold lift off (cold drive) (and in 13 more legs); idle valve duty +4.5 points at cold lift off (cold drive) and -3.4 points at lift off (and in 3 more legs); number of injections 38 to 12 at lift off (automatic drive) and 174 to 85 at tip in (and in 14 more legs).

## 0x637B Rev Limit Cut (Low Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel is cut above this engine speed while VTEC is off.

In the emulator: With its values raised by a quarter: injector time +229 % at cold lift off (cold drive).

## 0x637F Rev Limit Resume (High Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High

Values: 3 little-endian words as the low-cam entry: threshold on 0B6h, crank period (0101h = 7296 rpm), slope. Values shown as stored.

Code: 3F3F selects it instead of 6373 when 21Fh.1 (high-cam maps in use) is set; result in 182h. Wiki: 6381 High Cam Rev Limit Reset.

In the emulator: With every byte raised by 2: idle valve duty -9.3 points at lift off and -6.1 points at coast 2 (second warm drive).

## 0x6381 Rev Limit Resume (High Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel comes back below this engine speed while VTEC is on. Keep it below the cut.

In the emulator: With its values raised by a quarter: idle valve duty -0.7 points at lift off.

## 0x6385 Rev Limit Cut (High Cam) (Whole Entry)

- Shape: 6 bytes
- Units: as stored
- Confidence: High

Values: 3 little-endian words as the low-cam entry: threshold on 0B6h, crank period (00FDh = 7411 rpm), slope. Values shown as stored.

Code: 3F42 selects it instead of 6379 when 21Fh.1 is set; result in 180h. Wiki: 6387 High Cam Rev Limit Set; README binds 6387 as the rev limiter period.

In the emulator: With every byte raised by 2: injector time -1 % at full throttle (second warm drive); idle valve duty -5.0 points at lift off and -0.7 points at coast 2 (second warm drive); number of injections 1533 to 995 at full throttle (second warm drive) and 1504 to 1023 at full throttle.

## 0x6387 Rev Limit Cut (High Cam)

- Shape: one word
- Units: RPM (shown = 1875000 / stored)
- Confidence: Hand-named, read from the code

Fuel is cut above this engine speed while VTEC is on. The engine is on the high cam at the limiter, so this is the one that matters at full power.

In the emulator: With its values raised by a quarter: number of injections 1533 to 1174 at full throttle (second warm drive) and 1504 to 1185 at full throttle.

## 0x653A Coolant Fuel Correction (Cylinder Cut Mode)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: (shown = stored / 64)
- Confidence: Low

Values: fuel factor byte on the scale of the other coolant corrections (40h = 1.0); stock all FFh. Breakpoints: coolant temperature (0C1h).

Code: 7 (breakpoint, value) pairs, not plain data: 4003..4008 VCAL 0 on 0C1h, stored in 15Eh; 5BBA..5BC2 puts it in the coolant fuel factor 153h in place of the 6034..605E curves when 11Dh.4 is set. 11Dh.4 is set at 1137 next to the mask table tbl\_65c6 (00,00,11,55,77,FF); calling that a cylinder-cut mode is my reading, the mode itself is not identified.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6548 Torque Reduction Fuel Factor vs MAP

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: (shown = stored / 256)
- Confidence: Medium

Values: fuel factor, byte / 256 (FFh = no reduction); 7 pairs for VCAL 0 in the first 14 bytes, the remaining 24 bytes are zero and not read. Breakpoints: MAP code 12Ch.

Code: 18D8-18E0 look it up with MAP 12Ch only while the torque-reduction cut is active (11Dh.4, set at 1137); the result goes to 154h at 194D and multiplies the fuel correction at 1D08-1D11. The feature is off in stock (116h.5 clear); the placeholder length of 38 bytes includes unused filler.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x65C6 Torque Reduction Fuel Cut Cylinder Pattern

- Shape: grid, 1 x 6 bytes
- Units: as stored
- Confidence: Medium

Values: 6 bytes, one per request level 2..7 (index = level - 2). Each byte is a mask over 8 consecutive injection events, bit set = that injection is skipped: 00h, 00h, 11h (1 in 4), 55h (1 in 2), 77h (3 in 4), FFh (all). Values shown as stored.

Code: 114D indexes it with r1-2 (request level from analog input ADCR5 in 0BFh and pin P4.6, 107C-1134) and stores the byte in 1CBh; the injection interrupt tests bit 1CCh of 1CBh at 05A2 and skips the injection at 0585. The whole block needs 116h.5, which is clear in stock (option bytes 600B/6016, 5624-5634). That the requester is a traction-control type unit is inferred, not shown.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x65CC Cylinder Cut Recovery Fuel vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: ms (shown = stored x 0.0032)
- Confidence: Medium

Values: 7 triplets (coolant byte, word); extra injection amount for a cylinder's first injection after it was cut, injector time units; all FFFFh in stock. Breakpoints: coolant temperature. Values shown as stored. Shown in milliseconds on the scale of the injector pulse (3.2 us per count, as the dead time table, which the emulator confirmed).

Code: 4592: LB A,0C1h, VCAL 1, result to 144h; 0590 (injection interrupt) loads 144h into the per-cylinder addition 3B6h[X1] when flag 11Dh.4 (cylinder-cut mode, set at 1137) is on and the cylinder's cut bit in 1CBh has just cleared. Not plain data: it is a (byte, word) curve. Sits right after the cut patterns tbl\_65c6.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x7A4D Speed Limiter Always On

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the road speed limiter runs even while flag 116h.2 is clear (0x7A3E to 0x7A47). On in the factory ROM, but the speed it cuts at is FFh, so it never acts. Among the instructions (0x7A4D) in the ROM with number 230; the P28 type has the same switch at 0x60EF.

Back to [[P30 type tables|P30-type-tables]].
