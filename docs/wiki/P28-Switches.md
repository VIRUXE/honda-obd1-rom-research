# P28 type: Switches

The 6 items of the category "Switches" in `obd1-p28.xdf` (304stock.bin (ROM number 304)). How to read an entry: [[P28 type tables|P28-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x60E6` | [VTEC Enabled](#0x60e6-vtec-enabled) | on / off | Hand-named, read from the code |
| `0x60E7` | [Knock Sensor Enabled](#0x60e7-knock-sensor-enabled) | on / off | Hand-named, read from the code |
| `0x60E8` | [Oxygen Sensor Heater Enabled](#0x60e8-oxygen-sensor-heater-enabled) | on / off | Hand-named, read from the code |
| `0x60E9` | [Barometric Sensor Enabled](#0x60e9-barometric-sensor-enabled) | on / off | Hand-named, read from the code |
| `0x60EC` | [Injector Test Disabled](#0x60ec-injector-test-disabled) | on / off | Hand-named, read from the code |
| `0x60F0` | [EGR Enabled](#0x60f0-egr-enabled) | on / off | Hand-named, read from the code |

## 0x60E6 VTEC Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer uses VTEC.

## 0x60E7 Knock Sensor Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer uses a knock sensor. Off in ROMs for engines without one.

## 0x60E8 Oxygen Sensor Heater Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer drives and checks the oxygen sensor heater (flag 216h.6, set at 0x7B83 to 0x7B94 as in the P30 type). While the byte at 60F3 is not zero, the flag follows the inverse of the strap flag 216h.0 instead and this switch does nothing.

## 0x60E9 Barometric Sensor Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer uses its barometric pressure sensor (flag 227h.4, set at 0x6026 to 0x6034 as in the P30 type). With the byte at 60EA not zero and debug mode off, a strap input decides instead.

## 0x60EC Injector Test Disabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the injector circuit test is off (wiki, for the P30 type).

## 0x60F0 EGR Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer runs exhaust gas recirculation (wiki, for the P30 type). Off in ROMs for engines without it.

Back to [[P28 type tables|P28-type-tables]].
