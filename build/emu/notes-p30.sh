# The emulator notes of the P30 type: every survey and every profile recorded so far.
# The set-ups under build/emu/cover reach the tables no plain drive reads (build/emu/cover/surveys.sh).
C=build/emu/cover
python emu_notes.py obd1-p30.emu.toml build/230.asm 6000 764A \
  --effects warm=build/emu/warm/effects.tsv cold=build/emu/cold/effects.tsv automatic=build/emu/auto/effects.tsv "second warm=build/emu/warm2/effects.tsv" \
  "EGR set-up=$C/s-egr/effects.tsv" "EGR test-command set-up=$C/s-egrtest/effects.tsv" \
  "torque reduction set-up=$C/s-tr1/effects.tsv" "torque reduction level-2 set-up=$C/s-tr2/effects.tsv" \
  "torque reduction and knock failsafe set-up=$C/s-tr3/effects.tsv" "no-ELD strap set-up=$C/s-noeld/effects.tsv" \
  "knock failsafe set-up=$C/s-kn2/effects.tsv" "knock failsafe set-up without VTEC=$C/s-kn3/effects.tsv" \
  "knock failsafe set-up, low-cam table raised=$C/s-kn4/effects.tsv" "stall=$C/s-stall/effects.tsv" \
  "coolant fault=$C/s-ectf/effects.tsv" "start-up=$C/s-startup/effects.tsv" \
  --profile normal=build/emu/warm-pc.csv normal=build/emu/warm2-pc.csv "in the cold drive=build/emu/cold-pc.csv" \
  "with the automatic gearbox=build/emu/auto-pc.csv" "with the automatic gearbox=build/emu/autocold-pc.csv" \
  "with EGR switched on=build/emu/egr-pc.csv" "with the knock sensor switched on=build/emu/knock-pc.csv" \
  "without an electrical load detector=build/emu/noeld-pc.csv" "with the shift-up indicator switched on=build/emu/shift-pc.csv" \
  "in test mode=build/emu/testmode-pc.csv" \
  "with EGR switched on and its thresholds in the code opened=$C/egr1-pc.csv" "with the EGR test command forced=$C/egrtest-pc.csv" \
  "with the torque reduction input switched on=$C/tr1-pc.csv" "with torque reduction requested at level 2=$C/tr2-pc.csv" \
  "with torque reduction and the knock failsafe=$C/tr3-pc.csv" "with the no-ELD strap set=$C/noeld-pc.csv" \
  "with the knock sensor on and no knock board=$C/kn2-pc.csv" "with the knock sensor on, no knock board and VTEC off=$C/kn3-pc.csv" \
  "with the knock sensor on, no knock board and the low-cam failsafe table raised=$C/kn4-pc.csv" \
  "in a stall test at part throttle=$C/stall-pc.csv" "with a coolant sensor fault=$C/ectf-pc.csv" \
  "with a serial tester reading RAM through the list=$C/serial-pc.csv" \
  --read-by 6C5C=2511 6B5C=0222 6B56=0222
