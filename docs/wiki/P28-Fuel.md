# P28 type: Fuel

The 10 items of the category "Fuel" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x7050` | [Fuel Map (Low Cam)](#0x7050-fuel-map-low-cam) | (shown = cell x column multiplier x 0.25) | Main map of the maps file |
| `0x7118` | [Fuel Map (Low Cam) Column Multipliers](#0x7118-fuel-map-low-cam-column-multipliers) | factor (x) | Main map of the maps file |
| `0x7122` | [Fuel Map (High Cam)](#0x7122-fuel-map-high-cam) | (shown = cell x column multiplier x 0.25) | Main map of the maps file |
| `0x71EA` | [Fuel Map (High Cam) Column Multipliers](#0x71ea-fuel-map-high-cam-column-multipliers) | factor (x) | Main map of the maps file |
| `0x71F4` | [Fuel Map (Low Cam, EGR On)](#0x71f4-fuel-map-low-cam-egr-on) | (shown = cell x column multiplier x 0.25) | Hand-named, read from the code |
| `0x7262` | [Fuel Map (Low Cam, EGR On) Column Multipliers](#0x7262-fuel-map-low-cam-egr-on-column-multipliers) | factor (x) | Hand-named, read from the code |
| `0x726C` | [Fuel Map (High Cam, EGR On)](#0x726c-fuel-map-high-cam-egr-on) | (shown = cell x column multiplier x 0.25) | Hand-named, read from the code |
| `0x72DA` | [Fuel Map (High Cam, EGR On) Column Multipliers](#0x72da-fuel-map-high-cam-egr-on-column-multipliers) | factor (x) | Hand-named, read from the code |
| `0x7550` | [Open Loop Enrichment Map (Low Cam)](#0x7550-open-loop-enrichment-map-low-cam) | (shown = cell x 0.0078125) | Hand-named, read from the code |
| `0x7618` | [Open Loop Enrichment Map (High Cam)](#0x7618-open-loop-enrichment-map-high-cam) | (shown = cell x 0.0078125) | Hand-named, read from the code |

## 0x7050 Fuel Map (Low Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x7014; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Main map of the maps file

How much fuel the engine gets at each engine speed (rows) and engine load (columns) while VTEC is off. A bigger number means more fuel.

## 0x7118 Fuel Map (Low Cam) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Main map of the maps file

One multiplier for each column of "Fuel Map (Low Cam)": every cell of the column is multiplied by it.

## 0x7122 Fuel Map (High Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x7028; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Main map of the maps file

How much fuel the engine gets at each engine speed (rows) and engine load (columns) while VTEC is on. A bigger number means more fuel.

## 0x71EA Fuel Map (High Cam) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Main map of the maps file

One multiplier for each column of "Fuel Map (High Cam)": every cell of the column is multiplied by it.

## 0x71F4 Fuel Map (Low Cam, EGR On)

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x7014; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Hand-named, read from the code

Eleven rows the ROM uses in place of the first rows of the low-cam fuel map while exhaust gas recirculation is flowing. In the factory ROM EGR is switched off.

## 0x7262 Fuel Map (Low Cam, EGR On) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Hand-named, read from the code

One multiplier for each column of "Fuel Map (Low Cam, EGR On)": every cell of the column is multiplied by it.

## 0x726C Fuel Map (High Cam, EGR On)

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x7028; columns: MAP kPa at 0x7000)
- Units: (shown = cell x column multiplier x 0.25)
- Confidence: Hand-named, read from the code

Eleven rows the ROM uses in place of the first rows of the high-cam fuel map while exhaust gas recirculation is flowing. In the factory ROM EGR is switched off.

## 0x72DA Fuel Map (High Cam, EGR On) Column Multipliers

- Shape: 1 row x 10 bytes
- Units: factor (x)
- Confidence: Hand-named, read from the code

One multiplier for each column of "Fuel Map (High Cam, EGR On)": every cell of the column is multiplied by it.

## 0x7550 Open Loop Enrichment Map (Low Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x7014; columns: MAP kPa at 0x7000)
- Units: (shown = cell x 0.0078125)
- Confidence: Hand-named, read from the code

Fuel multiplier for full load, with the rows and columns of the low-cam fuel map (read at 0x17B7, used from 0x17BD to 0x1892). When the engine computer enriches under load it takes the place of the coolant fuel correction: the fuel is multiplied by one or the other, never both. 1.00 changes nothing. Before it is used it is multiplied by the Open Loop Enrichment Coolant Multiplier and limited to 1.34, and it is dropped when the Coolant Fuel Correction (Open Loop, High Load) is the larger of the two (0x7BF1). Above 6000 rpm a countdown of 52 ticks starts, and once it has run out, or at once while the coolant is under 75 °C, the multiplier is 1.34 whatever the map says (0x187A to 0x1888).

## 0x7618 Open Loop Enrichment Map (High Cam)

- Shape: map, 20 rows x 10 columns (rows: RPM at 0x7028; columns: MAP kPa at 0x7000)
- Units: (shown = cell x 0.0078125)
- Confidence: Hand-named, read from the code

The high-cam partner of the Open Loop Enrichment Map (Low Cam), read at 0x17A3 while VTEC is on. 1.00 changes nothing.

Back to [[P28 type tables|P28-type-tables]].
