# P30 type: Firmware and Options

The 32 items of the category "Firmware and Options" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x5EEE` | [Data Link Specification Bit (Automatic)](#0x5eee-data-link-specification-bit-automatic) | on / off | Hand-named, read from the code |
| `0x6000` | [Adjuster Input Option Bits](#0x6000-adjuster-input-option-bits) | as stored | Medium |
| `0x6007` | [Load Ignition Retard Enable (Moving, Above 1750 rpm)](#0x6007-load-ignition-retard-enable-moving-above-1750-rpm) | on / off | Medium |
| `0x6008` | [Part-Load Fuel Map Extended Region Enable](#0x6008-part-load-fuel-map-extended-region-enable) | on / off | Low |
| `0x600A` | [Brake-Switch Alternator Control and P1.6 Output Enable](#0x600a-brake-switch-alternator-control-and-p16-output-enable) | on / off | Medium |
| `0x600C` | [Shift-Up Indicator by Variant Strap Enable](#0x600c-shift-up-indicator-by-variant-strap-enable) | on / off | Medium |
| `0x600D` | [O2 Feedback Inhibit Strap Enable](#0x600d-o2-feedback-inhibit-strap-enable) | on / off | Medium |
| `0x600E` | [O2 Feedback Inhibit Strap Enable (Variant Strap Set)](#0x600e-o2-feedback-inhibit-strap-enable-variant-strap-set) | on / off | Medium |
| `0x600F` | [Ignore Gearbox Variant Strap (Use Alternate Strap Bit)](#0x600f-ignore-gearbox-variant-strap-use-alternate-strap-bit) | on / off | Medium |
| `0x6012` | [Debug Mode: Automatic Gearbox](#0x6012-debug-mode-automatic-gearbox) | on / off | High |
| `0x6014` | [Debug Mode: Calibration Set Select (O2/Idle Tables)](#0x6014-debug-mode-calibration-set-select-o2idle-tables) | on / off | Medium |
| `0x6015` | [Debug Mode: Electrical Load Detector Fitted](#0x6015-debug-mode-electrical-load-detector-fitted) | on / off | High |
| `0x6016` | [Debug Mode: Torque Reduction Input Fitted (A/D Channel 5)](#0x6016-debug-mode-torque-reduction-input-fitted-ad-channel-5) | on / off | Low |
| `0x6017` | [Debug Mode: Unused Strap Substitute (No Effect)](#0x6017-debug-mode-unused-strap-substitute-no-effect) | on / off | Medium |
| `0x6018` | [Debug Mode: Shift-Up Indicator Enable](#0x6018-debug-mode-shift-up-indicator-enable) | on / off | Medium |
| `0x6019` | [Debug Mode: No A/T Lock-Up Control](#0x6019-debug-mode-no-at-lock-up-control) | on / off | Medium |
| `0x601A` | [Debug Mode: O2 Feedback Inhibit](#0x601a-debug-mode-o2-feedback-inhibit) | on / off | Medium |
| `0x601B` | [Debug Mode: Serial Data Link Enable](#0x601b-debug-mode-serial-data-link-enable) | on / off | Medium |
| `0x640B` | [EGR Valve Command vs RPM (Test Mode)](#0x640b-egr-valve-command-vs-rpm-test-mode) | V of lift above closed (shown = stored x 5 / 256) | Medium |
| `0x6B24` | [Idle Valve Fault Check Upper Current vs Battery](#0x6b24-idle-valve-fault-check-upper-current-vs-battery) | V at the sense input (shown = stored x 5 / 65536) | High |
| `0x6B2A` | [Idle Valve Fault Check Lower Current vs Battery](#0x6b2a-idle-valve-fault-check-lower-current-vs-battery) | V at the sense input (shown = stored x 5 / 65536) | High |
| `0x6B30` | [Idle Valve Fault Fuel Cut RPM vs Throttle](#0x6b30-idle-valve-fault-fuel-cut-rpm-vs-throttle) | RPM (low-cam rpm code) | Medium |
| `0x6B5C` | [Serial Link RAM Address List](#0x6b5c-serial-link-ram-address-list) | as stored | High |
| `0x6C5C` | [RAM Start-Up Values (1A9h to 1B4h)](#0x6c5c-ram-start-up-values-1a9h-to-1b4h) | as stored | High |
| `0x6C68` | [Fault Confirmation Delay per Fault Index](#0x6c68-fault-confirmation-delay-per-fault-index) | as stored | High |
| `0x6C99` | [Fault Code Numbers by Fault Index](#0x6c99-fault-code-numbers-by-fault-index) | as stored | High |
| `0x6CCA` | [Data Link Identification Bytes](#0x6cca-data-link-identification-bytes) | as stored | Low |
| `0x6CCD` | [Fault Recovery Counter Limits (Fault Bits 39-43)](#0x6ccd-fault-recovery-counter-limits-fault-bits-39-43) | as stored | High |
| `0x6CD2` | [Injection Done Flag Reset Mask by Crank Position](#0x6cd2-injection-done-flag-reset-mask-by-crank-position) | as stored | Medium |
| `0x6CEA` | [Injection Phase by Crank Position Counter](#0x6cea-injection-phase-by-crank-position-counter) | as stored | High |
| `0x6D08` | [RPM Code Octave Crank Period Thresholds](#0x6d08-rpm-code-octave-crank-period-thresholds) | per column: 1000 rpm: RPM; 2000 rpm: RPM; 4000 rpm: RPM; 8000 rpm: RPM; End: as stored | High |
| `0x6D12` | [Injector Output Sequence Check Table](#0x6d12-injector-output-sequence-check-table) | as stored | Medium |

## 0x5EEE Data Link Specification Bit (Automatic)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

With the automatic gearbox (flag 216h.3), bit 7 of this byte goes into the specification byte 398h that the diagnostic serial link reports (0x5ED1 to 0x5EE0); it changes nothing else. Among the instructions (0x5EEE) in the ROM with number 230.

## 0x6000 Adjuster Input Option Bits

- Shape: 1 bytes
- Units: as stored
- Confidence: Medium

Values: one byte of flag bits (stock 00): bit 1 = use analog input 3C2h directly as trim 241h instead of the resistor-coded lookup in 638Bh; bit 0 = with option 6011h, take adjuster 137h from input 3CCh; bit 2 = trim 2F1h from input 3CBh; bit 3 = idle valve offset 282h from input 3CBh. Values shown as stored.

Code: 4071, 40BF and 40D2 load the byte and shift bits 1, 0, 2 and 3 into carry to pick the source of 150h/241h, 137h, 2F1h and 282h (282h is added to the idle valve command at 31A3). The listed first reference, 2996, is not a table read: MOV er0,#6000h is the filter coefficient (0.375) of the ELD average 0F6h.

In the emulator: With every byte raised by 2: spark +29.8° at stop in gear (automatic drive) and +29.8° at low battery (and in 38 more legs); dwell +5 % at cruise (second warm drive) and +3 % at full throttle (second warm drive) (and in 21 more legs).

## 0x6007 Load Ignition Retard Enable (Moving, Above 1750 rpm)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, FF = on (stock), 00 = off; sets flag 227h.7.

Code: 5591: SLLB A, MB 227h.7,C. Only test at 0BF7: when clear the ignition term 238h is forced to 0; when set, with rpm code 236h above 70h/78h, intake temperature byte below B5h, road speed flag 21Ah.3 set and no 213h.1/21Dh.5/21Ah.4, 238h ramps to the MAP lookup of tbl\_6a34 scaled by 254h (tbl\_6a28 by coolant). 238h is summed at 0ED5 into the group that is negated at 5CF3, so it is a retard.

In the emulator: With the switch the other way: idle valve duty +4.5 points at cold lift off (cold drive).

## 0x6008 Part-Load Fuel Map Extended Region Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Low

Values: option byte, FF = on (stock), 00 = off; sets flag 216h.1 (copied to 116h.1).

Code: 5599: SLLB A, MB 216h.1,C. Tests at 15D4, 1627, 16B5, all in the routine that reads the 20 x 10 maps tbl\_744c/tbl\_7514: when set, the MAP threshold from tbl\_6122 is lowered by 40h (or tbl\_6136 is used) and a delayed flag 11Eh.3 (timers 185h-187h) lets the map value be used in that extra region; when clear the factor is the neutral 40h there. The purpose of those maps is not established, so the name is by mechanism only.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x600A Brake-Switch Alternator Control and P1.6 Output Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock), non-zero = on; sets flag 227h.1.

Code: 55AE: SLLB A, MB 227h.1,C. Tests: 43F3 (alternator output P0.2 logic: when set, brake switch 211h.4 reloads timer 2C7h and the 4401-443B path can run; when clear it goes straight to 4440), 44D0 (when clear P1.6 is held at 1 and timer 2B1h cleared), 5E77 (idle target selection uses 226h.4 instead of 22Ah.3).

In the emulator: With the switch the other way: idle valve duty +0.8 points at idle ac.

## 0x600C Shift-Up Indicator by Variant Strap Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); non-zero makes 227h.3 follow variant flag 216h.0 and halves the scale of two data-block bytes.

Code: 5655: with 6011 = 0, JEQ leaves 227h.3 = 0, otherwise MB C,216h.0 -&gt; 227h.3 (565E; uses of 227h.3 as for 6018). 57DA: the byte is also kept in r0 and at 57E6/57F4 decides whether the words 25Ch and 30Ch are shifted once more (when 0) before their high byte goes to 399h/39Ah.

In the emulator: With the switch the other way: output interlock high 0 to 100 % of the time at tip in and 0 to 100 % of the time at tepid idle (cold drive) (and in 36 more legs).

## 0x600D O2 Feedback Inhibit Strap Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock), non-zero = on.

Code: 5957 (from 567E, only when 6011 = 0 and ELD flag 217h.6 is clear): non-zero makes 219h.4 = (ELD input 3C6h &lt; 9Ah) at 5694-569A. 219h.4 is tested at 19C8 (skips the O2 sensor check, same exit as O2 option 119h.1 clear) and 4183 (clears the closed-loop ready flag 219h.0). Also 48E6: non-zero sets specification code 397h = 20h.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x600E O2 Feedback Inhibit Strap Enable (Variant Strap Set)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock), non-zero = on.

Code: 568B: used when 600D = 0 and 600B is non-zero: non-zero and 216h.0 set makes 219h.4 = (3C6h &lt; 9Ah), the same strap read as 600D (5694). 48F2/4908: with 600B it also selects the specification code in 397h (20h when 216h.0 is set, 02h when clear, instead of 01h/08h/10h/04h).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x600F Ignore Gearbox Variant Strap (Use Alternate Strap Bit)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte, 00 = off (stock); non-zero (with 6011 = 0) replaces the strap bytes read from 3BFh/3C7h by fixed values.

Code: 76D1: non-zero puts bit 6 of 3BFh into 227h.5 and forces r1 = 80h (so 217h.6 = 0, 216h.5 = 1 if 600B = 0, 227h.2 = 0); 76E6: non-zero keeps only bit 7 of 3C7h (automatic flag 216h.3) and forces bit 6 = 1, so 216h.0 and 216h.2 are 0. 76BD: non-zero also clears the 3BFh bit-6 flag reported in the option byte 398h. 227h.5 selects the rpm index of the high-cam ignition lookup (76A4).

In the emulator: With the switch the other way: injector time +1 % at idle brake (second warm drive) and -1 % at coast 2 (second warm drive); spark +3.4° at idle in gear (automatic drive) and +1.9° at stop in gear (automatic drive) (and in 7 more legs); idle valve duty +3.8 points at idle in gear (automatic drive) and +2.4 points at stop in gear (automatic drive) (and in 23 more legs); 2 more kinds of output changed.

## 0x6012 Debug Mode: Automatic Gearbox

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte used only when 6011 is non-zero; bit 7 becomes flag 216h.3 (automatic gearbox); with 6011 = 0 the flag is bit 7 of the gearbox strap input.

Code: 0x55C5 to 0x55D0: LB A, r2 (the strap sample); when r0 (byte 6011) is not zero, LCB A, tbl\_6012; SLLB A; MB 216h.3, C

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x6014 Debug Mode: Calibration Set Select (O2/Idle Tables)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when 6011 is non-zero; FF (stock) sets flag 216h.0, 00 clears it; with 6011 = 0 the flag is the inverted bit 6 of strap input 3C7h.

Code: 55F4 -&gt; 5601 MB 216h.0,C. 216h.0 (116h.0) is tested at 19A9 (O2 switch threshold 1Fh or baro-dependent 21h/1Fh), 1B9A (offset into the closed-loop table at 60EA), 1BE2 (640h or 6E0h period limit), 4125 (idle table tbl\_63a3/63d3 or +18h), 46DB-4739 (shift-up table offset), 48F8-4913 (specification code), 565B (copied to 227h.3 when 600C is set), 5691.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x6015 Debug Mode: Electrical Load Detector Fitted

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: High

Values: option byte used only when 6011 is non-zero; FF (stock) sets flag 217h.6; with 6011 = 0 the flag is 216h.2 if 600B = 0, else the inverted bit 7 of strap input 3BFh.

Code: 5609 -&gt; 561C MB 217h.6,C (strap path 5EE4/5615). 217h.6 gates the ELD fault check (3CE5, code 20, value to 0C4h), the ELD-based idle tables (2C0F, 2C77-2CA9), the 0C4h compare at 178E, alternator control at 439A (clear = P0.2 never driven) and 5733, 5A49, 5E48, 77D2; set, it also blocks the O2 inhibit strap (5954).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x6016 Debug Mode: Torque Reduction Input Fitted (A/D Channel 5)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Low

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 216h.5; with 6011 = 0 the flag is bit 7 of strap input 3BFh if 600B = 0, else 0.

Code: 5624 -&gt; 5634 MB 216h.5,C. 216h.5 (116h.5) gates: 104F sampling ADCR5H into 0BFh and the stepped cylinder-cut logic 107C-1156 (levels from tbl\_584d, patterns tbl\_65c6, feedback P4.6); 271E toggling output P0.6; 3D68/3D88 the two faults 9Bh.1 and 9Bh.0 (fault indexes 26 and 25). That this is a traction-control style torque request is inferred from the cut patterns, not shown; thresholds are FFh/00h in this ROM.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x6017 Debug Mode: Unused Strap Substitute (No Effect)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when 6011 is non-zero; copied to the scratch flag PSWL.4 and never used.

Code: 563C -&gt; 5646 MB PSWL.4,C. PSWL.4 is read only at 566D, on the 6011 = 0 path (where it holds bit 6 of strap input 3BFh and becomes 227h.2); with 6011 non-zero 227h.2 comes from 6019 instead, and neither caller (24C4, 3947) reads PSWL.4 after the return.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x6018 Debug Mode: Shift-Up Indicator Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 227h.3; with 6011 = 0 the flag is 216h.0 if 600C is non-zero, else 0.

Code: 564D -&gt; 565E MB 227h.3,C. 227h.3 is tested at 45C5 (clear = skip the whole P0.5 gear/speed routine that uses tbl\_69a8/tbl\_69be), 3EA8 (neutral-switch change holds gear detection, timer 2D2h), 4855 (neutral switch 211h.5 reported in status byte 39Dh) and 5FCB (skips the automatic's P0.5 code at 4468).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x6019 Debug Mode: No A/T Lock-Up Control

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 227h.2; with 6011 = 0 the flag is bit 6 of strap input 3BFh.

Code: 5666 -&gt; 566F MB 227h.2,C. 227h.2 set skips, on automatics (216h.3), the 09Eh.3 branch to 31DB (26B8), the lock-up feedback check 99h.6 (3C8F) and the lock-up solenoid B routine and its fault 9Ch.7 (3CA9); CHECK.md lists the same gate.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x601A Debug Mode: O2 Feedback Inhibit

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when 6011 is non-zero; 00 (stock) clears flag 219h.4; with 6011 = 0 the flag comes from the ELD-pin strap under 600D/600E.

Code: 5677 -&gt; 569A MB 219h.4,C. 219h.4 is tested at 19C8 (119h.4: O2 sensor check skipped, exit 1A34 shared with O2 option 119h.1 clear) and 4183 (closed-loop ready flag 219h.0 cleared, 223h.3 set, as at 4174 for no O2 sensor).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x601B Debug Mode: Serial Data Link Enable

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Medium

Values: option byte used only when 6011 is non-zero; FF (stock) sets flag 354h.1; with 6011 = 0 the flag is set when strap input 3C3h is 80h or more.

Code: 56A2 -&gt; 56B5 MB [354h].1,C (strap path 56A9-56AF). 354h.1 is tested once, at 0209 in the serial receive interrupt: clear jumps to 0287, which only clears the receiver status bits and discards the byte. CPU\_CORE.md ties 3C3h to R50/J11.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in test mode.

## 0x640B EGR Valve Command vs RPM (Test Mode)

- Shape: curve, 6 points of breakpoint byte + byte (breakpoints: low-cam rpm code, RPM)
- Units: V of lift above closed (shown = stored x 5 / 256)
- Confidence: Medium

Values: EGR lift command byte (stock all FFh); 6 pairs for VCAL 0. Breakpoints: engine speed (low-cam rpm code 12Dh). Values shown as stored. Compared with the EGR lift sensor's reading above its closed position (top eight bits of 5 V).

Code: Inside the block gated by 116h.7 (option byte 6009, EGR system, off in stock) and 116h.3: when the serial tester command byte 39Bh is 32h, 210E-2113 look the table up with 12Dh and 21B7 stores the result as the EGR command 2F3h, which the lift control at 29C7-2A40 follows. The placeholder calls it data; it is a curve by engine speed.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6B24 Idle Valve Fault Check Upper Current vs Battery

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: battery voltage, V)
- Units: V at the sense input (shown = stored x 5 / 65536)
- Confidence: High

Values: target current word (25Ah units), low byte first: FA00h and 4700h. Breakpoints: battery voltage (2 points, clamped; C2h and 3Eh). Values shown as stored.

Code: 3C58..3C60: VCAL 3 with 0C3h; no fault if this limit is below target current 25Ah. With the lower table it bounds the window in which a stuck valve current raises 99h.3 (code 14) at 3C71; the emulator notes describe the same check.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6B2A Idle Valve Fault Check Lower Current vs Battery

- Shape: curve, 2 points of breakpoint byte + word (breakpoints: battery voltage, V)
- Units: V at the sense input (shown = stored x 5 / 65536)
- Confidence: High

Values: target current word (25Ah units), low byte first: 5100h and 1900h. Breakpoints: battery voltage (2 points, clamped; E5h and 3Eh). Values shown as stored.

Code: 3C62..3C6A: VCAL 3 with 0C3h; no fault if this limit is at or above target current 25Ah; otherwise, with timer 2BDh expired, 99h.3 (code 14) is set at 3C71.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6B30 Idle Valve Fault Fuel Cut RPM vs Throttle

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: throttle position, V)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: low-cam rpm code above which fuel is cut; two-point curve (VCAL 2: throttle high 6Bh, code A9h, throttle low 2Bh, code 62h = 1531 rpm). Breakpoints: throttle position 0B9h.

Code: 17D7-17E3 enter this path on fault flag 113h.5, pending flag 099h.3 (the idle valve fault, set at 3C71) or 0CDh &lt; 10h; 17ED uses the table only when throttle 0B9h &lt; 2Bh, 17F8 VCAL 2, 17FD compares with rpm 12Dh and 1846 sets the fuel cut flag 11Ch.5. Because the input is already below the low breakpoint the result is always the low value; the high point is never reached.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only in the cold drive.

## 0x6B5C Serial Link RAM Address List

- Shape: grid, 16 x 8 words
- Units: as stored
- Confidence: High

128 words, each the RAM address of one byte the diagnostic serial link can send (0400h: not available); entry n is at 0x6B5C + 2n (read at 0x021E as tbl\_6b56 plus an offset). Values: Three parts. 6B56..6B5B: last 6 bytes (08 0A 0B 0C 0D 00) of the 20-byte low-cam knock failsafe table that starts at 6B48. 6B5C..6C5B: 128 little-endian words, each the RAM address of one byte the diagnostic serial link can send (0400h = not available); entry n is at 6B5C + 2n. 6C5C..6C67: 12 of the 13 timer reload bytes copied to RAM 1A9h..1B5h at start-up and on fault clear (read as tbl\_6ab3[DP] at 2511 and 262B, the 13th is 6C68).. Values shown as stored.

Code: int\_serial\_rx 0211..0225: index = tx byte counter r5 (37Dh, 3 for the first data byte, 266E..2673) + request offset r3 (37Bh), doubled and added to 6B56, LC A,[DP] gives the address and LB A,[DP] the byte sent to STBUF (0228). First real entry is therefore 6B5C. Entries 20h.. are 320h..34Fh, the stored faults and freeze frame.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6C5C RAM Start-Up Values (1A9h to 1B4h)

- Shape: grid, 1 x 12 bytes
- Units: as stored
- Confidence: High

Timer reload bytes copied to RAM 1A9h to 1B4h at start-up and when faults are cleared (0x2511, 0x262B, read as tbl\_6ab3 plus the RAM address). The thirteenth byte copied, for 1B5h, is the first byte of the fault confirmation delays that follow. Values: Three parts. 6B56..6B5B: last 6 bytes (08 0A 0B 0C 0D 00) of the 20-byte low-cam knock failsafe table that starts at 6B48. 6B5C..6C5B: 128 little-endian words, each the RAM address of one byte the diagnostic serial link can send (0400h = not available); entry n is at 6B5C + 2n. 6C5C..6C67: 12 of the 13 timer reload bytes copied to RAM 1A9h..1B5h at start-up and on fault clear (read as tbl\_6ab3[DP] at 2511 and 262B, the 13th is 6C68).. Values shown as stored.

Code: int\_serial\_rx 0211..0225: index = tx byte counter r5 (37Dh, 3 for the first data byte, 266E..2673) + request offset r3 (37Bh), doubled and added to 6B56, LC A,[DP] gives the address and LB A,[DP] the byte sent to STBUF (0228). First real entry is therefore 6B5C. Entries 20h.. are 320h..34Fh, the stored faults and freeze frame.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6C68 Fault Confirmation Delay per Fault Index

- Shape: 49 bytes
- Units: as stored
- Confidence: High

Values: 49 bytes, one per fault index (index 0 unused); countdown ticks a fault bit must persist before it is stored, FFh on unused indexes; the fault code table 6C99h follows. Values shown as stored.

Code: 49D3: LCB A,tbl\_6c68[ACC] with ACC = fault index r7 (bit number in 98h..9Bh + 1, loop 49A5-49BF), stored to the debounce timer [DP] = 2C1h; when the timer runs out (49CA) the fault is taken at 4A39. Emulator notes (CPU\_CORE.md, CHECK.md) describe the same table.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6C99 Fault Code Numbers by Fault Index

- Shape: 49 bytes
- Units: as stored
- Confidence: High

Values: 49 bytes, one per internal fault index (r7): the Honda code number stored for that fault (03 MAP, 06 ECT, 07 TPS, 0Eh = 14 idle valve, 14h = 20 ELD ...), 00 = no code. Values shown as stored.

Code: LCB A,tbl\_6c99[ACC] with A = fault index r7 at 4A62 gives r6, the number passed to the fault store CAL 5341; 23B2 and 4A8A re-read it to verify r6 (BRK 43h on mismatch). Firmware plumbing, companion of 6C68h.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code read this table only without an electrical load detector.

## 0x6CCA Data Link Identification Bytes

- Shape: 3 bytes
- Units: as stored
- Confidence: Low

Values: 3 fixed bytes (20 92 05) copied to the status block 394h..396h. Values shown as stored.

Code: 48CD-48DD: loop LCB A,[X1] / MOVB [DP],A from 6CCA to 6CCC into 394h-396h, the start of the block 394h-3A9h that the same routine fills with a specification code (397h), option flags (398h) and live values. What the three bytes mean (date or part code) is not shown by the code.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6CCD Fault Recovery Counter Limits (Fault Bits 39-43)

- Shape: 5 bytes
- Units: as stored
- Confidence: High

Values: 5 count limits, one byte each, for debounce counters 1AFh..1B3h (same values as the debounce table 6C68h entries 27h..2Bh). Values shown as stored.

Code: 36E8..3711: every 2 ticks of timer 2AEh each counter 1AFh..1B3h is incremented up to its limit and the pending fault index 0EAh (27h..2Bh) is released; the fault pass at 49EE..4A16 counts the same bytes down. Fault-system plumbing, not a tuning value.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6CD2 Injection Done Flag Reset Mask by Crank Position

- Shape: 24 bytes
- Units: as stored
- Confidence: Medium

Values: 24 AND-mask bytes, one per crank position count 0..23 (12Ah): FEh at counts 5 and 17 clears 120h.0, FDh at counts 11 and 23 clears 120h.1, FFh elsewhere. Values shown as stored.

Code: Crank position interrupt 0503..050B: LB A,12Ah ; LCB A,tbl\_6cd2[X1] ; ANDB 120h,A. Bits 120h.0/.1 are set at 0621..0623 (SBR with cylinder index 134h AND 1) once an injection has been started and tested at 0550 (TBR) to skip a second one; that they mean 'injection done' is read from that use. Firmware sequencing, not a tuning value.

In the emulator: With every byte raised by 2: injector time +2305 % at cold lift off (cold drive) and +2281 % at tepid idle (cold drive) (and in 42 more legs); fuel cut - became stop 2600 rpm at tip in and - became stop 1000 rpm at tepid idle (cold drive) (and in 42 more legs); number of injections 174 to 0 at tip in and 200 to 0 at tepid idle (cold drive) (and in 41 more legs).

## 0x6CEA Injection Phase by Crank Position Counter

- Shape: 30 bytes
- Units: as stored
- Confidence: High

Values: 30 bytes: phase 0..11 within one crank revolution for crank position count 0..23 (index = 12Ah, plus 6 when cylinder index 134h is odd); value = (index + 7) mod 12. Values shown as stored.

Code: 0555..0564: LB A,12Ah ; +6 if 134h.0 ; LCB A,tbl\_6cea[X1] ; CMPB A,133h ; JGE 0569 starts the injector pulse (3AEh/3B6h pulse words, CAL 4ce5). 133h is the start position computed at 2050..206D and 5C59 from pulse width 3ACh divided by tooth period 12Eh and the end position (6/7 or tbl\_601c). Firmware sequencing.

In the emulator: With every byte raised by 2: fuel cut stop 4872 resume 905 became stop 4872 rpm at coast 2 (second warm drive) and stop 3880 resume 2519 became stop 3798 resume 2523 rpm at cold lift off (cold drive).

## 0x6D08 RPM Code Octave Crank Period Thresholds

- Shape: grid, 1 x 5 words
- Units: per column: 1000 rpm: RPM; 2000 rpm: RPM; 4000 rpm: RPM; 8000 rpm: RPM; End: as stored
- Confidence: High

Values: 5 little-endian crank period words, rpm = 1875000 / value: 0753h (1000 rpm), 03A9h (2000), 01D4h (4000), 00EAh (8000), 0000h terminator. Values shown as stored. Shown as engine speed (rpm = 1875000 / word); the last word is the 0000h end mark.

Code: 07B5..07C8: the crank period 0ACh (er2) is compared with each word in turn (LC A,[DP] ; CMP er2,A); each step halves the divisor (SRL er0 / ROR X1) and adds 40h to the code in er3, giving the low-cam rpm code stored in 12Dh/236h at 07F8..07FA. Agrees with the README encoding table.

In the emulator: With its values raised by a quarter: injector time +3 % at idle again (second warm drive) and +3 % at lift off (automatic drive) (and in 3 more legs); spark +2.5° at idle neutral 2 (automatic drive) and +2.3° at idle brake (second warm drive) (and in 10 more legs); idle valve duty +4.4 points at cold lift off (cold drive) and +0.8 points at coast 2 (second warm drive) (and in 3 more legs); 2 more kinds of output changed.

## 0x6D12 Injector Output Sequence Check Table

- Shape: grid, 1 x 16 words
- Units: as stored
- Confidence: Medium

Values: 16 words indexed by the injector output image 1BFh (low nibble): low byte = expected rotating mask 1B6h, high byte = expected 1BEh; 0000h/FFFFh = no check. Only the first 32 bytes are table, the rest up to 6FFFh is FFh fill. Values shown as stored.

Code: 3AE1..3B05: 1B6h, 1BEh, 1BFh and cylinder counter 134h are read with interrupts off, the word at 6D12h + 2 x 1BFh is compared with 1BEh:1B6h and on a mismatch 3B07..3B38 switch the outputs off (ORB P2, #0Fh) and rebuild the sequence. Cylinder-sequencing plumbing; that the P2 low nibble drives the injectors was not traced here.

In the emulator: With its values raised by a quarter: injector time -92 % at coast 2 (second warm drive) and -60 % at cranking (cold drive) (and in 39 more legs).

Back to [[P30 type tables|P30-type-tables]].
