# P30 type: Outputs

The 8 items of the category "Outputs" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6417` | [EGR Command Scaling by Analog Input](#0x6417-egr-command-scaling-by-analog-input) | (shown = stored / 128) | Low |
| `0x641C` | [EGR Map Switch-On Delay vs MAP](#0x641c-egr-map-switch-on-delay-vs-map) | as stored (firings) | Medium |
| `0x6420` | [EGR Map Switch-Off Delay vs MAP](#0x6420-egr-map-switch-off-delay-vs-map) | as stored (firings) | Medium |
| `0x6424` | [Fan and Alternator Control Thresholds (Engine Speed)](#0x6424-fan-and-alternator-control-thresholds-engine-speed) | RPM (low-cam rpm code) | Medium |
| `0x6426` | [Fan and Alternator Control Thresholds (Road Speed)](#0x6426-fan-and-alternator-control-thresholds-road-speed) | km/h (shown = stored) | Medium |
| `0x642C` | [Fan and Alternator Control Thresholds (Electrical Load)](#0x642c-fan-and-alternator-control-thresholds-electrical-load) | V (shown = stored x 5 / 256) | Medium |
| `0x6430` | [Fan and Alternator Control Thresholds (Coolant)](#0x6430-fan-and-alternator-control-thresholds-coolant) | °C (temperature byte) | Medium |
| `0x75DC` | [EGR Valve Lift Target Map](#0x75dc-egr-valve-lift-target-map) | (shown = cell x 1) | Hand-named, read from the code |

## 0x6417 EGR Command Scaling by Analog Input

- Shape: grid, 1 x 5 bytes
- Units: (shown = stored / 128)
- Confidence: Low

Values: 5 bytes, factor = byte / 128, indexed by (analog sample 3C4h + 1Fh) / 64, with index 4 when that sum overflows. Stock FFh x4, 80h.

Code: 2190-21A3 build the index from the multiplexed analog sample 3C4h and read the byte; 21A8-21B1 multiply it with the EGR lift target from map 75DC plus trim 2F1h (2158-218F) and 21B7 stores the command 2F3h. Runs only with the EGR option 116h.7 (off in stock). Which sensor 3C4h is was not found; it is read nowhere else.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x641C EGR Map Switch-On Delay vs MAP

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: as stored (firings)
- Confidence: Medium

Values: delay in passes of the engine calculation (counted down once per pass at 0A8A), loaded into 386h; stock FFh at both points (VCAL 2 layout: x high, y, x low, y). Breakpoints: MAP code 235h, two points (FFh and 00h). Values shown as stored.

Code: 0A72..0A83: on a change of 226h.5 (EGR lift 2F2h above the inline threshold at 0A48, FFh in this calibration) with 226h.5 now set, LB A,235h ; VCAL 2 loads timer 386h; while it runs 219h.6 keeps its old state (0A84..0A8F). 219h.6 selects the 11-row alternative fuel and ignition maps 71D6h/73DEh (1259, 0B61). Only runs with 216h.7 (option 6009h, 00 here) and 216h.3 set. EGR is inferred from ADCR3H -&gt; 2F5h/2F2h (29A1..29E6), code 12 and the wiki's name for 6009h. Placeholder input is right.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6420 EGR Map Switch-Off Delay vs MAP

- Shape: curve, 2 points of breakpoint byte + byte (breakpoints: MAP code, kPa)
- Units: as stored (firings)
- Confidence: Medium

Values: delay in passes of the engine calculation, loaded into 387h; stock FFh at both points (VCAL 2 layout). Breakpoints: MAP code 235h, two points (FFh and 00h). Values shown as stored.

Code: 0A75..0A83: same code as 641C; selected when 226h.5 has just cleared (JBS 226h.5 skips INC DP / MOV X1,#tbl\_6420), timer 387h, during which 219h.6 stays set so the alternative maps stay in use. Same conditions and same inference as 641C.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

## 0x6424 Fan and Alternator Control Thresholds (Engine Speed)

- Shape: grid, 1 x 2 bytes
- Units: RPM (low-cam rpm code)
- Confidence: Medium

Values: 7 hysteresis pairs (release byte, set byte) into flags 224h.1-.7: bytes 0-1 engine speed low-cam rpm code (98/A8, about 2750/3250 rpm); 2-3, 4-5, 6-7 road speed km/h (10/30, 60/64, 60/64); 8-9, 10-11 filtered electrical load 0F7h (set below 80h / 60h, released at 88h / 70h); 12-13 coolant sensor byte (set below 26h = hotter, released at 29h).

Code: 436E: X1 = table, CAL 5277 (comparator array) with r2 = 236h, then 0B4h x3, then 0F7h x2 and 0C1h x1 inverted (PSWL.4); flags 224h.1-.7 are tested only at 43A9-4440, the code that drives P0.3 (wiki: fan) and P0.2 (wiki: alternator control). Which output each pair gates was not fully traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6426 Fan and Alternator Control Thresholds (Road Speed)

- Shape: grid, 3 x 2 bytes
- Units: km/h (shown = stored)
- Confidence: Medium

Values: 7 hysteresis pairs (release byte, set byte) into flags 224h.1-.7: bytes 0-1 engine speed low-cam rpm code (98/A8, about 2750/3250 rpm); 2-3, 4-5, 6-7 road speed km/h (10/30, 60/64, 60/64); 8-9, 10-11 filtered electrical load 0F7h (set below 80h / 60h, released at 88h / 70h); 12-13 coolant sensor byte (set below 26h = hotter, released at 29h).

Code: 436E: X1 = table, CAL 5277 (comparator array) with r2 = 236h, then 0B4h x3, then 0F7h x2 and 0C1h x1 inverted (PSWL.4); flags 224h.1-.7 are tested only at 43A9-4440, the code that drives P0.3 (wiki: fan) and P0.2 (wiki: alternator control). Which output each pair gates was not fully traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x642C Fan and Alternator Control Thresholds (Electrical Load)

- Shape: grid, 2 x 2 bytes
- Units: V (shown = stored x 5 / 256)
- Confidence: Medium

Values: 7 hysteresis pairs (release byte, set byte) into flags 224h.1-.7: bytes 0-1 engine speed low-cam rpm code (98/A8, about 2750/3250 rpm); 2-3, 4-5, 6-7 road speed km/h (10/30, 60/64, 60/64); 8-9, 10-11 filtered electrical load 0F7h (set below 80h / 60h, released at 88h / 70h); 12-13 coolant sensor byte (set below 26h = hotter, released at 29h).

Code: 436E: X1 = table, CAL 5277 (comparator array) with r2 = 236h, then 0B4h x3, then 0F7h x2 and 0C1h x1 inverted (PSWL.4); flags 224h.1-.7 are tested only at 43A9-4440, the code that drives P0.3 (wiki: fan) and P0.2 (wiki: alternator control). Which output each pair gates was not fully traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6430 Fan and Alternator Control Thresholds (Coolant)

- Shape: grid, 1 x 2 bytes
- Units: °C (temperature byte)
- Confidence: Medium

Values: 7 hysteresis pairs (release byte, set byte) into flags 224h.1-.7: bytes 0-1 engine speed low-cam rpm code (98/A8, about 2750/3250 rpm); 2-3, 4-5, 6-7 road speed km/h (10/30, 60/64, 60/64); 8-9, 10-11 filtered electrical load 0F7h (set below 80h / 60h, released at 88h / 70h); 12-13 coolant sensor byte (set below 26h = hotter, released at 29h).

Code: 436E: X1 = table, CAL 5277 (comparator array) with r2 = 236h, then 0B4h x3, then 0F7h x2 and 0C1h x1 inverted (PSWL.4); flags 224h.1-.7 are tested only at 43A9-4440, the code that drives P0.3 (wiki: fan) and P0.2 (wiki: alternator control). Which output each pair gates was not fully traced.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x75DC EGR Valve Lift Target Map

- Shape: map, 11 rows x 10 columns (rows: RPM at 0x700A; columns: MAP kPa at 0x7000)
- Units: (shown = cell x 1)
- Confidence: Hand-named, read from the code

Eleven rows read at 0x215E, next to the EGR test-mode curve; all zero in the factory ROM. Named from the P28 type, where the map in the same place is stored as the EGR valve command. The rows and columns shown are those of the main maps, which was not checked for this map. Shown as stored.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives. The code never read this table in any of the 10 configurations tried.

Back to [[P30 type tables|P30-type-tables]].
