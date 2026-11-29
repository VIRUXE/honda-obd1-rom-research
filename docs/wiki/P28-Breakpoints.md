# P28 type: Breakpoints

The 5 items of the category "Breakpoints" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x7000` | [MAP kPa Breakpoints](#0x7000-map-kpa-breakpoints) | MAP kPa, byte x 0.36105 + 11.43 | Main map of the maps file |
| `0x700A` | [MAP kPa Breakpoints (Low Cam)](#0x700a-map-kpa-breakpoints-low-cam) | MAP kPa, byte x 0.36105 + 11.43 | Main map of the maps file |
| `0x7014` | [RPM Breakpoints (Low Cam)](#0x7014-rpm-breakpoints-low-cam) | as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000) | Main map of the maps file |
| `0x7028` | [RPM Breakpoints (High Cam)](#0x7028-rpm-breakpoints-high-cam) | RPM, byte x 35.2126 | Main map of the maps file |
| `0x703C` | [EGR Valve Lift Target Map RPM Breakpoints](#0x703c-egr-valve-lift-target-map-rpm-breakpoints) | as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000) | Main map of the maps file |

## 0x7000 MAP kPa Breakpoints

- Shape: 10 bytes, rising
- Units: MAP kPa, byte x 0.36105 + 11.43
- Confidence: Main map of the maps file

The 10 steps of the MAP kPa axis of the main maps.

## 0x700A MAP kPa Breakpoints (Low Cam)

- Shape: 10 bytes, rising
- Units: MAP kPa, byte x 0.36105 + 11.43
- Confidence: Main map of the maps file

The 10 steps of the MAP kPa axis of the main maps.

## 0x7014 RPM Breakpoints (Low Cam)

- Shape: 20 bytes, rising
- Units: as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000)
- Confidence: Main map of the maps file

The 20 steps of the RPM axis of the main maps.

## 0x7028 RPM Breakpoints (High Cam)

- Shape: 20 bytes, rising
- Units: RPM, byte x 35.2126
- Confidence: Main map of the maps file

The 20 steps of the RPM axis of the main maps.

## 0x703C EGR Valve Lift Target Map RPM Breakpoints

- Shape: 20 bytes, rising
- Units: as stored, low-cam rpm code (0 = 500 rpm, 64 = 1000, 128 = 2000, 192 = 4000)
- Confidence: Main map of the maps file

The 20 steps of the RPM axis of the main maps.

Back to [[P28 type tables|P28-type-tables]].
