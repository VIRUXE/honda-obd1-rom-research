# P30 type: Ignition

The 3 items of the category "Ignition" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x724E` | [Ignition Map (Low Cam)](#0x724e-ignition-map-low-cam) | ° BTDC (shown = cell x 0.25 - 6) | Main map of the maps file |
| `0x7316` | [Ignition Map (High Cam)](#0x7316-ignition-map-high-cam) | ° BTDC (shown = cell x 0.25 - 6) | Main map of the maps file |
| `0x73DE` | [Ignition Map (Low Cam, EGR On)](#0x73de-ignition-map-low-cam-egr-on) | ° BTDC (shown = cell x 0.25 - 6) | Hand-named, read from the code |

## 0x724E Ignition Map (Low Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x700A; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Main map of the maps file

When the spark fires at each engine speed (rows) and engine load (columns) while VTEC is off, in degrees before the piston reaches the top. A bigger number means an earlier spark.

In the emulator: With its values raised by a quarter: spark +11.1° at cruise 100 (automatic drive) and +9.9° at cruise rich (and in 38 more legs); dwell +2 % at cold tip in (cold drive) and +2 % at cold idle (cold drive) (and in 1 more leg); idle valve duty +4.5 points at cold lift off (cold drive).

## 0x7316 Ignition Map (High Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x701E; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Main map of the maps file

When the spark fires at each engine speed (rows) and engine load (columns) while VTEC is on, in degrees before the piston reaches the top. A bigger number means an earlier spark.

In the emulator: With its values raised by a quarter: spark +5.0° at full throttle (second warm drive) and +4.5° at full throttle (and in 2 more legs).

## 0x73DE Ignition Map (Low Cam, EGR On)

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x700A; columns: MAP kPa at 0x7000)
- Units: ° BTDC (shown = cell x 0.25 - 6)
- Confidence: Hand-named, read from the code

Eleven rows the ROM uses in place of the first rows of the low-cam ignition map while exhaust gas recirculation is flowing (flag 219h.6, read from the code; the wiki calls it limp mode). All zero in the factory ROM, which has EGR switched off.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

Back to [[P30 type tables|P30-type-tables]].
