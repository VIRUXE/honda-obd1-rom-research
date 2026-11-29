# The emulator notes of the P28 type (304 image): its four surveys (build/emu/survey-p28.sh) and
# the instruction profiles of the same drives.
python emu_notes.py obd1-p28.emu.toml build/304stock.asm 60E5 77A8 \
  --effects warm=build/emu/p28-warm/effects.tsv cold=build/emu/p28-cold/effects.tsv automatic=build/emu/p28-auto/effects.tsv "second warm=build/emu/p28-warm2/effects.tsv" \
  --profile normal=build/emu/p28warm-pc.csv normal=build/emu/p28warm2-pc.csv "in the cold drive=build/emu/p28cold-pc.csv" \
  "with the automatic gearbox=build/emu/p28auto-pc.csv"
