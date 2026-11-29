# Tools

The scripts in the repository, what each one does, and how they fit together. They need Python 3.11 or later (they read TOML with `tomllib`). Outside tools: `rasm66k dasm` makes the listings, and `hondaecu-cli` is the emulator (a separate project; see [[Emulator-method]]).

## The files they work on

| File | What it holds |
|---|---|
| `obd1-p30.maps.toml`, `obd1-p28.maps.toml` | The main maps of each type: address, size, axes and scale of the fuel and ignition maps, the checksum, and the fingerprint code that identifies the type. |
| `obd1-p30.extra.toml`, `obd1-p28.extra.toml` | Everything else that was named by hand: switches, single values, curves, grids, more maps, `[[shape]]` entries for tables with an unusual layout, `[[units]]` entries, and an `[inputs]` table of which RAM byte feeds which lookup. |
| `obd1-p30.names.tsv`, `obd1-p28.names.tsv` | One line per table: address, name, what the breakpoints are, what the values are, how sure (high, medium, low) and the evidence in the code. Optional fields: units, and a remark. |
| `obd1-p30.auto.toml`, `obd1-p28.auto.toml` | Made by `survey_tables.py`: every remaining table of the listing, named from the names file. Not edited by hand. |
| `obd1-p30.emu.toml` | Made by `emu_notes.py`: one emulator sentence per item. Not edited by hand. |
| `obd1-p30.xdf`, `obd1-p28.xdf` | The TunerPro definitions, made by `make_xdf.py`. |
| `build/230.asm`, `build/304stock.asm` | The listings of the two ROMs, made with `rasm66k dasm`. |

## Making the definitions

### `build.sh`

Makes both definitions again from the maps files, the extra files, the names and the emulator notes. Run it from the repository folder. It runs `survey_tables.py` and then `make_xdf.py` for each type. The listings and the emulator surveys are made separately, as below.

### `make_xdf.py`

```
make_xdf.py <maps.toml> <extra.toml>... <out.xdf>
make_xdf.py <maps.toml> <extra.toml>... --read <rom.bin>
```

The first form writes the XDF. The second prints what the XDF's equations give for a ROM image, to compare with what TunerPro shows.

- It covers tables of one-byte cells at fixed addresses, axes stored as bytes or log-bytes, column multipliers in the row after the last, and the sum-to-zero checksum. It refuses a maps file that uses anything else, so other firmware types have no XDF yet.
- `covered` in the script checks that every address of the calibration area is shown by some item.
- Its `VALUES` and `BREAKPOINTS` lists define every unit conversion ([[Encodings]]).

### `survey_tables.py`

```
survey_tables.py <rom.bin> <listing.asm> <lo> <hi> [context lines]
survey_tables.py <rom.bin> <listing.asm> <lo> <hi> --toml <out.toml> <maps.toml> [<extra.toml>...] [<names.tsv>...]
```

Finds every `tbl_xxxx` label of the listing in the data area. Each table runs to the next label.

- **First form:** prints each table with its bytes and the code around every read of it (kept as `build/survey-230.txt` and `build/survey-304.txt`).
- **Second form:** writes the `.auto.toml` file. Every table not already shown in full becomes an item:
  - a curve, when its bytes have the shape of one (breakpoints falling from `FF` to `00`, each followed by one or two bytes);
  - otherwise a block of bytes.
- The names file gives the item its name, its description and its confidence. The item's category comes from words in its name (`GROUPS` in the script).
- A table without a line in the names file would keep a placeholder name under "Unmapped Curves" or "Unmapped Data". No placeholder name is left. Each type still has one run of leftover bytes of a named table under "Unmapped Data" ([[Status-and-limits]]).

## Naming the tables

### `match_names.py`

```
match_names.py <named.asm> <names.tsv> <other.asm>
```

Carries names from one ROM to another by the code that reads each table. The code around each read is reduced to its shape, with addresses blanked, and looked for in the other listing. It found only five eCtune names on the 230 ROM, because the RAM and most tables had moved. Those five were used as cross-checks.

### `align_tables.py`

```
align_tables.py <rom A> <listing A> <lo> <hi> <rom B> <listing B> <lo> <hi>
```

Pairs each table of one ROM with a table of the other. It uses three kinds of evidence:

- **code**: `match_names.py`'s score;
- **order**: the two lists of tables compared by length and shape;
- **bytes**: the closest table of the same shape with at least 85 % of its bytes equal.

A pairing is sure with a code score of 8 or more, with two kinds of evidence agreeing, or with 8 or more identical bytes. The result is `build/align-230-304.tsv`: 181 sure, 36 doubtful, 12 none.

