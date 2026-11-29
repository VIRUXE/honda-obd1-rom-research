# P30 type: Other Tables

The 2 items of the category "Other Tables" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x670F` | [High Engine Speed Flag Clear Speed vs Coolant Temperature](#0x670f-high-engine-speed-flag-clear-speed-vs-coolant-temperature) | RPM (low-cam rpm code) | Medium |
| `0x671D` | [High Engine Speed Flag Set Speed vs Coolant Temperature](#0x671d-high-engine-speed-flag-set-speed-vs-coolant-temperature) | RPM (low-cam rpm code) | Medium |

## 0x670F High Engine Speed Flag Clear Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: pairs (temperature byte, low-cam rpm code): speed below which flag 21Ah.2 is cleared. Breakpoints: coolant temperature.

Code: 59CA/2BE0: VCAL 0 with 0C1h, low byte of 292h; 08F9..0903 uses it as the threshold while 21Ah.2 is set. 21Ah.2 gates the MAP handling at 094F and the deceleration valve opening at 2E78; 30DB also compares 236h with it to pick a decay table. Used when 21Ah.0 is set; 672Bh replaces it otherwise (59C5).

In the emulator: With its values raised by a quarter: injector time -3 % at idle again; idle valve duty -0.6 points at stop in gear (automatic drive) and -0.6 points at idle brake (second warm drive) (and in 4 more legs).

## 0x671D High Engine Speed Flag Set Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: pairs (temperature byte, low-cam rpm code): speed above which flag 21Ah.2 is set. Breakpoints: coolant temperature.

Code: 2BE4 adds 0Eh to the table pointer (670Fh + 0Eh), VCAL 0 with 0C1h at 2BEA, stored as the high byte 293h at 2BEE; 08FC..0903 uses it as the threshold while 21Ah.2 is clear. The placeholder 'part 2' is this second curve.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

Back to [[P30 type tables|P30-type-tables]].
