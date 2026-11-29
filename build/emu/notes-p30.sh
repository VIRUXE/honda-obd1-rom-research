# The emulator notes of the P30 type: every survey and every profile recorded so far.
python emu_notes.py obd1-p30.emu.toml build/230.asm 6000 764A \
  --effects warm=build/emu/warm/effects.tsv cold=build/emu/cold/effects.tsv automatic=build/emu/auto/effects.tsv "second warm=build/emu/warm2/effects.tsv" \
  --profile normal=build/emu/warm-pc.csv normal=build/emu/warm2-pc.csv "in the cold drive=build/emu/cold-pc.csv" \
  "with the automatic gearbox=build/emu/auto-pc.csv" "with the automatic gearbox=build/emu/autocold-pc.csv" \
  "with EGR switched on=build/emu/egr-pc.csv" "with the knock sensor switched on=build/emu/knock-pc.csv" \
  "without an electrical load detector=build/emu/noeld-pc.csv" "with the shift-up indicator switched on=build/emu/shift-pc.csv" \
  "in test mode=build/emu/testmode-pc.csv"
