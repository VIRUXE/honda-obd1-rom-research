# Coverage surveys of the P28 tables no earlier set-up read (run from the repository root).
# The set-ups (ROM images, drives, car settings) are listed in setups.txt; run.py makes them.
C=build/emu/cover-p28
T="obd1-p28.maps.toml obd1-p28.extra.toml obd1-p28.auto.toml"
AUTO="--car board_gearbox=automatic --car gearbox=automatic"
python emu_survey.py $C/tm.bin drive-auto.txt $C/s-tm $T --only 60FC,60FD,60FE,60FF,6100,6101,6102,6103,6104,6105 --jobs 3 $AUTO --car ac=yes
python emu_survey.py $C/egr.bin build/emu/cover/drive-egr.txt $C/s-egr $T --only 653A,653E,76E0 --jobs 3 $AUTO
python emu_survey.py 304stock.bin $C/drive-lockup.txt $C/s-lockup $T --only 6668,6677 --jobs 3 $AUTO
python emu_survey.py 304stock.bin $C/drive-ac.txt $C/s-acm $T --only 69B7,6B3B --jobs 2 --car ac=yes
python emu_survey.py 304stock.bin $C/drive-ac.txt $C/s-aca $T --only 6ABA --jobs 2 --car ac=yes $AUTO
python emu_survey.py $C/noeld.bin drive-warm.txt $C/s-noeld $T --only 6A3E,6A4A,6A8C,6A9E,6104 --jobs 2 --car eld=no
python emu_survey.py $C/shift.bin drive-warm.txt $C/s-shift $T --only 6C3C,6C44,6C46,6C48,6C4C,6C52 --jobs 2
python emu_survey.py $C/kn1.bin drive-warm.txt $C/s-kn1 $T --only 6DF0,6283 --jobs 3 --car knock_sensor=no
python emu_survey.py $C/kn2.bin drive-warm.txt $C/s-kn2 $T --only 6E04,6277 --jobs 3 --car knock_sensor=no --car vtec=no
python emu_survey.py 304stock.bin $C/drive-stall.txt $C/s-stall $T --only 6DC3 --jobs 3 $AUTO
python emu_survey.py 304stock.bin $C/drive-ectfault.txt $C/s-ectf $T --only 6DDB,6F55 --jobs 3
python emu_survey.py 304stock.bin drive-warm.txt $C/s-iacvf $T --only 6DEC --jobs 3 --car iacv=none
python emu_survey.py 304stock.bin $C/drive-afterstart.txt $C/s-afterstart $T --only 6197 --jobs 3 $AUTO
python emu_survey.py $C/cyltrim.bin drive-warm.txt $C/s-cyltrim $T --only 62C7 --jobs 3
python emu_survey.py $C/sl.bin drive-warm.txt $C/s-sl $T --only 64A9 --jobs 3
# Torque reduction: the P28 board holds P4.6 high, so these set-ups bypass the check at 0x4E29 in the code
# (trb1 level 1; trb2 levels 2+; trb3 the second retard curve; trb4, trb5 with knock retard above 7Fh).
python emu_survey.py $C/trb1.bin drive-warm.txt $C/s-trb1 $T --only 66EA,6706 --jobs 3
python emu_survey.py $C/trb2.bin drive-warm.txt $C/s-trb2 $T --only 66DC,66EA,67B6,67D1,67FD --jobs 3
python emu_survey.py $C/trb3.bin drive-warm.txt $C/s-trb3 $T --only 675E --jobs 3
python emu_survey.py $C/trb4.bin drive-warm.txt $C/s-trb4 $T --only 6732 --jobs 3 --car knock_sensor=no
python emu_survey.py $C/trb5.bin drive-warm.txt $C/s-trb5 $T --only 678A --jobs 3 --car knock_sensor=no
