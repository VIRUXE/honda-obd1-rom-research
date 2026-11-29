# The emulator notes of the P28 type (304 image): its four surveys (build/emu/survey-p28.sh), the
# surveys of the set-ups under build/emu/cover-p28 that reach the tables no plain drive reads
# (build/emu/cover-p28/surveys.sh, setups.txt), and the instruction profiles of all of them.
C=build/emu/cover-p28
python emu_notes.py obd1-p28.emu.toml build/304stock.asm 60E5 77A8 \
  --effects warm=build/emu/p28-warm/effects.tsv cold=build/emu/p28-cold/effects.tsv automatic=build/emu/p28-auto/effects.tsv "second warm=build/emu/p28-warm2/effects.tsv" \
  "test-mode set-up=$C/s-tm/effects.tsv" "EGR set-up=$C/s-egr/effects.tsv" "lock-up slip=$C/s-lockup/effects.tsv" \
  "A/C=$C/s-acm/effects.tsv" "automatic A/C=$C/s-aca/effects.tsv" "no-ELD set-up=$C/s-noeld/effects.tsv" \
  "shift-up indicator set-up=$C/s-shift/effects.tsv" "knock failsafe set-up=$C/s-kn1/effects.tsv" \
  "knock failsafe set-up without VTEC=$C/s-kn2/effects.tsv" "stall=$C/s-stall/effects.tsv" "coolant fault=$C/s-ectf/effects.tsv" \
  "idle valve fault=$C/s-iacvf/effects.tsv" "in-gear start=$C/s-afterstart/effects.tsv" \
  "cylinder trim set-up=$C/s-cyltrim/effects.tsv" "speed limiter set-up=$C/s-sl/effects.tsv" \
  "torque reduction set-up with the P4.6 check bypassed=$C/s-trb1/effects.tsv" \
  "torque reduction level-2 set-up with the P4.6 check bypassed=$C/s-trb2/effects.tsv" \
  "second retard curve set-up with the P4.6 check bypassed=$C/s-trb3/effects.tsv" \
  "torque reduction and high knock retard set-up=$C/s-trb4/effects.tsv" \
  "second retard curve and high knock retard set-up=$C/s-trb5/effects.tsv" \
  "A/T shift set-up=$C/s-atshift/effects.tsv" \
  --profile normal=build/emu/p28warm-pc.csv normal=build/emu/p28warm2-pc.csv "in the cold drive=build/emu/p28cold-pc.csv" \
  "with the automatic gearbox=build/emu/p28auto-pc.csv" \
  "in test mode=$C/tm-pc.csv" "with EGR switched on and its thresholds in the code opened (an automatic)=$C/egr-pc.csv" \
  "with the lock-up clutch on and the throttle swept through its slip window=$C/lockup-pc.csv" \
  "with the A/C on through a lift-off and back to idle=$C/acm-pc.csv" \
  "with the automatic gearbox and the A/C on in gear=$C/aca-pc.csv" \
  "without an electrical load detector=$C/noeld-pc.csv" "with the shift-up indicator switched on=$C/shift-pc.csv" \
  "with knock control on, no knock board and the failsafe tables filled=$C/kn1-pc.csv" \
  "with knock control on, no knock board, the failsafe tables filled and VTEC off=$C/kn2-pc.csv" \
  "in a stall test at part throttle=$C/stall-pc.csv" "with a coolant sensor fault=$C/ectf-pc.csv" \
  "with the idle valve unplugged=$C/iacvf-pc.csv" "with the automatic put in gear straight after the start=$C/afterstart-pc.csv" \
  "with the individual cylinder fuel trim switched on=$C/cyltrim-pc.csv" \
  "with the speed limiter switched on, its thresholds in the code opened and its gear rows set to 80h=$C/sl-pc.csv" \
  "with the torque reduction input switched on and its thresholds in the code opened=$C/tr1-pc.csv" \
  "with a serial tester reading RAM through the list=$C/serial-pc.csv" \
  "with torque reduction requested and the P4.6 check bypassed in the code=$C/trb1-pc.csv" \
  "with torque reduction requested at level 2 and the P4.6 check bypassed=$C/trb2-pc.csv" \
  "with the second retard curve chosen and the P4.6 check bypassed=$C/trb3-pc.csv" \
  "with the P4.6 check bypassed and a knock retard above 7Fh=$C/trb4-pc.csv" \
  "with the second retard curve, the P4.6 check bypassed and a knock retard above 7Fh=$C/trb5-pc.csv" \
  "with the A/T controller option on, its arming opened in the code and shifts signalled on the D4 and D3 lines=$C/at/at-shift-pc.csv" \
  --read-by 6F18=2817 6E18=0238 6732=0D5B 678A=0D5B
