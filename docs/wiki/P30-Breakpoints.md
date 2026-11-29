# P30 type: Breakpoints

The 3 items of the category "Breakpoints" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x7000` | [MAP kPa Breakpoints](#0x7000-map-kpa-breakpoints) | MAP kPa, byte x 0.36105 + 11.43 | Main map of the maps file |
| `0x700A` | [RPM Breakpoints (Low Cam)](#0x700a-rpm-breakpoints-low-cam) | as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000) | Main map of the maps file |
| `0x701E` | [RPM Breakpoints (High Cam)](#0x701e-rpm-breakpoints-high-cam) | RPM, byte x 35.2126 | Main map of the maps file |

## 0x7000 MAP kPa Breakpoints

- Shape: 10 bytes, rising
- Units: MAP kPa, byte x 0.36105 + 11.43
- Confidence: Main map of the maps file

The 10 steps of the MAP kPa axis of the main maps.

## 0x700A RPM Breakpoints (Low Cam)

- Shape: 20 bytes, rising
- Units: as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000)
- Confidence: Main map of the maps file

The 20 steps of the RPM axis of the main maps.

## 0x701E RPM Breakpoints (High Cam)

- Shape: 20 bytes, rising
- Units: RPM, byte x 35.2126
- Confidence: Main map of the maps file

The 20 steps of the RPM axis of the main maps.

Back to [[P30 type tables|P30-type-tables]].
