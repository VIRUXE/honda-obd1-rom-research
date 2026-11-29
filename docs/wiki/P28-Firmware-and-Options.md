# P28 type: Firmware and Options

The 33 items of the category "Firmware and Options" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60E5` | [Adjuster Input Option Bits](#0x60e5-adjuster-input-option-bits) | as stored | Medium, carried from the P30 type |
| `0x60EA` | [Ignore Gearbox Variant Strap (Use Alternate Strap Bit)](#0x60ea-ignore-gearbox-variant-strap-use-alternate-strap-bit) | on / off | Medium |
| `0x60ED` | [Load Ignition Retard Enable (Moving, Above 1750 rpm)](#0x60ed-load-ignition-retard-enable-moving-above-1750-rpm) | on / off | Medium, carried from the P30 type |
| `0x60EE` | [Part-Load Fuel Map Extended Region Enable](#0x60ee-part-load-fuel-map-extended-region-enable) | on / off | Low, carried from the P30 type |
| `0x60F1` | [Brake-Switch Alternator Control and P1.6 Output Enable](#0x60f1-brake-switch-alternator-control-and-p16-output-enable) | on / off | Medium, carried from the P30 type |
| `0x60F3` | [Shift-Up Indicator by Variant Strap Enable](#0x60f3-shift-up-indicator-by-variant-strap-enable) | on / off | Medium, carried from the P30 type |
| `0x60F4` | [Specification Code 20h Select](#0x60f4-specification-code-20h-select) | on / off | Medium |
| `0x60F5` | [Specification Code 02h Select](#0x60f5-specification-code-02h-select) | on / off | Medium |
| `0x60F6` | [Serial Data Idle Valve Byte Half Scale](#0x60f6-serial-data-idle-valve-byte-half-scale) | as stored | Medium |
| `0x60F8` | [Individual Cylinder Fuel Trim Enable](#0x60f8-individual-cylinder-fuel-trim-enable) | on / off | High |
| `0x60FB` | [Test Mode](#0x60fb-test-mode) | on / off | Medium |
| `0x60FE` | [Debug Mode: Calibration Set Select (O2/Idle Tables)](#0x60fe-debug-mode-calibration-set-select-o2idle-tables) | on / off | Medium, carried from the P30 type |
| `0x60FF` | [Debug Mode: Electrical Load Detector Fitted](#0x60ff-debug-mode-electrical-load-detector-fitted) | on / off | High |
| `0x6100` | [Debug Mode: Torque Reduction Input Fitted (A/D Channel 5)](#0x6100-debug-mode-torque-reduction-input-fitted-ad-channel-5) | on / off | Low, carried from the P30 type |
| `0x6101` | [Debug Mode: Unused Strap Substitute (No Effect)](#0x6101-debug-mode-unused-strap-substitute-no-effect) | on / off | Medium, carried from the P30 type |
| `0x6102` | [Debug Mode: Shift-Up Indicator Enable](#0x6102-debug-mode-shift-up-indicator-enable) | on / off | Medium, carried from the P30 type |
| `0x6103` | [Debug Mode: No A/T Lock-Up Control](#0x6103-debug-mode-no-at-lock-up-control) | on / off | Medium, carried from the P30 type |
| `0x6104` | [O2 Feedback Inhibit (Debug Mode) or Strap Enable](#0x6104-o2-feedback-inhibit-debug-mode-or-strap-enable) | on / off | Medium |
| `0x6105` | [Debug Mode: Serial Data Link Enable](#0x6105-debug-mode-serial-data-link-enable) | on / off | Medium, carried from the P30 type |
| `0x6DE0` | [Idle Valve Fault Check Upper Current vs Battery](#0x6de0-idle-valve-fault-check-upper-current-vs-battery) | V at the sense input (shown = stored x 5 / 65536) | High, carried from the P30 type |
| `0x6DE6` | [Idle Valve Fault Check Lower Current vs Battery](#0x6de6-idle-valve-fault-check-lower-current-vs-battery) | V at the sense input (shown = stored x 5 / 65536) | High, carried from the P30 type |
| `0x6DEC` | [Idle Valve Fault Fuel Cut RPM vs Throttle](#0x6dec-idle-valve-fault-fuel-cut-rpm-vs-throttle) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x6E18` | [Serial Link RAM Address List](#0x6e18-serial-link-ram-address-list) | as stored | High, carried from the P30 type |
| `0x6F18` | [RAM Start-Up Values (1ADh to 1B8h)](#0x6f18-ram-start-up-values-1adh-to-1b8h) | as stored | High, carried from the P30 type |
| `0x6F24` | [Fault Confirmation Delay per Fault Index](#0x6f24-fault-confirmation-delay-per-fault-index) | as stored | High, carried from the P30 type |
| `0x6F55` | [Fault Code Numbers by Fault Index](#0x6f55-fault-code-numbers-by-fault-index) | as stored | High, carried from the P30 type |
| `0x6F86` | [Data Link Identification Bytes](#0x6f86-data-link-identification-bytes) | as stored | Low |
| `0x6F89` | [EGR Valve Command vs RPM (Test Mode)](#0x6f89-egr-valve-command-vs-rpm-test-mode) | V of lift above closed (shown = stored x 5 / 256) | Medium, carried from the P30 type |
| `0x6F95` | [Fault Recovery Counter Limits (Fault Bits 39-43)](#0x6f95-fault-recovery-counter-limits-fault-bits-39-43) | as stored | High, carried from the P30 type |
| `0x6F9A` | [Injection Done Flag Reset Mask by Crank Position](#0x6f9a-injection-done-flag-reset-mask-by-crank-position) | as stored | Medium, carried from the P30 type |
| `0x6FB2` | [Injection Phase by Crank Position Counter](#0x6fb2-injection-phase-by-crank-position-counter) | as stored | High, carried from the P30 type |
| `0x6FD0` | [Injector Output Sequence Check Table](#0x6fd0-injector-output-sequence-check-table) | as stored | Medium, carried from the P30 type |
| `0x7E02` | [Debug Mode: High-Cam Ignition Map Always (Flag 227h.5)](#0x7e02-debug-mode-high-cam-ignition-map-always-flag-227h5) | on / off | Hand-named, read from the code |

## 0x60E5 Adjuster Input Option Bits

- Shape: 1 bytes
- Units: as stored
- Confidence: Medium, carried from the P30 type

Values: one byte of flag bits (stock 00): bit 1 = use analog input 3C2h directly as trim 241h instead of the resistor-coded lookup in 638Bh; bit 0 = with option 6011h, take adjuster 137h from input 3CCh; bit 2 = trim 2F1h from input 3CBh; bit 3 = idle valve offset 282h from input 3CBh. Carried from the table at 0x6000 of the P30 type, whose code this was read from (the tables were paired by code 10, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: 4071, 40BF and 40D2 load the byte and shift bits 1, 0, 2 and 3 into carry to pick the source of 150h/241h, 137h, 2F1h and 282h (282h is added to the idle valve command at 31A3). The listed first reference, 2996, is not a table read: MOV er0,#6000h is the filter coefficient (0.375) of the ELD average 0F6h.

## 0x60EA Ignore Gearbox Variant Strap (Use Alternate Strap Bit)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); non-zero (with test mode 60FBh = 0) replaces the strap bytes read from 3C7h/3CFh by fixed values.

Code: Same table as the P30 type's 600F (hint confirmed). 5FA0 (from 7DF4, only when 60FBh = 0): non-zero puts bit 6 of strap byte 3C7h into 227h.5 and keeps only bit 7 of it (ANDB r1,#80h; the P30 type forces 80h); 5FB4: non-zero keeps bit 7 of 3CFh (automatic flag 216h.3) and forces bit 6 = 1, so 216h.0 and 216h.2 read 0 from the strap. New in this ROM: 6020 non-zero also clears PSWL.4 (ELD flag 217h.6 = 0) and makes 227h.4 the inverted bit 7 of 3C7h instead of option 60E9h; 5280 non-zero clears the 3C7h bit-6 flag in the reported option byte 3A8h.

## 0x60ED Load Ignition Retard Enable (Moving, Above 1750 rpm)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte, FF = on (stock), 00 = off; sets flag 227h.7. Carried from the table at 0x6007 of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's.

Code: 5591: SLLB A, MB 227h.7,C. Only test at 0BF7: when clear the ignition term 238h is forced to 0; when set, with rpm code 236h above 70h/78h, intake temperature byte below B5h, road speed flag 21Ah.3 set and no 213h.1/21Dh.5/21Ah.4, 238h ramps to the MAP lookup of tbl\_6a34 scaled by 254h (tbl\_6a28 by coolant). 238h is summed at 0ED5 into the group that is negated at 5CF3, so it is a retard.

## 0x60EE Part-Load Fuel Map Extended Region Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Low, carried from the P30 type

Values: option byte, FF = on (stock), 00 = off; sets flag 216h.1 (copied to 116h.1). Carried from the table at 0x6008 of the P30 type, whose code this was read from (the tables were paired by code 12); the RAM addresses named are that ROM's.

Code: 5599: SLLB A, MB 216h.1,C. Tests at 15D4, 1627, 16B5, all in the routine that reads the 20 x 10 maps tbl\_744c/tbl\_7514: when set, the MAP threshold from tbl\_6122 is lowered by 40h (or tbl\_6136 is used) and a delayed flag 11Eh.3 (timers 185h-187h) lets the map value be used in that extra region; when clear the factor is the neutral 40h there. The purpose of those maps is not established, so the name is by mechanism only.

## 0x60F1 Brake-Switch Alternator Control and P1.6 Output Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte, 00 = off (stock), non-zero = on; sets flag 227h.1. Carried from the table at 0x600A of the P30 type, whose code this was read from (the tables were paired by code 10); the RAM addresses named are that ROM's.

Code: 55AE: SLLB A, MB 227h.1,C. Tests: 43F3 (alternator output P0.2 logic: when set, brake switch 211h.4 reloads timer 2C7h and the 4401-443B path can run; when clear it goes straight to 4440), 44D0 (when clear P1.6 is held at 1 and timer 2B1h cleared), 5E77 (idle target selection uses 226h.4 instead of 22Ah.3).

## 0x60F3 Shift-Up Indicator by Variant Strap Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte, 00 = off (stock); non-zero makes 227h.3 follow variant flag 216h.0 and halves the scale of two data-block bytes. Carried from the table at 0x600C of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's.

Code: 5655: with 6011 = 0, JEQ leaves 227h.3 = 0, otherwise MB C,216h.0 -&gt; 227h.3 (565E; uses of 227h.3 as for 6018). 57DA: the byte is also kept in r0 and at 57E6/57F4 decides whether the words 25Ch and 30Ch are shifted once more (when 0) before their high byte goes to 399h/39Ah.

## 0x60F4 Specification Code 20h Select

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); non-zero makes the reported specification code 3A7h = 20h (when the oxygen sensor option 219h.3 is set).

Code: Position of the P30 type's 600D in the specification code routine (P30 48E6), but only that role is left: 521A-5220 MOVB r0,#20h ; LCB A,tbl\_60f4 ; JNE 5253 stores r0 in 3A7h (5253-5257). The O2 feedback inhibit strap enable that 600D also had is done by 6104h in this ROM (609F), and the code after 5220 is blanked with NOPs. Not read anywhere else.

## 0x60F5 Specification Code 02h Select

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); with 60F2h non-zero: non-zero gives specification code 02h, zero lets the code be 08h, 10h or 04h by 216h.0 and 217h.6.

Code: Position of the P30 type's 600E in the specification code routine (P30 4908): 5236-5251 MOVB r0,#02h ; 60F2h = 0 -&gt; done ; LCB A,tbl\_60f5 ; JNE 5253 keeps 02h, else 08h / 10h / 04h. The hint (600E) is right for this read only: the strap-enable role of 600E (P30 568B) does not exist here and the 216h.0 tests around it are NOPs. Not read anywhere else.

## 0x60F6 Serial Data Idle Valve Byte Half Scale

- Shape: 2 bytes
- Units: as stored
- Confidence: Medium

Values: 2 bytes: byte 0 = option, 00 (stock) = the idle valve command 260h and the stored idle value [30Ch] are reported as word x 4 / 256 (FFh on overflow), non-zero = word x 2 / 256; byte 1 (60F7h) is not read by any instruction. Values shown as stored.

Code: 5298-52C2 and on: LCB A,tbl\_60f6 ; MOVB r0,A ; L A,260h ; SLL A ; a second SLL only when r0 = 0 ; high byte to 3A9h, then the same for [30Ch] to the next data byte. In the P30 type this choice is made by 600C (57DA-57F4, bytes 399h/39Ah); here 600C's other role is at 60F3h and the scale has its own byte.

## 0x60F8 Individual Cylinder Fuel Trim Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte, 00 = off (stock): all injectors get the same pulse; non-zero = each pulse is multiplied by its byte of the Individual Cylinder Fuel Trim table 62C7h (80h = 1.0).

Code: 226F-229D: LCB A,tbl\_60f8 ; JEQ 229F (one pulse for all) ; else MOV X1,#tbl\_62c7 and for each injector word up to 3BCh: LCB A,[X1] ; SWAP ; MUL ; SLL ; ROL, limited to FFFFh, VCAL 4, CAL 5991, ST A,[DP]. The P30 type runs the same loop unconditionally (1FBE-1FE4 with tbl\_61ba), so the byte is new.

## 0x60FB Test Mode

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); non-zero = the option flags come from the debug bytes 60FCh-6105h instead of the strap inputs.

Code: Same table as the P30 type's 6011 (align: sure). 5F99 -&gt; 7DF4 STB A,r0: every CMPB r0,#0 in the option routine (5FC1, 5FCE, 5FEA, 5FFF, 601B, 603C, 6054, 6065, 607E, 608F, 60BD) picks the debug byte when it is non-zero, and 7DFA takes 227h.5 from 7E02h. Other reads: 2BA9 (non-zero suppresses the fault action at 2BAF), 3D22/3DA3/4B9A (test 0AFh first), 499D (with bit 1 of 60E5h zeroes a trim). Their purpose was not worked out. The P30 name carries its own address (6011); here the byte is 60FBh.

## 0x60FE Debug Mode: Calibration Set Select (O2/Idle Tables)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte used only when 6011 is non-zero; FF (stock) sets flag 216h.0, 00 clears it; with 6011 = 0 the flag is the inverted bit 6 of strap input 3C7h. Carried from the table at 0x6014 of the P30 type, whose code this was read from (the tables were paired by code 6, order); the RAM addresses named are that ROM's.

Code: 55F4 -&gt; 5601 MB 216h.0,C. 216h.0 (116h.0) is tested at 19A9 (O2 switch threshold 1Fh or baro-dependent 21h/1Fh), 1B9A (offset into the closed-loop table at 60EA), 1BE2 (640h or 6E0h period limit), 4125 (idle table tbl\_63a3/63d3 or +18h), 46DB-4739 (shift-up table offset), 48F8-4913 (specification code), 565B (copied to 227h.3 when 600C is set), 5691.

## 0x60FF Debug Mode: Electrical Load Detector Fitted

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte used only when test mode 60FBh is non-zero; FF (stock) sets flag 217h.6; with 60FBh = 0 the flag is 216h.2 if 60F2h = 0, else the inverted bit 7 of strap input 3C7h, and 0 when 60EAh is non-zero.

Code: Same table as the P30 type's 6015 (hint confirmed): 5FFF-6019 r0 non-zero -&gt; LCB A,tbl\_60ff ; SLLB A ; MB PSWL.4,C, copied to 217h.6 at 6037-6039 (P30 5609-561C). 217h.6 gates the alternator and fan block at 4CDE, blocks the O2 inhibit strap at 609C and gives specification code 04h/10h at 524E.

## 0x6100 Debug Mode: Torque Reduction Input Fitted (A/D Channel 5)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Low, carried from the P30 type

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 216h.5; with 6011 = 0 the flag is bit 7 of strap input 3BFh if 600B = 0, else 0. Carried from the table at 0x6016 of the P30 type, whose code this was read from (the tables were paired by code 8, order); the RAM addresses named are that ROM's.

Code: 5624 -&gt; 5634 MB 216h.5,C. 216h.5 (116h.5) gates: 104F sampling ADCR5H into 0BFh and the stepped cylinder-cut logic 107C-1156 (levels from tbl\_584d, patterns tbl\_65c6, feedback P4.6); 271E toggling output P0.6; 3D68/3D88 the two faults 9Bh.1 and 9Bh.0 (fault indexes 26 and 25). That this is a traction-control style torque request is inferred from the cut patterns, not shown; thresholds are FFh/00h in this ROM.

## 0x6101 Debug Mode: Unused Strap Substitute (No Effect)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte used only when 6011 is non-zero; copied to the scratch flag PSWL.4 and never used. Carried from the table at 0x6017 of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's.

Code: 563C -&gt; 5646 MB PSWL.4,C. PSWL.4 is read only at 566D, on the 6011 = 0 path (where it holds bit 6 of strap input 3BFh and becomes 227h.2); with 6011 non-zero 227h.2 comes from 6019 instead, and neither caller (24C4, 3947) reads PSWL.4 after the return.

## 0x6102 Debug Mode: Shift-Up Indicator Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 227h.3; with 6011 = 0 the flag is 216h.0 if 600C is non-zero, else 0. Carried from the table at 0x6018 of the P30 type, whose code this was read from (the tables were paired by code 10, order); the RAM addresses named are that ROM's.

Code: 564D -&gt; 565E MB 227h.3,C. 227h.3 is tested at 45C5 (clear = skip the whole P0.5 gear/speed routine that uses tbl\_69a8/tbl\_69be), 3EA8 (neutral-switch change holds gear detection, timer 2D2h), 4855 (neutral switch 211h.5 reported in status byte 39Dh) and 5FCB (skips the automatic's P0.5 code at 4468).

## 0x6103 Debug Mode: No A/T Lock-Up Control

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 227h.2; with 6011 = 0 the flag is bit 6 of strap input 3BFh. Carried from the table at 0x6019 of the P30 type, whose code this was read from (the tables were paired by code 6, order); the RAM addresses named are that ROM's.

Code: 5666 -&gt; 566F MB 227h.2,C. 227h.2 set skips, on automatics (216h.3), the 09Eh.3 branch to 31DB (26B8), the lock-up feedback check 99h.6 (3C8F) and the lock-up solenoid B routine and its fault 9Ch.7 (3CA9); CHECK.md lists the same gate.

## 0x6104 O2 Feedback Inhibit (Debug Mode) or Strap Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock). Test mode (60FBh non-zero): bit 7 goes straight to the O2 feedback inhibit flag 219h.4. Normal mode: non-zero enables the strap, 219h.4 = (input 3CEh below 9Ah), unless the ELD flag 217h.6 is set.

Code: Combines the P30 type's 601A and 600D. 608F-6099: r0 non-zero -&gt; LCB A,tbl\_6104 ; SLLB A ; MB 219h.4,C (P30 5677, 601A). 609B-60BA: r0 = 0 -&gt; JBS 217h.6 leaves 0 ; LCB A,tbl\_6104 ; JEQ leaves 0 ; else MOV DP,#3CEh ; CMPB [DP],#9Ah ; MB 219h.4,C (P30 5953-569A, where the enable is 600D or 600B and 600E; that code is NOPs here). What 219h.4 does was read in the P30 type only (O2 check skipped, closed loop not ready).

## 0x6105 Debug Mode: Serial Data Link Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium, carried from the P30 type

Values: option byte used only when 6011 is non-zero; FF (stock) sets flag 354h.1; with 6011 = 0 the flag is set when strap input 3C3h is 80h or more. Carried from the table at 0x601B of the P30 type, whose code this was read from (the tables were paired by code 10, order); the RAM addresses named are that ROM's.

Code: 56A2 -&gt; 56B5 MB [354h].1,C (strap path 56A9-56AF). 354h.1 is tested once, at 0209 in the serial receive interrupt: clear jumps to 0287, which only clears the receiver status bits and discards the byte. CPU\_CORE.md ties 3C3h to R50/J11.

## 0x6DE0 Idle Valve Fault Check Upper Current vs Battery

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: battery voltage, V)
- Units: V at the sense input (shown = stored x 5 / 65536)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: target current word (25Ah units), low byte first: FA00h and 4700h. Breakpoints: battery voltage (2 points, clamped; C2h and 3Eh). Carried from the table at 0x6B24 of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3C58..3C60: VCAL 3 with 0C3h; no fault if this limit is below target current 25Ah. With the lower table it bounds the window in which a stuck valve current raises 99h.3 (code 14) at 3C71; the emulator notes describe the same check.

## 0x6DE6 Idle Valve Fault Check Lower Current vs Battery

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: battery voltage, V)
- Units: V at the sense input (shown = stored x 5 / 65536)
- Confidence: High, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: target current word (25Ah units), low byte first: 5100h and 1900h. Breakpoints: battery voltage (2 points, clamped; E5h and 3Eh). Carried from the table at 0x6B2A of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3C62..3C6A: VCAL 3 with 0C3h; no fault if this limit is at or above target current 25Ah; otherwise, with timer 2BDh expired, 99h.3 (code 14) is set at 3C71.

## 0x6DEC Idle Valve Fault Fuel Cut RPM vs Throttle

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: low-cam rpm code above which fuel is cut; two-point curve (VCAL 2: throttle high 6Bh, code A9h, throttle low 2Bh, code 62h = 1531 rpm). Breakpoints: throttle position 0B9h. Carried from the table at 0x6B30 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's.

Code: 17D7-17E3 enter this path on fault flag 113h.5, pending flag 099h.3 (the idle valve fault, set at 3C71) or 0CDh &lt; 10h; 17ED uses the table only when throttle 0B9h &lt; 2Bh, 17F8 VCAL 2, 17FD compares with rpm 12Dh and 1846 sets the fuel cut flag 11Ch.5. Because the input is already below the low breakpoint the result is always the low value; the high point is never reached.

## 0x6E18 Serial Link RAM Address List

- Shape: grid, 16 x 8 words
- Units: as stored
- Confidence: High, carried from the P30 type

128 words, each the RAM address of one byte the diagnostic serial link can send (0400h: not available); entry n is at 0x6E18 + 2n (read at 0x0234 as tbl\_6e12 plus an offset). Values: Three parts. 6B56..6B5B: last 6 bytes (08 0A 0B 0C 0D 00) of the 20-byte low-cam knock failsafe table that starts at 6B48. 6B5C..6C5B: 128 little-endian words, each the RAM address of one byte the diagnostic serial link can send (0400h = not available); entry n is at 6B5C + 2n. 6C5C..6C67: 12 of the 13 timer reload bytes copied to RAM 1A9h..1B5h at start-up and on fault clear (read as tbl\_6ab3[DP] at 2511 and 262B, the 13th is 6C68).. Carried from the table at 0x6B56 of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: int\_serial\_rx 0211..0225: index = tx byte counter r5 (37Dh, 3 for the first data byte, 266E..2673) + request offset r3 (37Bh), doubled and added to 6B56, LC A,[DP] gives the address and LB A,[DP] the byte sent to STBUF (0228). First real entry is therefore 6B5C. Entries 20h.. are 320h..34Fh, the stored faults and freeze frame.

## 0x6F18 RAM Start-Up Values (1ADh to 1B8h)

- Shape: grid, 1 x 12 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Timer reload bytes copied to RAM 1ADh to 1B8h at start-up and when faults are cleared (0x2817, 0x2939, read as tbl\_6d6b plus the RAM address). The thirteenth byte copied, for 1B9h, is the first byte of the fault confirmation delays that follow. Values: Three parts. 6B56..6B5B: last 6 bytes (08 0A 0B 0C 0D 00) of the 20-byte low-cam knock failsafe table that starts at 6B48. 6B5C..6C5B: 128 little-endian words, each the RAM address of one byte the diagnostic serial link can send (0400h = not available); entry n is at 6B5C + 2n. 6C5C..6C67: 12 of the 13 timer reload bytes copied to RAM 1A9h..1B5h at start-up and on fault clear (read as tbl\_6ab3[DP] at 2511 and 262B, the 13th is 6C68).. Carried from the table at 0x6B56 of the P30 type, whose code this was read from (the tables were paired by code 12, order); the RAM addresses named are that ROM's. Values shown as stored.

Code: int\_serial\_rx 0211..0225: index = tx byte counter r5 (37Dh, 3 for the first data byte, 266E..2673) + request offset r3 (37Bh), doubled and added to 6B56, LC A,[DP] gives the address and LB A,[DP] the byte sent to STBUF (0228). First real entry is therefore 6B5C. Entries 20h.. are 320h..34Fh, the stored faults and freeze frame.

## 0x6F24 Fault Confirmation Delay per Fault Index

- Shape: 49 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 49 bytes, one per fault index (index 0 unused); countdown ticks a fault bit must persist before it is stored, FFh on unused indexes; the fault code table 6C99h follows. Carried from the table at 0x6C68 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 98%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 49D3: LCB A,tbl\_6c68[ACC] with ACC = fault index r7 (bit number in 98h..9Bh + 1, loop 49A5-49BF), stored to the debounce timer [DP] = 2C1h; when the timer runs out (49CA) the fault is taken at 4A39. Emulator notes (CPU\_CORE.md, CHECK.md) describe the same table.

## 0x6F55 Fault Code Numbers by Fault Index

- Shape: 49 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 49 bytes, one per internal fault index (r7): the Honda code number stored for that fault (03 MAP, 06 ECT, 07 TPS, 0Eh = 14 idle valve, 14h = 20 ELD ...), 00 = no code. Carried from the table at 0x6C99 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 92%); the RAM addresses named are that ROM's. Values shown as stored.

Code: LCB A,tbl\_6c99[ACC] with A = fault index r7 at 4A62 gives r6, the number passed to the fault store CAL 5341; 23B2 and 4A8A re-read it to verify r6 (BRK 43h on mismatch). Firmware plumbing, companion of 6C68h.

## 0x6F86 Data Link Identification Bytes

- Shape: 3 bytes
- Units: as stored
- Confidence: Low

Values: 3 fixed bytes (40 94 05) copied to the status block 3A4h..3A6h; 6 is added to the first byte when the option byte at 7BA5h is non-zero and bit 6 of [3CFh] is set. Values shown as stored.

Code: Same item as the P30 type's 6CCAh (hint confirmed). 7B36..7B42 and 5206..5213: MOV X1,#6F86h ; LCB A,[X1] ; (ADDB A,#6 on carry) ; DP = 3A4h ; STB A,[DP], then a loop LCB A,[X1] / MOVB [DP],A until X1 = 6F89h. What the bytes mean is not shown by the code.

## 0x6F89 EGR Valve Command vs RPM (Test Mode)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V of lift above closed (shown = stored x 5 / 256)
- Confidence: Medium, carried from the P30 type

The layout and the labels of the rows and columns are those found in the P30 type's code. Values: EGR lift command byte (stock all FFh); 6 pairs for VCAL 0. Breakpoints: engine speed (low-cam rpm code 12Dh). Carried from the table at 0x640B of the P30 type, whose code this was read from (the tables were paired by code 8); the RAM addresses named are that ROM's. Values shown as stored. Compared with the EGR lift sensor's reading above its closed position (top eight bits of 5 V).

Code: Inside the block gated by 116h.7 (option byte 6009, EGR system, off in stock) and 116h.3: when the serial tester command byte 39Bh is 32h, 210E-2113 look the table up with 12Dh and 21B7 stores the result as the EGR command 2F3h, which the lift control at 29C7-2A40 follows. The placeholder calls it data; it is a curve by engine speed.

## 0x6F95 Fault Recovery Counter Limits (Fault Bits 39-43)

- Shape: 5 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 5 count limits, one byte each, for debounce counters 1AFh..1B3h (same values as the debounce table 6C68h entries 27h..2Bh). Carried from the table at 0x6CCD of the P30 type, whose code this was read from (the tables were paired by code 6, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 36E8..3711: every 2 ticks of timer 2AEh each counter 1AFh..1B3h is incremented up to its limit and the pending fault index 0EAh (27h..2Bh) is released; the fault pass at 49EE..4A16 counts the same bytes down. Fault-system plumbing, not a tuning value.

## 0x6F9A Injection Done Flag Reset Mask by Crank Position

- Shape: 24 bytes
- Units: as stored
- Confidence: Medium, carried from the P30 type

Values: 24 AND-mask bytes, one per crank position count 0..23 (12Ah): FEh at counts 5 and 17 clears 120h.0, FDh at counts 11 and 23 clears 120h.1, FFh elsewhere. Carried from the table at 0x6CD2 of the P30 type, whose code this was read from (the tables were paired by code 8, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: Crank position interrupt 0503..050B: LB A,12Ah ; LCB A,tbl\_6cd2[X1] ; ANDB 120h,A. Bits 120h.0/.1 are set at 0621..0623 (SBR with cylinder index 134h AND 1) once an injection has been started and tested at 0550 (TBR) to skip a second one; that they mean 'injection done' is read from that use. Firmware sequencing, not a tuning value.

## 0x6FB2 Injection Phase by Crank Position Counter

- Shape: 30 bytes
- Units: as stored
- Confidence: High, carried from the P30 type

Values: 30 bytes: phase 0..11 within one crank revolution for crank position count 0..23 (index = 12Ah, plus 6 when cylinder index 134h is odd); value = (index + 7) mod 12. Carried from the table at 0x6CEA of the P30 type, whose code this was read from (the tables were paired by code 12, order, bytes 100%); the RAM addresses named are that ROM's. Values shown as stored.

Code: 0555..0564: LB A,12Ah ; +6 if 134h.0 ; LCB A,tbl\_6cea[X1] ; CMPB A,133h ; JGE 0569 starts the injector pulse (3AEh/3B6h pulse words, CAL 4ce5). 133h is the start position computed at 2050..206D and 5C59 from pulse width 3ACh divided by tooth period 12Eh and the end position (6/7 or tbl\_601c). Firmware sequencing.

## 0x6FD0 Injector Output Sequence Check Table

- Shape: grid, 1 x 16 words
- Units: as stored
- Confidence: Medium, carried from the P30 type

Values: 16 words indexed by the injector output image 1BFh (low nibble): low byte = expected rotating mask 1B6h, high byte = expected 1BEh; 0000h/FFFFh = no check. Only the first 32 bytes are table, the rest up to 6FFFh is FFh fill. Carried from the table at 0x6D12 of the P30 type, whose code this was read from (the tables were paired by code 10); the RAM addresses named are that ROM's. Values shown as stored.

Code: 3AE1..3B05: 1B6h, 1BEh, 1BFh and cylinder counter 134h are read with interrupts off, the word at 6D12h + 2 x 1BFh is compared with 1BEh:1B6h and on a mismatch 3B07..3B38 switch the outputs off (ORB P2, #0Fh) and rebuild the sequence. Cylinder-sequencing plumbing; that the P2 low nibble drives the injectors was not traced here.

## 0x7E02 Debug Mode: High-Cam Ignition Map Always (Flag 227h.5)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Used only in test mode (60FB not zero): its bit 7 becomes flag 227h.5 (0x7DF4 to 0x7DFF), which otherwise comes from a strap input. With the flag set the high-cam ignition map is used at all engine speeds and the low-cam rows are taken from the low-cam rpm code (0x0A32, 0x0B71). Off in the factory ROM. Among the instructions (0x7E02) in the ROM with number 304.

Back to [[P28 type tables|P28-type-tables]].
