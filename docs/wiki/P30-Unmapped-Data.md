# P30 type: Unmapped Data

The 1 items of the category "Unmapped Data" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6A08` | [Ignition Dwell Battery Voltage Factor: Bytes 6A08 to 6A19](#0x6a08-ignition-dwell-battery-voltage-factor-bytes-6a08-to-6a19) | as stored | Leftover bytes of a named table |

## 0x6A08 Ignition Dwell Battery Voltage Factor: Bytes 6A08 to 6A19

- Shape: 18 bytes
- Units: as stored
- Confidence: Leftover bytes of a named table

The part of this table that its layout does not account for, as stored.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

Back to [[P30 type tables|P30-type-tables]].
