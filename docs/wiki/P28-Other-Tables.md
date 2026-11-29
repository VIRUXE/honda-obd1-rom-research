# P28 type: Other Tables

The 2 items of the category "Other Tables" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x68F5` | [High Engine Speed Flag Clear Speed vs Coolant Temperature](#0x68f5-high-engine-speed-flag-clear-speed-vs-coolant-temperature) | RPM (low-cam rpm code) | Medium, carried from the P30 type |
| `0x6903` | [High Engine Speed Flag Set Speed vs Coolant Temperature](#0x6903-high-engine-speed-flag-set-speed-vs-coolant-temperature) | RPM (low-cam rpm code) | Medium, carried from the P30 type |

## 0x68F5 High Engine Speed Flag Clear Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: pairs (temperature byte, low-cam rpm code): speed below which flag 21Ah.2 is cleared. Breakpoints: coolant temperature. Carried from the table at 0x670F of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 59CA/2BE0: VCAL 0 with 0C1h, low byte of 292h; 08F9..0903 uses it as the threshold while 21Ah.2 is set. 21Ah.2 gates the MAP handling at 094F and the deceleration valve opening at 2E78; 30DB also compares 236h with it to pick a decay table. Used when 21Ah.0 is set; 672Bh replaces it otherwise (59C5).

## 0x6903 High Engine Speed Flag Set Speed vs Coolant Temperature

- Shape: curve, 7 points of breakpoint byte + byte (breakpoints: temperature byte, °C)
- Units: RPM (low-cam rpm code)
- Confidence: Medium, carried from the P30 type

Values: pairs (temperature byte, low-cam rpm code): speed above which flag 21Ah.2 is set. Breakpoints: coolant temperature. Carried from the table at 0x671D of the P30 type, whose code this was read from (the tables were paired by order, bytes 100%); the RAM addresses named are that ROM's.

Code: 2BE4 adds 0Eh to the table pointer (670Fh + 0Eh), VCAL 0 with 0C1h at 2BEA, stored as the high byte 293h at 2BEE; 08FC..0903 uses it as the threshold while 21Ah.2 is clear. The placeholder 'part 2' is this second curve.

Back to [[P28 type tables|P28-type-tables]].
