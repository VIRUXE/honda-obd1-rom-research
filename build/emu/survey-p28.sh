#!/bin/sh
# The emulator surveys of the P28 type (304 image), with the same drives and car settings as the
# P30 type's: every item changed in turn. Run from the tunerpro folder; an interrupted survey carries on.
ROM=304stock.bin
ITEMS="obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.auto.toml"
python emu_survey.py $ROM drive-warm.txt build/emu/p28-warm $ITEMS --car ac=yes --jobs 4 > build/emu/p28-warm.log 2>&1
python emu_survey.py $ROM drive-cold.txt build/emu/p28-cold $ITEMS --car ac=yes --jobs 4 > build/emu/p28-cold.log 2>&1
python emu_survey.py $ROM drive-auto.txt build/emu/p28-auto $ITEMS --car ac=yes --car gearbox=automatic --car board_gearbox=automatic --jobs 4 > build/emu/p28-auto.log 2>&1
python emu_survey.py $ROM drive-warm2.txt build/emu/p28-warm2 $ITEMS --car ac=yes --jobs 4 > build/emu/p28-warm2.log 2>&1
