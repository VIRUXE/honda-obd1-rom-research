# P30 type: Switches

The 10 items of the category "Switches" in `obd1-p30.xdf` (P28-230.bin (ROM number 230)). How to read an entry: [[P30 type tables|P30-type-tables]].

| Address | Item | Units | Confidence |
|---|---|---|---|
| `0x6001` | [VTEC Enabled](#0x6001-vtec-enabled) | on / off | Hand-named, read from the code |
| `0x6002` | [Knock Sensor Enabled](#0x6002-knock-sensor-enabled) | on / off | Hand-named, read from the code |
| `0x6003` | [Oxygen Sensor Heater Enabled](#0x6003-oxygen-sensor-heater-enabled) | on / off | Hand-named, read from the code |
| `0x6004` | [Barometric Sensor Enabled](#0x6004-barometric-sensor-enabled) | on / off | Hand-named, read from the code |
| `0x6005` | [Oxygen Sensor Enabled (Option 6005)](#0x6005-oxygen-sensor-enabled-option-6005) | on / off | Hand-named, read from the code |
| `0x6006` | [Injector Test Disabled](#0x6006-injector-test-disabled) | on / off | Hand-named, read from the code |
| `0x6009` | [EGR Enabled](#0x6009-egr-enabled) | on / off | Hand-named, read from the code |
| `0x600B` | [Speed Limiter Disabled](#0x600b-speed-limiter-disabled) | on / off | Hand-named, read from the code |
| `0x6010` | [VTEC Speed Check Disabled](#0x6010-vtec-speed-check-disabled) | on / off | Hand-named, read from the code |
| `0x6011` | [Test Mode (Option 6011)](#0x6011-test-mode-option-6011) | on / off | Hand-named, read from the code |

## 0x6001 VTEC Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer uses VTEC.

In the emulator: With the switch the other way: injector time -2 % at lift off and -2 % at coast 2 (second warm drive) (and in 2 more legs); output VTEC series high 100 to 0 % of the time at tip in and 100 to 0 % of the time at tepid idle (cold drive) (and in 43 more legs); output VTEC solenoid high 27 to 0 % of the time at lift off and 62 to 0 % of the time at full throttle (second warm drive) (and in 2 more legs).

## 0x6002 Knock Sensor Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer uses a knock sensor. Off in ROMs for engines without one.

In the emulator: With the switch the other way: injector time -12 % at cool idle (cold drive) and -10 % at cold lift off (cold drive) (and in 2 more legs); output MIL high 0 to 100 % of the time at tip in and 0 to 100 % of the time at tepid idle (cold drive) (and in 24 more legs).

## 0x6003 Oxygen Sensor Heater Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer drives and checks the oxygen sensor heater.

In the emulator: With the switch the other way: output O2 heater off high 0 to 100 % of the time at tip in and 0 to 100 % of the time at tepid idle (cold drive) (and in 36 more legs).

## 0x6004 Barometric Sensor Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer uses its barometric pressure sensor.

In the emulator: With the switch the other way: injector time +8 % at cranking (cold drive) and +8 % at cranking (second warm drive) (and in 42 more legs); spark +1.6° at stall test (automatic drive); idle valve duty -2.6 points at cranking (cold drive) and -2.6 points at after start (cold drive) (and in 8 more legs).

## 0x6005 Oxygen Sensor Enabled (Option 6005)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

The wiki lists this byte as the oxygen sensor switch in one place and as an electrical load detector switch in another. Clearing it switches the oxygen sensor heater off and takes the closed-loop correction out of the fuel, and no alternator output changes, so it belongs to the oxygen sensor.

In the emulator: With the switch the other way: injector time -29 % at load and -28 % at cruise 100 (automatic drive) (and in 28 more legs); spark +3.5° at stop in gear (automatic drive) and +3.4° at idle in gear (automatic drive) (and in 7 more legs); idle valve duty +6.1 points at low battery and +5.0 points at hot air (and in 32 more legs); 3 more kinds of output changed.

## 0x6006 Injector Test Disabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the injector circuit test is off (wiki).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6009 EGR Enabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the engine computer runs exhaust gas recirculation (wiki). Off in ROMs for engines without it.

In the emulator: With the switch the other way: output lock-up high 48 to 0 % of the time at lift off (automatic drive).

## 0x600B Speed Limiter Disabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: the board strap that marks the variant with a road speed limiter (flag 216h.2, 0x55DF) is ignored, so there is no speed limiter in normal running, and the straps for the electrical load detector and the torque reduction input are read differently (0x562C, 0x48EC). The limiter itself works above about 4500 rpm on the Speed Limit value (0x7A3E, 0x1828). The name is the wiki's. The Speed Limit of the factory ROM is 255 km/h, which never cuts, so ticking this changes nothing there.

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6010 VTEC Speed Check Disabled

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Ticked: VTEC does not wait for the car to be moving (wiki).

In the emulator: Changing it changed no output in the warm, cold, automatic and second warm drives.

## 0x6011 Test Mode (Option 6011)

- Shape: switch (00 off, FF on)
- Units: on / off
- Confidence: Hand-named, read from the code

Leave off unless you know what it does. Ticked, the ROM ignores a wrong checksum and takes its configuration from the Debug Mode switches (6012 to 601B) and not from the straps on the board (0x55C5 to 0x56A0, 0x76CA); the same byte is read in four more places whose effect was not worked out.

In the emulator: With the switch the other way: injector time +6 % at lift off (automatic drive) and +1 % at stop in gear (automatic drive); spark +3.4° at idle in gear (automatic drive) and +1.6° at idle neutral 2 (automatic drive) (and in 1 more leg); idle valve duty -2.7 points at stall test (automatic drive) and -2.7 points at stop in gear (automatic drive) (and in 9 more legs); 2 more kinds of output changed.

Back to [[P30 type tables|P30-type-tables]].
