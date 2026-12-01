# Honda OBD1 ROM research: P30 and P28 firmware types

Research on two Honda OBD1 engine computer ROMs: the P30-type program (ROM number 230, in a P28 box: `P28-230.bin`) and the P28-type program (ROM number 304: `304stock.bin`). Every byte of both calibration areas, and every table the code keeps among its instructions, was named by reading the code, checked in an emulator, and written out as TunerPro definitions that open these ROMs.

**The documentation is the [wiki](https://github.com/VIRUXE/honda-obd1-rom-research/wiki):** how to use the definitions, a page for every table of both types, the encodings and units, what differs between the two types, and the full record of how it was done.

## Use

| ROM | Definition |
|---|---|
| ROMs of the P30-type program, such as `P28-230.bin` | `obd1-p30.xdf` |
| ROMs of the P28-type program, such as `304stock.bin` | `obd1-p28.xdf` |
| `patches/external-knock/P28-230-external-knock.bin`: ROM 230 with a 0-5 V external knock controller input on D17 (wiki: External knock input) | `patches/external-knock/obd1-p30-external-knock.xdf` |

The type is the program inside the ROM, not the part number on the box; with the wrong definition TunerPro shows tables from the wrong addresses without a warning. The wiki's Home page says how to tell the two apart.

## Rebuild

`sh build.sh` remakes both definitions from `obd1-*.maps.toml` (the main maps), `obd1-*.extra.toml` (everything named by hand), `obd1-*.names.tsv` (the names read from the code, with the evidence) and `obd1-p30.emu.toml` (the emulator notes). `python -B wiki_tables.py <wiki clone>` remakes the wiki's table pages. The listings (`build/230.asm`, `build/304stock.asm`) were made with `rasm66k dasm`; the emulator is `hondaecu-cli`, a separate project (`emu_survey.py` finds it through `HONDAECU_CLI` or `../hondaecu/hondaecu-cli/target/release`). The wiki's Tools and Research record pages describe every script and step.

## License

The Unlicense: see `LICENSE`.
