; External knock retard for ROM 230 (P30-type program on the P28 board).
;
; A knock controller's 0-5 V output on connector D17 (the EGR lift sensor input, A/D channel 3)
; retards the ignition by a curve of input voltage. ROM 230 has EGR switched off, so nothing else
; acts on this input. Built by build.py; see the wiki page "External knock input".
;
; RAM used (unreferenced by the stock code, outside the countdown blocks):
;   2FCh  the input, top eight bits of the A/D reading (volts = byte x 5 / 256)
;   2FDh  the retard, byte / 4 degrees

        PRELOAD "../../P28-230.bin"

WINDOW  EQU     7A50h           ; open input window, A/D counts
CURVE   EQU     7A51h           ; 9 pairs: input byte (FFh down to 00h), retard byte
INPUT   EQU     2FCh
RETARD  EQU     2FDh

; Ignition sum (engine calculation, register bank 200h). Stock: LB A, off(243h) ; SUB er3, A.
; The knock retard 243h and this retard are subtracted together; A's high byte is still the
; zero left by the CLR A at 0F09h.
        ORG     0F0Ah
        CAL     ign_retard
        NOP

; Background loop (register bank 208h). Stock: LB A, ADCR5H ; STB A, 0bfh.
        ORG     3D64h
        CAL     read_input
        NOP

; Calibration.
        ORG     WINDOW
        DB      06h             ; 0.12 V
        ORG     CURVE
        DB      0FFh, 00h       ; 4.98 V
        DB      0E0h, 00h       ; 4.38 V
        DB      0C0h, 00h       ; 3.75 V
        DB      0A0h, 00h       ; 3.13 V
        DB      080h, 00h       ; 2.50 V
        DB      060h, 00h       ; 1.88 V
        DB      040h, 00h       ; 1.25 V
        DB      020h, 00h       ; 0.63 V
        DB      000h, 00h       ; 0 V (the last breakpoint must be 00h)

        ORG     7A70h
; The stock instructions this call replaces, then the input and its retard. With the input
; within WINDOW counts of the battery reading 0C3h (both are read off the same divider when
; nothing drives D17), the input is taken as open and the retard is 0.
read_input:
        LB      A, ADCR5H
        STB     A, 0bfh
        LB      A, ADCR3H
        STB     A, off(INPUT)
        SUBB    A, 0c3h
        JGE     ri_diff
        STB     A, r0
        CLRB    A
        SUBB    A, r0
ri_diff:
        STB     A, r0
        LCB     A, WINDOW
        CMPB    A, r0
        JGE     ri_open
        MOV     X1, #CURVE
        LB      A, off(INPUT)
        VCAL    0
        SJ      ri_store
ri_open:
        CLRB    A
ri_store:
        STB     A, off(RETARD)
        LB      A, 0bfh
        RT

ign_retard:
        LB      A, off(243h)
        ADDB    A, off(RETARD)
        JGE     ig_sum
        LB      A, #0FFh
ig_sum:
        SUB     er3, A
        RT
