# P30 type: Unused Bytes

The 5 items of the category "Unused Bytes" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6102` | [Unused Bytes 6102 to 6121](#0x6102-unused-bytes-6102-to-6121) | as stored | Filler |
| `0x6556` | [Unused Bytes 6556 to 656D](#0x6556-unused-bytes-6556-to-656d) | as stored | Filler |
| `0x6B18` | [Unused Bytes 6B18 to 6B1A](#0x6b18-unused-bytes-6b18-to-6b1a) | as stored | Filler |
| `0x6D32` | [Unused Bytes 6D32 to 6FF1](#0x6d32-unused-bytes-6d32-to-6ff1) | as stored | Filler |
| `0x6FF2` | [Unused Bytes 6FF2 to 6FFF](#0x6ff2-unused-bytes-6ff2-to-6fff) | as stored | Filler |

## 0x6102 Unused Bytes 6102 to 6121

- Shape: 32 bytes
- Units: as stored
- Confidence: Filler

Filler, all 00h: the layout found for the table at 0x60EA does not read these bytes.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6556 Unused Bytes 6556 to 656D

- Shape: 24 bytes
- Units: as stored
- Confidence: Filler

Filler, all 00h: the layout found for the table at 0x6548 does not read these bytes.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6B18 Unused Bytes 6B18 to 6B1A

- Shape: 3 bytes
- Units: as stored
- Confidence: Filler

Filler, all FFh: the layout found for the table at 0x6B13 does not read these bytes.

## 0x6D32 Unused Bytes 6D32 to 6FF1

- Shape: 704 bytes
- Units: as stored
- Confidence: Filler

Filler, all FFh: the layout found for the table at 0x6D12 does not read these bytes.

## 0x6FF2 Unused Bytes 6FF2 to 6FFF

- Shape: 14 bytes
- Units: as stored
- Confidence: Filler

Filler, all FFh: the layout found for the table at 0x6D12 does not read these bytes.

Back to [[P30 type tables|P30-type-tables]].
