# P28 type: Automatic Gearbox

The 36 items of the category "Automatic Gearbox" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60FC` | [Automatic Gearbox](#0x60fc-automatic-gearbox) | on / off | High |
| `0x6197` | [After-Start Enrichment Decay Rates (Auto, In Gear)](#0x6197-after-start-enrichment-decay-rates-auto-in-gear) | per firing (shown = stored / 2097152) | Medium, carried from the P30 type |
| `0x652D` | [Gear Detection Thresholds](#0x652d-gear-detection-thresholds) | km/h per 1000 rpm (shown = stored x 256000 / 1875000) | High, carried from the P30 type |
| `0x656A` | [Lock-Up Throttle Line Margin vs Road Speed](#0x656a-lock-up-throttle-line-margin-vs-road-speed) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x6578` | [A/T Gear Estimate 4-3 Downshift Speed vs Throttle](#0x6578-at-gear-estimate-4-3-downshift-speed-vs-throttle) | km/h (shown = stored) | High |
| `0x658A` | [A/T Gear Estimate 3-4 Upshift Speed vs Throttle](#0x658a-at-gear-estimate-3-4-upshift-speed-vs-throttle) | km/h (shown = stored) | High |
| `0x659C` | [A/T Gear Estimate 3-2 Downshift Speed vs Throttle](#0x659c-at-gear-estimate-3-2-downshift-speed-vs-throttle) | km/h (shown = stored) | High |
| `0x65AE` | [A/T Gear Estimate 2-3 Upshift Speed vs Throttle](#0x65ae-at-gear-estimate-2-3-upshift-speed-vs-throttle) | km/h (shown = stored) | High |
| `0x65C0` | [A/T Gear Estimate 2-1 Downshift Speed vs Throttle](#0x65c0-at-gear-estimate-2-1-downshift-speed-vs-throttle) | km/h (shown = stored) | High |
| `0x65D2` | [A/T Gear Estimate 1-2 Upshift Speed vs Throttle](#0x65d2-at-gear-estimate-1-2-upshift-speed-vs-throttle) | km/h (shown = stored) | High |
| `0x65E4` | [A/T Gear Estimate Ratio Limits by Gear](#0x65e4-at-gear-estimate-ratio-limits-by-gear) | km/h per 1000 rpm (shown = 30141.4 / stored) | Medium |
| `0x65F4` | [Lock-Up Release Throttle vs Road Speed (D3)](#0x65f4-lock-up-release-throttle-vs-road-speed-d3) | V (shown = stored x 5 / 256) | High, carried from the P30 type |
| `0x660C` | [Lock-Up Re-Engage Throttle vs Road Speed (D3)](#0x660c-lock-up-re-engage-throttle-vs-road-speed-d3) | V (shown = stored x 5 / 256) | High, carried from the P30 type |
| `0x6624` | [Lock-Up Release Throttle vs Road Speed (D4)](#0x6624-lock-up-release-throttle-vs-road-speed-d4) | V (shown = stored x 5 / 256) | High |
| `0x663C` | [Lock-Up Re-Engage Throttle vs Road Speed (D4)](#0x663c-lock-up-re-engage-throttle-vs-road-speed-d4) | V (shown = stored x 5 / 256) | High |
| `0x6654` | [Lock-Up Throttle Open Threshold vs Road Speed (Clear)](#0x6654-lock-up-throttle-open-threshold-vs-road-speed-clear) | V above closed (shown = stored x 5 / 1024) | High, carried from the P30 type |
| `0x665E` | [Lock-Up Throttle Open Threshold vs Road Speed (Set)](#0x665e-lock-up-throttle-open-threshold-vs-road-speed-set) | V above closed (shown = stored x 5 / 1024) | High, carried from the P30 type |
| `0x6668` | [Lock-Up Slip Duty Addition vs Throttle (3rd Gear)](#0x6668-lock-up-slip-duty-addition-vs-throttle-3rd-gear) | % (shown = stored x 100 / 1023) | Medium |
| `0x6677` | [Lock-Up Slip Duty Addition vs Throttle (4th Gear)](#0x6677-lock-up-slip-duty-addition-vs-throttle-4th-gear) | % (shown = stored x 100 / 1023) | Medium |
| `0x6686` | [Lock-Up Slip Control Throttle Low Limit (3rd Gear)](#0x6686-lock-up-slip-control-throttle-low-limit-3rd-gear) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x6694` | [Lock-Up Slip Control Throttle High Limit (3rd Gear)](#0x6694-lock-up-slip-control-throttle-high-limit-3rd-gear) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x66A2` | [Lock-Up Slip Control Throttle Low Limit (4th Gear)](#0x66a2-lock-up-slip-control-throttle-low-limit-4th-gear) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x66B0` | [Lock-Up Slip Control Throttle High Limit (4th Gear)](#0x66b0-lock-up-slip-control-throttle-high-limit-4th-gear) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x66BE` | [A/T Torque Reduction Ignition Factor vs Road Speed](#0x66be-at-torque-reduction-ignition-factor-vs-road-speed) | (shown = stored / 256) | Medium |
| `0x66C6` | [A/T Torque Reduction Ignition Recovery Step vs Speed](#0x66c6-at-torque-reduction-ignition-recovery-step-vs-speed) | per 10.24 ms (shown = stored / 256) | Medium |
| `0x6AE2` | [Idle Valve In-Gear Addition vs Coolant Temp (Automatic)](#0x6ae2-idle-valve-in-gear-addition-vs-coolant-temp-automatic) | % (shown = stored / 163.83) | High, carried from the P30 type |
| `0x6AFD` | [Idle Valve In-Gear Addition vs Idle Target (Automatic)](#0x6afd-idle-valve-in-gear-addition-vs-idle-target-automatic) | per column: Idle target (RPM): RPM; Opening (%): % | High, carried from the P30 type |
| `0x6C3C` | [Shift-Up Indicator Condition Thresholds (Vacuum)](#0x6c3c-shift-up-indicator-condition-thresholds-vacuum) | kPa (shown = stored x 0.36105) | Medium, carried from the P30 type |
| `0x6C44` | [Shift-Up Indicator Condition Thresholds (Manifold Pressure)](#0x6c44-shift-up-indicator-condition-thresholds-manifold-pressure) | kPa (shown = stored x 0.36105 + 11.43) | Medium, carried from the P30 type |
| `0x6C46` | [Shift-Up Indicator Condition Thresholds (Throttle)](#0x6c46-shift-up-indicator-condition-thresholds-throttle) | V (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x6C48` | [Shift-Up Indicator Condition Thresholds (Engine Speed)](#0x6c48-shift-up-indicator-condition-thresholds-engine-speed) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x6C4C` | [Shift-Up Indicator Condition Thresholds (Road Speed)](#0x6c4c-shift-up-indicator-condition-thresholds-road-speed) | km/h (shown = stored) | Medium, carried from the P30 type |
| `0x6C52` | [Shift-Up Indicator Road Speed by Gear and Condition](#0x6c52-shift-up-indicator-road-speed-by-gear-and-condition) | km/h (shown = stored) | Medium, carried from the P30 type |
| `0x6DA0` | [Tip-In Ignition Retard Hold Count by Gear (Gear Index 1 to 5)](#0x6da0-tip-in-ignition-retard-hold-count-by-gear-gear-index-1-to-5) | as stored (firings) | High |
| `0x6DC3` | [A/T Brake Stall Ignition Retard vs Throttle](#0x6dc3-at-brake-stall-ignition-retard-vs-throttle) | ° (shown = stored / 4) | High, carried from the P30 type |
| `0x6DCF` | [Tip-In Ignition Retard Gear Factor](#0x6dcf-tip-in-ignition-retard-gear-factor) | (shown = stored / 128) | High, carried from the P30 type |

## 0x60FC Automatic Gearbox

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte used only when test mode 60FBh is non-zero; FF (stock) sets the automatic flag 216h.3; with 60FBh = 0 the flag is bit 7 of strap input 3CFh.

Code: Same table as the P30 type's 6012 (hint confirmed): 5FC0-5FCB LB A,r2 (strap 3CFh) ; r0 non-zero -&gt; LCB A,tbl\_60fc ; SLLB A ; 7B45 MB 216h.3,C (P30 55C5-55D0). 216h.3 selects every (Automatic) table, e.g. 4610, 4689, 46AA. New here: 7B48-7B4F, when the flag is set 227h.0 takes bit 7 of 7BA6h. The P30 name carries its own address (6012).

## 0x6197 After-Start Enrichment Decay Rates (Auto, In Gear)

- Shape: grid, 1 x 4 words
- Units: per firing (shown = stored / 2097152)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 4 little-endian 8.8 fixed-point words, same layout as the manual table. Carried from the table at 0x609F of the P30 type, whose code this was read from (the tables were paired by code 4, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 151F selects it when 116h.3 (automatic) is set and input flag 111h.5 is clear; used by 1522-1552 exactly as the manual table. The meaning of 111h.5 (gear position input) is taken from the pgmfi.org wiki.

## 0x652D Gear Detection Thresholds

- Shape: grid, 1 x 4 words
- Units: km/h per 1000 rpm (shown = stored x 256000 / 1875000)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 4 words, ascending: road speed km/h x crank period / 256 (about 7324 x km/h per rpm); upper limits of gears 1 to 4, above the last = gear 5. Carried from the table at 0x6403 of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Shown as road speed per 1000 rpm: the stored word is km/h x crank period / 256, and rpm = 1875000 / period.

Code: 3EB6..3ECB multiplies 0B4h by crank period 0ACh and counts the words it exceeds; 3ED4 stores gear number 1..5 in 24Fh (wiki 'Current gear'). eCtune GearRatioTable (4 words) agrees. Skipped (gear 1) on speed-sensor fault flags 217h.5/214h.0; automatic (216h.3) forces 5.

## 0x656A Lock-Up Throttle Line Margin vs Road Speed

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: throttle sensor counts (0B9h) subtracted from the lock-up throttle lines. Breakpoints: road speed km/h. Carried from the table at 0x6480 of the P30 type, whose code this was read from (the tables were paired by order, bytes 86%); the RAM addresses named are that ROM's.

Code: 31DE..31E4 look it up with 0B4h into r4; 3200/3220 subtract it from the D3/D4 throttle lines before comparing with 0B9h to set 22Eh.4/22Eh.6, which reload hold timer 2CEh at 33BB..33C6 in the lock-up solenoid routine (P0.4 at 3387).

## 0x6578 A/T Gear Estimate 4-3 Downshift Speed vs Throttle

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: km/h (shown = stored)
- Confidence: High

Values: road speed km/h; while the estimate is 4th gear, 4th is kept as long as road speed 0CCh is above this (89h at full throttle to 1Eh closed). Breakpoints: throttle position (0D1h), 9 points.

Code: Not in the P30 type (new block 38E3-39B5, D4 range 211h.7). 3902-3918: MOV X1,#tbl\_658a ; CMPB 2B1h,#4 ; JLT ; MOV X1,#tbl\_6578 ; LB A,0D1h ; CAL 5839 ; MOVB r6,#4 ; CMPB A,0CCh ; JLT 3952 takes 4th. r6 is stored as the estimated gear 2B1h (39B2) and, after the ratio check with 65E4h, as 2B2h, which the lock-up logic tests at 3A08. The gearbox shifts by itself; the ECU only follows it. Placeholder gave no input: it is throttle.

## 0x658A A/T Gear Estimate 3-4 Upshift Speed vs Throttle

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: km/h (shown = stored)
- Confidence: High

Values: road speed km/h above which the estimate goes to 4th gear (9Eh at full throttle to 33h closed). Breakpoints: throttle position (0D1h), 9 points.

Code: 3902-3918: used when the estimated gear 2B1h is below 4 (JLT 390E keeps tbl\_658a) ; LB A,0D1h ; CAL 5839 ; CMPB A,0CCh ; JLT 3952 with r6 = 4. Higher than the 4-3 line 6578h, so the pair is a hysteresis. D4 range only (211h.7 set, 38FC). Not in the P30 type.

## 0x659C A/T Gear Estimate 3-2 Downshift Speed vs Throttle

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: km/h (shown = stored)
- Confidence: High

Values: road speed km/h; while the estimate is 3rd or higher, 3rd is kept as long as road speed 0CCh is above this (61h to 1Eh). Breakpoints: throttle position (0D1h), 9 points.

Code: 391A-3932: MOV X1,#tbl\_65ae ; CMPB 2B1h,#3 ; JLT ; MOV X1,#tbl\_659c ; LB A,0D1h ; CAL 5839 ; MOVB r6,#3 ; CMPB A,0CCh ; JLT 3952 takes 3rd. Entered from the D4 path when 4th fails and directly in the D3 range (211h.6, 38F9). Not in the P30 type.

## 0x65AE A/T Gear Estimate 2-3 Upshift Speed vs Throttle

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: km/h (shown = stored)
- Confidence: High

Values: road speed km/h above which the estimate goes to 3rd gear (6Dh at full throttle to 26h closed). Breakpoints: throttle position (0D1h), 9 points.

Code: 391A-3932: used when the estimated gear 2B1h is below 3 ; LB A,0D1h ; CAL 5839 ; CMPB A,0CCh ; JLT 3952 with r6 = 3. Hysteresis partner of 659Ch. Not in the P30 type.

## 0x65C0 A/T Gear Estimate 2-1 Downshift Speed vs Throttle

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: km/h (shown = stored)
- Confidence: High

Values: road speed km/h; while the estimate is 2nd or higher, 2nd is kept as long as road speed 0CCh is above this (29h to 0Bh). Breakpoints: throttle position (0D1h), 9 points.

Code: 3934-394C: MOV X1,#tbl\_65d2 ; CMPB 2B1h,#2 ; JLT ; MOV X1,#tbl\_65c0 ; LB A,0D1h ; CAL 5839 ; MOVB r6,#2 ; CMPB A,0CCh ; JLT 3952 takes 2nd, else r6 = 1 (394E). Not in the P30 type.

## 0x65D2 A/T Gear Estimate 1-2 Upshift Speed vs Throttle

- Shape: curve, 9 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: km/h (shown = stored)
- Confidence: High

Values: road speed km/h above which the estimate goes to 2nd gear (3Ah at full throttle to 11h closed). Breakpoints: throttle position (0D1h), 9 points.

Code: 3934-394C: used when the estimated gear 2B1h is below 2 ; LB A,0D1h ; CAL 5839 ; CMPB A,0CCh ; JLT 3952 with r6 = 2. Hysteresis partner of 65C0h. Not in the P30 type.

## 0x65E4 A/T Gear Estimate Ratio Limits by Gear

- Shape: grid, 2 x 4 words
- Units: km/h per 1000 rpm (shown = 30141.4 / stored)
- Confidence: Medium

Values: 8 little-endian words. Words 0-3 for estimated gear 4, 3, 2, 1: the estimate is lowered by one when crank period 0C4h is below speed word 0CEh x 256 / value (engine too fast for the gear). Words 4-7 for gear 4, 3, 2, 1: raised by one (up to 4, or 3 in D3) when 0C4h is at or above 0CEh x 256 / value. Stock 0475h 06B0h 0C43h 3ADEh, 032Eh 0453h 0666h 0B51h. Values shown as stored. Shown as road speed per 1000 rpm (30141.4 / word): the estimate compares the crank period with the speed word x 256 / value.

Code: 38F3 MOV DP,#tbl\_65e4, INC DP twice per gear stepped down (392D, 3947, 3950). 3958-39B1, only with 218h.2 set, timer 2E2h run out and 22Eh.2 set: LC A,8[DP] ; DIV with 0CEh ; CMP 0C4h,A ; JGE 39A7 raises r7 ; else LC A,[DP] ; DIV ; CMP 0C4h,A ; JGE keeps ; DECB r7. r7 is stored as 2B2h (39B5), tested by the lock-up logic at 3A08. That 0CEh is the road speed pulse period is inferred from this use. Not in the P30 type.

## 0x65F4 Lock-Up Release Throttle vs Road Speed (D3)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High, carried from the P30 type

Values: throttle sensor byte 0B9h above which lock-up is released (FAh = never). Breakpoints: road speed km/h. Carried from the table at 0x648E of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 31E5..31F8: looked up with 0B4h, compared with 0B9h while 22Eh.5 is clear, sets 22Eh.5; with selector input 211h.6 (D3) 22Eh.5 reloads timer 2CDh at 336B, which blocks lock-up solenoid A (P0.4, 3387).

## 0x660C Lock-Up Re-Engage Throttle vs Road Speed (D3)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High, carried from the P30 type

Values: throttle sensor byte 0B9h below which lock-up is allowed again. Breakpoints: road speed km/h. Carried from the table at 0x64A6 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 31EC..31F8: looked up with 0B4h, compared with 0B9h while 22Eh.5 is set (hysteresis partner of the D3 release line), clears 22Eh.5 used at 336B for P0.4.

## 0x6624 Lock-Up Release Throttle vs Road Speed (D4)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle sensor byte 0D1h above which lock-up is released (FAh = never). Breakpoints: road speed km/h (0CCh), 12 points.

Code: Same table as the P30 type's 64BE (hint confirmed). 37C1-37D8: LB A,0CCh ; MOV X1,#tbl\_6624 ; CAL 5839 ; STB A,r3, used while 22Eh.7 is clear (JBS 22Eh.7 skips LB A,r3) ; CMPB A,r5 with r5 = throttle 0D1h (378E) ; MB 22Eh.7,C, the same flag and order as P30 3205-3218. Placeholder input is right.

## 0x663C Lock-Up Re-Engage Throttle vs Road Speed (D4)

- Shape: curve, 12 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: High

Values: throttle sensor byte 0D1h below which lock-up is allowed again. Breakpoints: road speed km/h (0CCh), 12 points.

Code: Same table as the P30 type's 64D6 (hint confirmed). 37CA-37D8: LB A,0CCh ; MOV X1,#tbl\_663c ; CAL 5839 ; STB A,r2, the value compared with throttle r5 while 22Eh.7 is set (hysteresis partner of 6624h) ; MB 22Eh.7,C. Placeholder input is right.

## 0x6654 Lock-Up Throttle Open Threshold vs Road Speed (Clear)

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V above closed (shown = stored x 5 / 1024)
- Confidence: High, carried from the P30 type

Values: scaled throttle counts (0BCh) above the learned closed position [311h]. Breakpoints: road speed km/h. Carried from the table at 0x64EE of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored. Throttle sensor volts above the learned closed position (10-bit counts of 5 / 1024 V).

Code: 325B..326F: used while 22Eh.3 is set; value + [311h] is compared with 0BCh and the result written to 22Eh.3 (throttle open), which selects the powered or coasting lock-up conditions at 3335 for P0.4.

## 0x665E Lock-Up Throttle Open Threshold vs Road Speed (Set)

- Shape: curve, 5 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V above closed (shown = stored x 5 / 1024)
- Confidence: High, carried from the P30 type

Values: scaled throttle counts (0BCh) above the learned closed position [311h]. Breakpoints: road speed km/h. Carried from the table at 0x64F8 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3263..326F: used while 22Eh.3 is clear (the higher, switch-on side of the hysteresis); value + [311h] compared with 0BCh sets 22Eh.3, tested at 3335.

## 0x6668 Lock-Up Slip Duty Addition vs Throttle (3rd Gear)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: throttle position, V)
- Units: % (shown = stored x 100 / 1023)
- Confidence: Medium

Values: 5 triplets (byte, little-endian word): word added to the learned lock-up duty [316h]; the sum is limited to 0300h and becomes the lock-up solenoid duty command 2A8h/2A6h. Stock 0200h at FFh, 0070h at 10h, 0050h at 08h, 0080h at 04h, 0 at 0. Breakpoints: throttle position 0D1h minus the slip-control high limit 2ADh (from 6694h). Values shown as stored.

Code: 3C42..3C7E: LB A,2ACh ; MOVB r0,2ADh ; MOV X1,#6668h ; DP = 316h; when the throttle 0D1h is above both limits, SUBB A,r0 ; VCAL 0 (triplet lookup at 5894 in this ROM) ; ADD A,[DP], clamp 0300h, CAL 5B75, stored in 2A8h (3C98) and 2A6h (3CBE). Used while gear byte 2B2h is 3 or less (3C51); the P30 type has no such table in its data area. That 2A6h is the solenoid duty is taken from the P30 notes on the slip-control block, not traced here.

## 0x6677 Lock-Up Slip Duty Addition vs Throttle (4th Gear)

- Shape: curve, 5 points of breakpoint byte + word (breakpoints: throttle position, V)
- Units: % (shown = stored x 100 / 1023)
- Confidence: Medium

Values: 5 triplets (byte, little-endian word): word added to the learned lock-up duty [318h], sum limited to 0300h, lock-up solenoid duty command 2A8h/2A6h. Stock 0200h at FFh, 0008h at 20h, 0010h at 10h, 0080h at 04h, 0 at 0. Breakpoints: throttle position 0D1h minus the slip-control high limit 2AFh (from 66B0h). Values shown as stored.

Code: 3C55..3C64: when gear byte 2B2h is above 3, LB A,2AEh ; MOVB r0,2AFh ; MOV X1,#6677h and DP = 318h replace the 3rd-gear set; same use as 6668h (VCAL 0 at 3C71, ADD A,[DP], 2A8h at 3C98).

## 0x6686 Lock-Up Slip Control Throttle Low Limit (3rd Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: throttle sensor byte 0B9h, lower edge of the slip-control window. Breakpoints: road speed km/h. Carried from the table at 0x6502 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3228..322C store it in 29Fh; 3235..323E set 22Fh.3 when 29Fh &lt; 0B9h &lt;= 2A0h, and 3413/342E use 29Fh - 0B9h to shape the slip target for lock-up solenoid B duty (298h -&gt; 0DFh at 35A0). Used when 22Fh.7 is set, whose speed ratio constant 397Eh against 57D6h (34E4) gives 1.53 = 3rd/4th; the gear label is inferred from that.

## 0x6694 Lock-Up Slip Control Throttle High Limit (3rd Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: throttle sensor byte 0B9h, upper edge of the slip-control window. Breakpoints: road speed km/h. Carried from the table at 0x6510 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 322E..3233 store it in 2A0h; 3235..323E use it as the upper bound of 22Fh.3 and 3539/3549 use 2A0h - 0B9h for the solenoid B duty when 22Fh.7 is set.

## 0x66A2 Lock-Up Slip Control Throttle Low Limit (4th Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: throttle sensor byte 0B9h, lower edge of the slip-control window. Breakpoints: road speed km/h. Carried from the table at 0x651E of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3241..3246: input is road speed (r4 = 0B4h saved at 3227), stored in 2A1h; 324F..3258 set 22Fh.4 when 2A1h &lt; 0B9h &lt;= 2A2h, and 3422 uses 2A1h when 22Fh.7 is clear (ratio constant 57D6h).

## 0x66B0 Lock-Up Slip Control Throttle High Limit (4th Gear)

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: throttle sensor byte 0B9h, upper edge of the slip-control window. Breakpoints: road speed km/h. Carried from the table at 0x652C of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3248..324D: input is road speed (r4 = 0B4h), stored in 2A2h; upper bound of 22Fh.4 at 324F and read at 3543 for the solenoid B duty when 22Fh.7 is clear.

## 0x66BE A/T Torque Reduction Ignition Factor vs Road Speed

- Shape: curve, 4 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: (shown = stored / 256)
- Confidence: Medium

Values: 4 pairs (speed, factor byte): the ignition map value is multiplied by factor / 256 while the request is active; stock all FFh (no reduction). Breakpoints: road speed km/h (0CCh).

Code: 2C57..2C5F: LB A,0CCh ; MOV X1,#66BEh ; CAL 5839 (pair lookup) ; r2 -&gt; 247h (2C91); 0BB6..0BBC multiply the 2-D ignition map result by 247h and keep the high byte when 247h is not 0. The block 2BBF..2C91 runs only with 227h.0 (automatic 216h.3 and the option byte at 7BA6h, 00 in stock, 7B45..7B4F) and follows two input lines read from the latch at 4700h bits 7 and 6 (5D0E..5D1C into 258h, then 22Ch.0/22Ch.2); it also drives P0.4 (2C7F). Who sends the request is not shown; torque reduction is my reading of an ignition cut asked for from outside. Placeholder shape is wrong: it is a curve by road speed.

## 0x66C6 A/T Torque Reduction Ignition Recovery Step vs Speed

- Shape: curve, 4 points of breakpoint byte + byte (breakpoints: road speed, km/h)
- Units: per 10.24 ms (shown = stored / 256)
- Confidence: Medium

Values: 4 pairs (speed, step byte): amount added to the ignition factor 247h on each pass after the request ends, until it overflows and the reduction stops; stock all FFh (ends at once). Breakpoints: road speed km/h (0CCh). Values shown as stored. Added to the torque reduction ignition factor by the 10.24 ms task.

Code: 2C60..2C65: LB A,0CCh ; MOV X1,#66C6h ; CAL 5839 ; STB A,2ACh (2C79). 2C3F..2C46: LB A,2ACh ; ADDB A,247h, on carry 22Ch.4 is cleared (2C4C), else the sum is the new 247h. Same gating as 66BEh (227h.0). In the listing 2ACh is also written by the lock-up code at 37F1.

## 0x6AE2 Idle Valve In-Gear Addition vs Coolant Temp (Automatic)

- Shape: curve, 9 points of breakpoint byte + word (breakpoints: temperature byte, °C)
- Units: % (shown = stored / 163.83)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 9 triplets (temperature byte, little-endian word): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: coolant temperature. Carried from the table at 0x686C of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 96%); the RAM addresses named are that ROM's.

Code: 2D39: reached only for an automatic (2D12) with the park/neutral input 211h.5 clear (5CF8); VCAL 1 with 0C1h; the result, or the larger value from 6887h when warm, is stored in 264h and added to the command at 30F5.

## 0x6AFD Idle Valve In-Gear Addition vs Idle Target (Automatic)

- Shape: grid, 5 x 2 words
- Units: per column: Idle target (RPM): RPM; Opening (%): %
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 5 pairs of little-endian words (target period descending, value): idle valve opening word (same units as the valve command 25Ch, which is limited to 3FFFh). Breakpoints: idle target crank period, word 258h (rpm = 1875000 / value). Carried from the table at 0x6887 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 2D44: when coolant 0C1h is below 34h (warm), CAL 4efe interpolates the word pairs with 258h; 2D4C keeps the larger of this and the 686Ch value, stored in 264h (2D51).

## 0x6C3C Shift-Up Indicator Condition Thresholds (Vacuum)

- Shape: grid, 4 x 2 bytes
- Units: kPa (shown = stored x 0.36105)
- Confidence: Medium, carried from the P30 type

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused). Carried from the table at 0x69A8 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

## 0x6C44 Shift-Up Indicator Condition Thresholds (Manifold Pressure)

- Shape: grid, 1 x 2 bytes
- Units: kPa (shown = stored x 0.36105 + 11.43)
- Confidence: Medium, carried from the P30 type

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused). Carried from the table at 0x69A8 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

## 0x6C46 Shift-Up Indicator Condition Thresholds (Throttle)

- Shape: grid, 1 x 2 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused). Carried from the table at 0x69A8 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

## 0x6C48 Shift-Up Indicator Condition Thresholds (Engine Speed)

- Shape: grid, 2 x 2 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused). Carried from the table at 0x69A8 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

## 0x6C4C Shift-Up Indicator Condition Thresholds (Road Speed)

- Shape: grid, 3 x 2 bytes
- Units: km/h (shown = stored)
- Confidence: Medium, carried from the P30 type

Values: 11 hysteresis pairs (release byte, set byte): 4 x manifold vacuum 0A6h (PA-MAP, set when below) -&gt; 22Dh.0-.3; 1 x MAP code 235h -&gt; 22Dh.4; 1 x throttle 0B9h -&gt; 22Dh.5; 2 x engine speed low-cam rpm code 236h -&gt; 22Dh.6-.7; 3 x road speed km/h 0B4h -&gt; 22Eh.0-.2; all FFh in stock (function unused). Carried from the table at 0x69A8 of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 45EC: X1 = table, DP = 22Dh, CAL 5277 with r2 = 0A6h (inverted) x4, 574F r2 = 235h, 5755 r2 = 0B9h, 4608 r2 = 236h x2, 4610 DP = 22Eh r2 = 0B4h x3. Reached only when 227h.3 is set and 216h.3 (automatic) is clear; the flags feed the gear/speed logic 4649-47E8 that ends in MB P0.5,C. 'Shift-up indicator' is inferred from that logic (gear, speed per gear, neutral and brake switches).

## 0x6C52 Shift-Up Indicator Road Speed by Gear and Condition

- Shape: grid, 10 x 4 bytes
- Units: km/h (shown = stored)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: 40 road-speed bytes (km/h): index = condition offset (0, 4, 8, 0Ch, 10h, 14h, 18h, 1Ch or 22h, chosen from coolant/intake temperature, vacuum flags and 216h.0) + gear - 1 (+2 in two cases); all FFh in stock. Carried from the table at 0x69BE of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 4768: ADD A,#tbl\_69be with A = X1 offset + gear 24Fh - 1 (4740-4763), byte stored in 3A9h and compared with road speed 0B4h at 4795 (flag 22Fh.6), which with neutral switch 211h.5 and brake 211h.4 timers decides P0.5 at 47E8.

## 0x6DA0 Tip-In Ignition Retard Hold Count by Gear (Gear Index 1 to 5)

- Shape: grid, 1 x 5 bytes
- Units: as stored (firings)
- Confidence: High

The count for gear index 0 is the byte at 0x6D9F, the last value of Tip-In Ignition Retard vs Engine Speed (0x0E72 to 0x0E7A reads 0x6D9F plus the gear index 251h). Values: 6 bytes indexed by the gear byte 251h (0..5): number of passes the tip-in retard is held before it decays. Stock 15h 01h 06h 04h 01h 01h; byte 0 is also the last value of the curve at 6D92h. Values shown as stored.

Code: 0E72..0E7A: LB A,251h ; EXTND ; LCB A,6D9Fh[ACC] ; MOVB 250h,A when a retard is started; 0E97..0EA0: while 250h is not zero it is counted down and the retard 239h falls by 1 per pass, afterwards by 8 (0EC9). 251h is the gear index that also reads 6DCFh at 47B4..47B6. The P30 type keeps this table in its code area (5B2Eh).

## 0x6DC3 A/T Brake Stall Ignition Retard vs Throttle

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: ° (shown = stored / 4)
- Confidence: High, carried from the P30 type

Values: ignition retard, byte / 4 deg: 0 at 00h, 15h at 26h, 2Ah at 33h, 40h (16 deg) at 4Dh, 0Ch at 9Ah, 0 at FFh. Breakpoints: throttle position (0B9h, high byte of the throttle sample), 6 points. Carried from the table at 0x6B07 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 0D55..0D79: automatic (216h.3), not in park/neutral (211h.5 clear), brake switch on (211h.4), vehicle stopped (21Ah.3 clear), coolant 0C1h &lt; 2Eh, rpm code above 5Ah/60h (222h.1) and throttle inside 24h/26h..9Ah/97h (222h.2): LB A,0B9h ; MOV X1,#tbl\_6b07 ; VCAL 0 ; STB A,23Ch, a retard term summed at 0EE5. Placeholder gave no input: it is throttle, not engine speed.

## 0x6DCF Tip-In Ignition Retard Gear Factor

- Shape: grid, 1 x 5 bytes
- Units: (shown = stored / 128)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: one byte per gear 1..5 (factor / 128: 0, 1.0, 0.8, 0.5, 0.25), then 3 unused FF bytes. Carried from the table at 0x6B13 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 3ED6 reads it with the gear index and stores 250h; 0DF3..0E03 multiplies the rpm curve tbl\_6ae7 (VCAL 0 on 236h) by 250h / 128 inside the tip-in retard block 0DA1..0E2E (manual only, warm, 5..120 km/h, 1000..4000 rpm). Matched mechanically to eCtune TpsRetardParamC.

Back to [[P28 type tables|P28-type-tables]].
