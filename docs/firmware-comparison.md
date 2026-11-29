# P28 type and P30 type: what each has that the other does not

The two ROMs studied: the P30-type program, ROM number 230 (`P28-230.bin`, calibration area `0x6000` to `0x7649`), and the P28-type program, ROM number 304 (`304stock.bin`, `0x60E5` to `0x77A7`). The type is that of the program, not of the part number on the box.

The comparison is between the two finished definitions (`obd1-p30.xdf`, 274 items; `obd1-p28.xdf`, 300 items). Items whose titles differ were paired through `build/align-230-304.tsv`, which matches the tables of the two ROMs by their bytes and by the code that reads them, so a table that has a different name in each is not counted as missing from either. How it was done is at the end.

## Only in the P28 type

**Fuel**

- Fuel map and ignition map for high cam with EGR on (`0x726C`, `0x74E2`), with the fuel map's column multipliers. The P30 type has EGR maps for low cam only.
- Mid-load coolant fuel curves, open loop `0x78BD` and closed loop `0x78CB`, and their MAP blend points `0x78B1` (high, mid and low point; open and closed loop; automatic and manual). The P28 type blends three coolant curves by manifold pressure where the P30 type blends two. These three lie among the instructions.
- A second set of closed-loop integral and proportional steps (`0x61FF`, `0x6217`), 30h bytes after the first, chosen by the strap flag `216h.0` (`0x1D57`).
- A third closed-loop minimum coolant temperature curve, for road speeds above 56 km/h (`0x61CB`).
- Cranking fuel: a fast-cranking factor by coolant (`0x791F`) and the crank speed at which it applies in full (`0x7923`), and a multiplier on the coolant correction while cranking (`0x7DE3`). The P30 type has "Cranking Fuel Factor vs Cranking Speed" instead.

**Idle**

- A/C-on versions of the idle valve open-loop air addition by intake air (`0x69B7`) and of the drop-catch gain (`0x6A0C`).
- Dashpot minimum opening by engine speed, manual gearbox, with and without A/C (`0x6B2C`, `0x6B3B`), and a dashpot step factor by gear (`0x794D`, among the instructions).
- Idle valve base opening addition by coolant (`0x7E11`, all zero in the factory ROM).

**Automatic gearbox**

- A gear estimate: six shift-line curves by throttle (1-2 up to 4-3, `0x6578` to `0x65D2`) and ratio limits by gear (`0x65E4`).
- Lock-up slip duty addition by throttle for 3rd and 4th gear (`0x6668`, `0x6677`).
- Torque reduction: ignition factor and recovery step by road speed (`0x66BE`, `0x66C6`).
- Throttle ignition advance curve and its switch (`0x7CB9`, `0x7CB8`; off and all zero in the factory ROM).

**Limits and torque reduction**

- Speed limiter rpm thresholds by gear (`0x64A9`).
- The torque reduction retard curves (`0x6706`, `0x6732`, `0x675E`, `0x678A`) are chosen by the knock retard level (up to 7Fh, above 7Fh), not by flag `223h.4` as in the P30 type.

**Switches**

- Individual cylinder fuel trim enable (`0x60F8`), fan output coolant control disable (`0x60F9`), speed limiter in test mode (`0x60FD`), serial data idle valve half scale (`0x60F6`), specification code 20h and 02h selects (`0x60F4`, `0x60F5`).
- Debug: high-cam ignition map at all engine speeds (`0x7E02`, among the instructions, used only in test mode).

## Only in the P30 type

- VTEC minimum coolant temperature (`0x11CA`) and the road speed limit (`0x1831`): values inside instructions, not in the calibration area.
- Fan and alternator control thresholds (`0x6424`).
- Lock-up speed, rpm and throttle switch points (`0x645A`).
- Idle control switch thresholds (`0x6639`).
- Tip-in fuel multiplier by coolant (`0x6297`).
- Closed-loop integral update interval, lean and rich (`0x60D0`).
- Data link specification bit for the automatic gearbox (`0x5EEE`, among the instructions).
- Torque reduction retard curves chosen by flag `223h.4` (`0x656E`, `0x659A`, and a second stage among the instructions, `0x5869`, `0x5895`).

## Where the P28 type is ahead

The P28-type program is the later and fuller revision. It keeps in its calibration area most of the tables the P30 type has among its instructions: the idle feedback limits, the torque reduction tables, the settled coolant correction, the MAP-rise fuel gains above 2000 rpm, and the tip-in retard hold counts. On the P30 type, editing those means editing bytes next to code. It also has the third coolant curve, the second closed-loop set and the gear estimate.

Which type suits a given car depends on the engine and the board, not on these lists.

## How sure this is

- The P30 definition was checked in the emulator: four drives, every item changed in turn, and ten configurations profiled. In TunerPro, typed values were checked to land on the right bytes.
- The P28 definition was read from its own code and carried over from the P30 type where the tables pair. Its emulator surveys were started on 2026-11-29 (`build/emu/survey-p28.sh`, results in `build/emu/p28-*`). Until those are read, a carried name is only as good as the pairing. Several carried names were already found wrong from the code and corrected: the "zero filler" that is the second closed-loop set, the ignition temperature curves, and the idle curves.

## How the lists were made

The titles of the two XDFs were compared. For each title found in only one of them, the alignment file was used to look up the paired address in the other ROM and the item there. When a pair existed under another name, the item was counted as shared. Keyword searches over both sets of titles (closed loop, EGR, lock-up, dashpot, cranking and others) then separated real additions from renamed items.
