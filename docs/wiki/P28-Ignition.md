# P28 type: Ignition

The 4 items of the category "Ignition" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x72E4` | [Ignition Map (Low Cam)](#0x72e4-ignition-map-low-cam) | ° BTDC (shown = cell x 0.25 - 6) | Main map of the maps file |
| `0x73AC` | [Ignition Map (High Cam)](#0x73ac-ignition-map-high-cam) | ° BTDC (shown = cell x 0.25 - 6) | Main map of the maps file |
| `0x7474` | [Ignition Map (Low Cam, EGR On)](#0x7474-ignition-map-low-cam-egr-on) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |
| `0x74E2` | [Ignition Map (High Cam, EGR On)](#0x74e2-ignition-map-high-cam-egr-on) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |

## 0x72E4 Ignition Map (Low Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x7014; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Main map of the maps file

When the spark fires at each engine speed (rows) and engine load (columns) while VTEC is off, in degrees before the piston reaches the top. A bigger number means an earlier spark.

## 0x73AC Ignition Map (High Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x7028; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Main map of the maps file

When the spark fires at each engine speed (rows) and engine load (columns) while VTEC is on, in degrees before the piston reaches the top. A bigger number means an earlier spark.

## 0x7474 Ignition Map (Low Cam, EGR On)

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x7014; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Eleven rows the ROM uses in place of the first rows of the low-cam ignition map while exhaust gas recirculation is flowing. In the factory ROM EGR is switched off.

## 0x74E2 Ignition Map (High Cam, EGR On)

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x7028; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Eleven rows the ROM uses in place of the first rows of the high-cam ignition map while exhaust gas recirculation is flowing. In the factory ROM EGR is switched off.

Back to [[P28 type tables|P28-type-tables]].
