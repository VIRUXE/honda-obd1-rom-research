# P30 type: Fuel

The 8 items of the category "Fuel" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x7032` | [Fuel Map (Low Cam)](#0x7032-fuel-map-low-cam) | (shown = cell x column multiplier x 0.25) | Main map of the maps file |
| `0x70FA` | [Fuel Map (Low Cam) Column Multipliers](#0x70fa-fuel-map-low-cam-column-multipliers) | factor (x) | Main map of the maps file |
| `0x7104` | [Fuel Map (High Cam)](#0x7104-fuel-map-high-cam) | (shown = cell x column multiplier x 0.25) | Main map of the maps file |
| `0x71CC` | [Fuel Map (High Cam) Column Multipliers](#0x71cc-fuel-map-high-cam-column-multipliers) | factor (x) | Main map of the maps file |
| `0x71D6` | [Fuel Map (Low Cam, EGR On)](#0x71d6-fuel-map-low-cam-egr-on) | (shown = cell x column multiplier x 0.25) | Hand-named, read from the code |
| `0x7244` | [Fuel Map (Low Cam, EGR On) Column Multipliers](#0x7244-fuel-map-low-cam-egr-on-column-multipliers) | factor (x) | Hand-named, read from the code |
| `0x744C` | [Open Loop Enrichment Map (Low Cam)](#0x744c-open-loop-enrichment-map-low-cam) | (shown = cell x 0.0078125) | Hand-named, read from the code |
| `0x7514` | [Open Loop Enrichment Map (High Cam)](#0x7514-open-loop-enrichment-map-high-cam) | (shown = cell x 0.0078125) | Hand-named, read from the code |

## 0x7032 Fuel Map (Low Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x700A; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Main map of the maps file

How much fuel the engine gets at each engine speed (rows) and engine load (columns) while VTEC is off. A bigger number means more fuel.

In the emulator: With its values raised by a quarter: injector time +23 % at stall test (automatic drive) and +23 % at tip in (and in 37 more legs).

## 0x70FA Fuel Map (Low Cam) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Main map of the maps file

One multiplier for each column of "Fuel Map (Low Cam)": every cell of the column is multiplied by it.

## 0x7104 Fuel Map (High Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x701E; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Main map of the maps file

How much fuel the engine gets at each engine speed (rows) and engine load (columns) while VTEC is on. A bigger number means more fuel.

In the emulator: With its values raised by a quarter: injector time +11 % at coast 2 (second warm drive) and +11 % at lift off (and in 2 more legs).

## 0x71CC Fuel Map (High Cam) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Main map of the maps file

One multiplier for each column of "Fuel Map (High Cam)": every cell of the column is multiplied by it.

## 0x71D6 Fuel Map (Low Cam, EGR On)

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x700A; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Hand-named, read from the code

Eleven rows the ROM uses in place of the first rows of the low-cam fuel map while exhaust gas recirculation is flowing (flag 219h.6, read from the code; the wiki calls it limp mode). All zero in the factory ROM, which has EGR switched off.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x7244 Fuel Map (Low Cam, EGR On) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Hand-named, read from the code

One multiplier for each column of "Fuel Map (Low Cam, EGR On)": every cell of the column is multiplied by it.

## 0x744C Open Loop Enrichment Map (Low Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x700A; columns: MAP kPa at 0x7000)
- Units: (shown = cell x 0.0078125)
- Confidence: Hand-named, read from the code

Fuel multiplier for full load, with the rows and columns of the low-cam fuel map (read at 0x169A, used from 0x16A0 to 0x1758 and at 0x1CFC). When the engine computer enriches under load it takes the place of the coolant fuel correction: the fuel is multiplied by one or the other, never both. 1.00 changes nothing; the factory ROM holds 1.18 over most of the loaded columns and 1.28 at the lowest speeds. Before it is used it is multiplied by the Open Loop Enrichment Coolant Multiplier and limited to 1.34, and it is dropped when the Coolant Fuel Correction (Open Loop, High Load) is the larger of the two. From the code, not seen in the emulator: above 6000 rpm a countdown of 52 ticks starts, and once it has run out, or at once while the coolant is under 75 °C, the multiplier is 1.34 whatever the map says. The wiki calls the map the closed-loop target; other tuning programs call it VE.

In the emulator: With its values raised by a quarter: injector time +14 % at steady load (second warm drive) and +14 % at kick down (automatic drive) (and in 4 more legs).

## 0x7514 Open Loop Enrichment Map (High Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x701E; columns: MAP kPa at 0x7000)
- Units: (shown = cell x 0.0078125)
- Confidence: Hand-named, read from the code

The high-cam partner of the Open Loop Enrichment Map (Low Cam), read at 0x1686 while VTEC is on. 1.00 changes nothing.

In the emulator: With its values raised by a quarter: injector time +14 % at coast 2 (second warm drive) and +14 % at lift off (and in 2 more legs).

Back to [[P30 type tables|P30-type-tables]].
