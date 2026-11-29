# Coverage surveys of the tables no earlier set-up read (run from the repository root).
C=build/emu/cover
T="obd1-p30.maps.toml obd1-p30.extra.toml obd1-p30.auto.toml"
AUTO="--car board_gearbox=automatic --car gearbox=automatic"
python emu_survey.py $C/egr1.bin $C/drive-egr.txt $C/s-egr $T --only 641C,6420,71D6,73DE,75DC,6417 --jobs 3 $AUTO --car egr=no
python emu_survey.py $C/egrtest.bin $C/drive-egr.txt $C/s-egrtest $T --only 640B --jobs 3 $AUTO --car egr=no
python emu_survey.py $C/tr1.bin drive-warm.txt $C/s-tr1 $T --only 656E --jobs 3
python emu_survey.py $C/tr2.bin drive-warm.txt $C/s-tr2 $T --only 65C6,65E1,660D,6548 --jobs 3
python emu_survey.py $C/tr3.bin drive-warm.txt $C/s-tr3 $T --only 659A --jobs 3
python emu_survey.py $C/noeld.bin drive-warm.txt $C/s-noeld $T --only 67D2,67DE,6820,6832 --jobs 3
python emu_survey.py $C/kn2.bin drive-warm.txt $C/s-kn2 $T --only 6B34,6176 --jobs 3 --car knock_sensor=no
python emu_survey.py $C/kn3.bin drive-warm.txt $C/s-kn3 $T --only 6B48 --jobs 3 --car knock_sensor=no
python emu_survey.py $C/kn4.bin drive-warm.txt $C/s-kn4 $T --only 616A --jobs 3 --car knock_sensor=no
python emu_survey.py P28-230.bin $C/drive-stall.txt $C/s-stall $T --only 6B07 --jobs 3 $AUTO
python emu_survey.py P28-230.bin $C/drive-ectfault.txt $C/s-ectf $T --only 6B1F --jobs 3
python emu_survey.py P28-230.bin drive-warm.txt $C/s-startup $T --only 6C5C --jobs 3
