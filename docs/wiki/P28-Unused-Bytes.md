# P28 type: Unused Bytes

The 4 items of the category "Unused Bytes" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6116` | [Unused Bytes 6116 to 611D](#0x6116-unused-bytes-6116-to-611d) | as stored | Filler |
| `0x6437` | [Unused Bytes 6437 to 643A](#0x6437-unused-bytes-6437-to-643a) | as stored | Filler |
| `0x6DD4` | [Unused Bytes 6DD4 to 6DD6](#0x6dd4-unused-bytes-6dd4-to-6dd6) | as stored | Filler |
| `0x6FF0` | [Unused Bytes 6FF0 to 6FFF](#0x6ff0-unused-bytes-6ff0-to-6fff) | as stored | Filler |

## 0x6116 Unused Bytes 6116 to 611D

- Shape: 8 bytes
- Units: as stored
- Confidence: Filler

Filler, all 00h: the layout found for the table at 0x6110 does not read these bytes.

## 0x6437 Unused Bytes 6437 to 643A

- Shape: 4 bytes
- Units: as stored
- Confidence: Filler

Filler, all FFh, after what the named item at 0x641C shows.

## 0x6DD4 Unused Bytes 6DD4 to 6DD6

- Shape: 3 bytes
- Units: as stored
- Confidence: Filler

Filler, all FFh: the layout found for the table at 0x6DCF does not read these bytes.

## 0x6FF0 Unused Bytes 6FF0 to 6FFF

- Shape: 16 bytes
- Units: as stored
- Confidence: Filler

Filler, all FFh: the layout found for the table at 0x6FD0 does not read these bytes.

Back to [[P28 type tables|P28-type-tables]].
