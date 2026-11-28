* =====================================================================.
* 1020106 SPSS Lab 8 - Rates and proportions (Barton & Peat, ch 8).
* Run: Run -> All.  Needs surgery.sav, therapy.sav, health-camp.sav
* in D:\Lecture_SPSS\Ch08.
* =====================================================================.

OUTPUT NEW NAME=week8.
GET FILE='D:\Lecture_SPSS\Ch08\surgery.sav'.
DATASET NAME surgery8 WINDOW=FRONT.

* ---- Part 1: recode string variables (Box 1.9) and frequencies (Box 8.1).
RECODE gender ('M'=1) ('F'=2) INTO gender2.
RECODE place ('L'=1) ('R'=2) ('O'=3) INTO place2.
RECODE place ('L'=1) ('R'=2) ('O'=2) INTO place3.
VARIABLE LABELS gender2 'Gender recoded' place2 'Place of birth (recoded)'
  place3 'Place of birth (binary)'.
VALUE LABELS gender2 1 'Male' 2 'Female'
  /place2 1 'Local' 2 'Regional' 3 'Overseas'
  /place3 1 'Local' 2 'Regional or overseas'.
FORMATS gender2 place2 place3 (F1.0).
EXECUTE.
FREQUENCIES VARIABLES=prematur gender2 place2 place3
  /BARCHART FREQ /ORDER=ANALYSIS.

* ---- Part 2: 2x2 gender by prematurity (Box 8.3).
CROSSTABS /TABLES=gender2 BY prematur
  /STATISTICS=CHISQ
  /CELLS=COUNT EXPECTED ROW
  /COUNT ROUND CELL.

* ---- Part 3: 3x2 place of birth by prematurity, asymptotic and Monte Carlo.
CROSSTABS /TABLES=place2 BY prematur
  /STATISTICS=CHISQ
  /CELLS=COUNT EXPECTED ROW
  /COUNT ROUND CELL.
SET RNG=MC SEED=624387341.
CROSSTABS /TABLES=place2 BY prematur
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW
  /COUNT ROUND CELL
  /METHOD=MC CIN(95) SAMPLES(10000).
CROSSTABS /TABLES=place2 BY prematur
  /STATISTICS=CHISQ
  /CELLS=COUNT
  /COUNT ROUND CELL
  /METHOD=EXACT TIMER(5).

* ---- Part 3: combine small cells into binary place (8.8).
CROSSTABS /TABLES=place3 BY prematur
  /STATISTICS=CHISQ
  /CELLS=COUNT EXPECTED ROW
  /COUNT ROUND CELL.

* ---- Part 4: 2x3 prematurity by procedure (8.10).
CROSSTABS /TABLES=prematur BY surgery
  /STATISTICS=CHISQ
  /CELLS=COUNT EXPECTED ROW COLUMN
  /COUNT ROUND CELL.

* ---- Part 4: pairwise 2x2 tables of procedure by prematurity.
TEMPORARY.
SELECT IF (surgery = 1 OR surgery = 2).
CROSSTABS /TABLES=surgery BY prematur /STATISTICS=CHISQ /CELLS=COUNT ROW.
TEMPORARY.
SELECT IF (surgery = 1 OR surgery = 3).
CROSSTABS /TABLES=surgery BY prematur /STATISTICS=CHISQ /CELLS=COUNT ROW.
TEMPORARY.
SELECT IF (surgery = 2 OR surgery = 3).
CROSSTABS /TABLES=surgery BY prematur /STATISTICS=CHISQ /CELLS=COUNT ROW.

* ---- Part 5: length of stay quintiles (Box 8.6, same cutpoints as Visual Binning).
FREQUENCIES VARIABLES=lengthst /FORMAT=NOTABLE
  /PERCENTILES=20 40 60 80 /STATISTICS=MEDIAN MIN MAX.
RECODE lengthst (LOWEST THRU 19=1) (19 THRU 22=2) (22 THRU 30=3)
  (30 THRU 44=4) (44 THRU HIGHEST=5) INTO losq.
VARIABLE LABELS losq 'Length of stay quintiles'.
VALUE LABELS losq 1 '<= 19' 2 '20 - 22' 3 '23 - 30' 4 '31 - 44' 5 '45+'.
FORMATS losq (F1.0).
VARIABLE LEVEL losq (ORDINAL).
EXECUTE.
FREQUENCIES VARIABLES=losq.
CROSSTABS /TABLES=surgery BY losq
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW
  /COUNT ROUND CELL.

* ---- Part 6: chi-square trend test, infection by LOS quintile (8.12, Box 8.7).
CROSSTABS /TABLES=losq BY infect
  /STATISTICS=CHISQ
  /CELLS=COUNT EXPECTED ROW
  /COUNT ROUND CELL.
GRAPH /BAR(GROUPED)=PCT BY infect BY losq.

SAVE OUTFILE='D:\Lecture_SPSS\Ch08\surgery_ch8.sav' /COMPRESSED.

* ---- Part 7: number needed to treat (8.13).
GET FILE='D:\Lecture_SPSS\Ch08\therapy.sav'.
DATASET NAME therapy8 WINDOW=FRONT.
CROSSTABS /TABLES=outcome1 outcome2 outcome3 BY group
  /STATISTICS=CHISQ
  /CELLS=COUNT EXPECTED COLUMN
  /COUNT ROUND CELL.

* ---- Part 8: paired data, McNemar's test (Box 8.9).
GET FILE='D:\Lecture_SPSS\Ch08\health-camp.sav'.
DATASET NAME camp8 WINDOW=FRONT.
CROSSTABS /TABLES=before BY after
  /STATISTICS=MCNEMAR
  /CELLS=COUNT TOTAL
  /COUNT ROUND CELL.
CROSSTABS /TABLES=before2 BY after2
  /STATISTICS=MCNEMAR
  /CELLS=COUNT TOTAL
  /COUNT ROUND CELL.

OUTPUT EXPORT /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch08\week8_output.pdf'.