### `carry_names.py`

```
carry_names.py <names.tsv> <alignment.tsv> > <names of the second ROM.tsv>
carry_names.py --shapes <extra.toml> <alignment.tsv> <listing 1> <lo> <hi> <listing 2> <lo> <hi> > <shapes.toml>
```

Carries a name only over a sure pairing, and only to a table that no other sure pairing claims. Each carried line ends in a remark that says where the name came from, and that the RAM addresses in the text are the first ROM's. The second form carries the `[[shape]]` layouts the same way, between tables of the same length (`build/shapes-carried-304.toml`).

## The emulator

### `emu_survey.py`

```
emu_survey.py <rom.bin> <drive.txt> <out dir> <maps.toml> <extra.toml>... [--only <address,...>] [--jobs N] [--car key=value]...
```

Changes one item at a time, records the drive in `hondaecu-cli`, and writes what differs from the unchanged ROM to `<out dir>/effects.tsv`. [[Emulator-method]] has the details.

### `emu_digest.py`

```
emu_digest.py <effects.tsv>... [--all]
```

One short line per item: what kind of output changed, in which legs and by how much, and which RAM bytes moved. It leaves out changes that turn up for almost any change to the ROM.

### `emu_notes.py`

```
emu_notes.py <out.emu.toml> <listing.asm> <lo> <hi> --effects <name>=<effects.tsv>... --profile <name>=<pc-summary.csv>...
```

Writes the `[emulator]` sentences that `make_xdf.py` adds to the descriptions. `build/emu/notes-p30.sh` is the command for the P30 type.

### `emu_coverage.py`

```
emu_coverage.py <listing.asm> <lo> <hi> <pc-summary.csv>... [--tsv]
```

For every table, the legs of each drive in which code that refers to it ran, or "never read".

### `unit_hints.py`

```
unit_hints.py <xdf> <listing.asm> <drive.txt> <profile.csv>... [--only <address,...>]
```

For each item with neither a conversion nor a unit, it finds the instructions that name the table's label. It gives the clock each one runs on (per firing, per crank tooth, 10/20/100 ms timer, background loop). It also lists the RAM used in the next 12 instructions, which shows what the value is compared with, added to or multiplied by. The result for the P30 type is `build/unit-hints-230.txt`. These are hints of where to look, not answers ([[Encodings]]).

## Checking in TunerPro

### `tp_live.py`

```
tp_live.py start <definition.xdf> <rom.bin>
tp_live.py tree | open <item title> | view <item title> <out.png> | shot <out.png> | keys <window> <keys> | menu | command <id> | stop ...
```

Starts a second TunerPro on a Windows desktop that is never shown, with its own settings folder and copies of the definition and the bin (in `build/live`). It drives TunerPro by posting window messages only: it never moves the real pointer or presses real keys, and a TunerPro you have open is not touched. With it you can list the parameter tree, open an item, take a picture of it, type into it and run menu commands. The checks on [[Using-the-definitions]] were made this way.

## The wiki

### `wiki_tables.py`

```
python -B wiki_tables.py
```

Makes the reference pages of this wiki from the definition files: an index page per firmware type and one page per category (P30-Fuel, P30-Idle, ...), and the reference part of the sidebar. The wiki's pages are kept in the repository under `docs/wiki/`; after a change, run the script, commit, and copy the committed pages to the wiki.

## Repeating the whole work

From the repository's README:

```
rasm66k dasm 304stock.bin build/304stock.asm
python survey_tables.py P28-230.bin build/230.asm 6000 764A --toml obd1-p30.auto.toml obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.names.tsv
python align_tables.py P28-230.bin build/230.asm 6000 764A 304stock.bin build/304stock.asm 60E5 77A8 > build/align-230-304.tsv
python carry_names.py obd1-p30.names.tsv build/align-230-304.tsv > build/names-carried-304.tsv
python survey_tables.py 304stock.bin build/304stock.asm 60E5 77A8 --toml obd1-p28.auto.toml obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.names.tsv
python make_xdf.py obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.auto.toml obd1-p28.xdf
python make_xdf.py obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml obd1-p30.xdf
python make_xdf.py obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml --read P28-230.bin
python survey_tables.py P28-230.bin build/230.asm 6000 764A 8
```

`obd1-p28.names.tsv` is `build/names-carried-304.tsv` followed by the names read from the 304's own code (`build/names-G.tsv`, `build/names-H.tsv`). `build.sh` runs the survey and XDF steps for both types in one go. It also passes the emulator notes to the P30 type and the carried shapes to the P28 type.

To open the result: `TunerPro.exe -file obd1-p30.xdf -file P28-230.bin`.
