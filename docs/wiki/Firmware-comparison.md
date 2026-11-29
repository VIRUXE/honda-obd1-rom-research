# Firmware comparison

This page compares the two ROMs studied: the P30-type program, ROM number 230 (`P28-230.bin`, calibration area `0x6000` to `0x7649`), and the P28-type program, ROM number 304 (`304stock.bin`, `0x60E5` to `0x77A7`). The type is that of the program, not of the part number on the box.

The comparison is between the two finished definitions (`obd1-p30.xdf` and `obd1-p28.xdf`). Some items have a different name in each. These were paired through `build/align-230-304.tsv`, which matches the tables of the two ROMs by their bytes and by the code that reads them, so a renamed table is not counted as missing from either. The repository's `docs/firmware-comparison.md` is the source of this page.

## The same tables at different addresses

Most tables exist in both types. Here are the main ones:

| | P30 type (230) | P28 type (304) |
|---|---|---|
| Fuel map, low cam / high cam | `0x7032` / `0x7104` | `0x7050` / `0x7122` |
| Ignition map, low cam / high cam | `0x724E` / `0x7316` | `0x72E4` / `0x73AC` |
| Rev limit, low cam: resume, cut | `0x6375`, `0x637B` | `0x6495`, `0x649B` |
| Rev limit, high cam: resume, cut | `0x6381`, `0x6387` | `0x64A1`, `0x64A7` |
| VTEC switch points (two copies of 4 bytes) | `0x6432` | `0x6542` |
| VTEC load threshold (two copies of 7 pairs) | `0x643A`, `0x6448` | `0x654A`, `0x6558` |
| Idle speed by coolant: normal (used cold only), after start | `0x66E5`, `0x66FA` | `0x68CB`, `0x68E0` |
| Intake air fuel correction | `0x607A` | `0x6172` |
| Coolant fuel corrections | 5 curves from `0x6034`, 14 bytes apart | 6 curves from `0x611E` |
| After-start fuel | `0x60A7`, 7 triplets | `0x619F`, 8 triplets |
| Cranking fuel | `0x62FF`, 8 triplets | `0x641C`, 9 triplets |
| Cylinder fuel trim (4 bytes) | `0x61BA` | `0x62C7` |
| Hot engine retard, high and light load | `0x6A63`, `0x6A57` | `0x6CE6`, `0x6CDA` |
| Cold engine advance, high and light load | `0x6A45`, `0x6A37` | `0x6CC8`, `0x6CBA` |
| Part-load retard and its MAP fade points | `0x6A28`, `0x6A34` | `0x6CAC`, `0x6CB8` |
| Hot intake air retard | `0x6A6F` | `0x6CF2` |

The P28 type's RAM is also laid out differently: the sensor bytes are 18h higher, the flags of the `1xxh` page are 8 higher (`11Dh.4` is `125h.4`), and the flags of the `2xxh` page did not move. The lookup helpers are numbered differently too. In the P28 type, `CAL 5839` is the pair interpolation (the P30 type's `VCAL 0`), `VCAL 0` is the triplet lookup, `VCAL 1` the two-point byte lookup, and `VCAL 2` the two-point word lookup.

## Only in the P28 type

**Fuel**

- Fuel map and ignition map for high cam with EGR on (`0x726C`, `0x74E2`), with the fuel map's column multipliers. The P30 type has EGR maps for low cam only.
- Mid-load coolant fuel curves, open loop `0x78BD` and closed loop `0x78CB`, and their MAP blend points `0x78B1` (high, mid and low point; open and closed loop; automatic and manual). The P28 type blends three coolant curves by manifold pressure where the P30 type blends two. These three lie among the instructions.
- A second set of closed-loop integral and proportional steps (`0x61FF`, `0x6217`), 30h bytes after the first, chosen by the strap flag `216h.0` (`0x1D57`).
- A third closed-loop minimum coolant temperature curve, for road speeds above 56 km/h (`0x61CB`).
- Cranking fuel: a fast-cranking factor by coolant (`0x791F`), the crank speed at which it applies in full (`0x7923`), and a multiplier on the coolant correction while cranking (`0x7DE3`). The P30 type has "Cranking Fuel Factor vs Cranking Speed" instead.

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

The option bytes were also reshuffled. In the P28 type, `0x60EF` is "speed limiter always on", `0x60F8` is the cylinder trim enable, and `0x6104` combines two P30 switches.

## Only in the P30 type

- VTEC minimum coolant temperature (`0x11CA`) and the road speed limit (`0x1831`): numbers inside instructions, not in the calibration area. The P30-type definition shows them; the wiki of pgmfi.org gives both addresses for ROM 203, and the 230 image has the same instructions there.
- Fan and alternator control thresholds (`0x6424`).
- Lock-up speed, rpm and throttle switch points (`0x645A`).
- Idle control switch thresholds (`0x6639`).
- Tip-in fuel multiplier by coolant (`0x6297`).
- Closed-loop integral update interval, lean and rich (`0x60D0`).
- Data link specification bit for the automatic gearbox (`0x5EEE`, among the instructions).
- Torque reduction retard curves chosen by flag `223h.4` (`0x656E`, `0x659A`), and a second stage among the instructions (`0x5869`, `0x5895`).

## Where the P28 type is ahead

The P28-type program is the later and fuller revision. Most of the tables that the P30 type keeps among its instructions are in the P28 type's calibration area: the idle feedback limits, the torque reduction tables, the settled coolant correction, the MAP-rise fuel gains above 2000 rpm, and the tip-in retard hold counts. On the P30 type, editing those means editing bytes next to code. The P28 type also has the third coolant curve, the second closed-loop set and the gear estimate.

| Table | P30 type (among the instructions) | P28 type (calibration area) |
|---|---|---|
| Torque reduction request thresholds | `0x584D` | `0x66EA` |
| Stage-2 torque reduction retard pair | `0x5869` / `0x5895` | `0x675E` |
| Tip-in hold counts, throttle factor | `0x5B2E`, `0x5B34` | `0x6D9F`, `0x6DA5` |
| MAP-rise fuel gains above 2000 rpm | `0x5B80` / `0x5B8E` | `0x6400`, `0x640E` |
| Settled high-load coolant correction | `0x5C1D` | `0x6164` |
| Idle feedback error limits | `0x5D4C`, `0x5D68`, `0x5D8F` | `0x692D`, `0x6949`, `0x6965` |
| Idle valve air addition by intake air | `0x5DFC` | `0x69A5` |
| Alternator load coolant factor | `0x5E3E` | `0x6AB0` |
| Low-cam minimum advance pair | `0x58E6` / `0x58FA` | `0x6D44`, `0x6D58` |
| Speed limiter always on (switch) | `0x7A4D` | `0x60EF` |

Which type suits a given car depends on the engine and the board, not on these lists.

## How sure this is

- The P30 definition was checked in the emulator: four drives, every item changed in turn, and ten configurations profiled. In TunerPro, typed values were checked to land on the right bytes.
- The P28 definition was read from its own code, and carried over from the P30 type where the tables pair. Its emulator surveys were started on 2026-11-29 and are not yet read. Until they are, a carried name is only as good as the pairing. Several carried names have already been found wrong from the code and corrected: the "zero filler" that is the second closed-loop set, the ignition temperature curves, and the idle curves.

## How the lists were made

The titles of the two XDFs were compared. For each title found in only one of them, the alignment file gave the paired address in the other ROM, and the item there was looked up. When a pair existed under another name, the item was counted as shared. Keyword searches over both sets of titles (closed loop, EGR, lock-up, dashpot, cranking and others) then separated real additions from renamed items.
