* =====================================================================.
* 1020106 SPSS Lab 9 - Risk statistics (Barton & Peat, ch 9).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch09\asthma.sav.
* =====================================================================.

OUTPUT NEW NAME=week9.
GET FILE='D:\Lecture_SPSS\Ch09\asthma.sav'.
DATASET NAME asthma9 WINDOW=FRONT.

* ---- Part 1: unadjusted odds ratios (Box 9.1).
CROSSTABS /TABLES=hdm infect gender BY asthma
  /STATISTICS=CHISQ RISK
  /CELLS=COUNT ROW
  /COUNT ROUND CELL.

* ---- Part 2: reverse coding of HDM allergy (9.4, 9.6.4 option 1).
RECODE hdm (2=1) (1=2) INTO hdm2.
VARIABLE LABELS hdm2 'Allergy to HDM - recoded'.
VALUE LABELS hdm2 1 'Allergy' 2 'No allergy'.
FORMATS hdm2 (F1.0).
EXECUTE.
CROSSTABS /TABLES=hdm2 BY asthma
  /STATISTICS=CHISQ RISK
  /CELLS=COUNT ROW
  /COUNT ROUND CELL.

* ---- Part 3: sequential binary logistic regression (Box 9.3).
LOGISTIC REGRESSION VARIABLES asthma
  /METHOD=ENTER hdm
  /METHOD=ENTER infect
  /PRINT=CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).
LOGISTIC REGRESSION VARIABLES asthma
  /METHOD=ENTER hdm infect
  /METHOD=ENTER gender
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).

* ---- Part 4: confounding - risk factors by gender (9.5.6).
CROSSTABS /TABLES=hdm infect BY gender
  /STATISTICS=CHISQ
  /CELLS=COUNT COLUMN
  /COUNT ROUND CELL.

* ---- Part 5: same final model with indicator coding (first = reference).
LOGISTIC REGRESSION VARIABLES asthma
  /METHOD=ENTER hdm infect gender
  /CONTRAST (hdm)=Indicator(1)
  /CONTRAST (infect)=Indicator(1)
  /CONTRAST (gender)=Indicator(1)
  /PRINT=CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).

* ---- Part 6: relative risk and NNEH - outcome by exposure, column %.
CROSSTABS /TABLES=asthma BY hdm infect
  /CELLS=COUNT COLUMN
  /COUNT ROUND CELL.

SAVE OUTFILE='D:\Lecture_SPSS\Ch09\asthma_ch9.sav' /COMPRESSED.
OUTPUT EXPORT /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch09\week9_output.pdf'.
