#!/bin/sh
# Makes both definitions again from the maps files, the extra files, the names and the emulator notes.
# Run from this folder. The listings and the emulator surveys are made as README.md says.
set -e
P30_ROM=P28-230.bin
P30_LISTING=build/230.asm
P28_ROM=304stock.bin
P28_LISTING=build/304stock.asm

python survey_tables.py $P30_ROM $P30_LISTING 6000 764A --toml obd1-p30.auto.toml obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.names.tsv
python make_xdf.py obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml obd1-p30.emu.toml obd1-p30.xdf

python survey_tables.py $P28_ROM $P28_LISTING 60E5 77A8 --toml obd1-p28.auto.toml obd1-p28.maps.toml obd1-p28.extra.toml build/shapes-carried-304.toml obd1-p28.names.tsv
python make_xdf.py obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.auto.toml obd1-p28.emu.toml obd1-p28.xdf

# The external knock patch of ROM 230: the patched image and its definition.
(cd patches/external-knock && python build.py)
python make_xdf.py obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml obd1-p30.emu.toml patches/external-knock/obd1-p30.external-knock.toml patches/external-knock/obd1-p30-external-knock.xdf
