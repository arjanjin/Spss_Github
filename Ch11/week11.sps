* =====================================================================.
* 1020106 SPSS Lab 11 - Diagnostic statistics (Barton & Peat, ch 11).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch11\xray.sav.
* =====================================================================.

OUTPUT NEW NAME=week11.
GET FILE='D:\Lecture_SPSS\Ch11\xray.sav'.
DATASET NAME xray11 WINDOW=FRONT.

* ---- Part 1: PPV/NPV (row %) and sensitivity/specificity (column %) - Box 11.1.
CROSSTABS /TABLES=xray BY fracture
  /CELLS=COUNT ROW COLUMN TOTAL
  /COUNT ROUND CELL.

* ---- Part 2: distribution of the three tests by disease status (Box 11.5).
FREQUENCIES VARIABLES=disease.
GRAPH /SCATTERPLOT(BIVAR)=disease WITH test1.
GRAPH /SCATTERPLOT(BIVAR)=disease WITH test2.
GRAPH /SCATTERPLOT(BIVAR)=disease WITH test3.
MEANS TABLES=test1 test2 test3 BY disease
  /CELLS=MEAN COUNT STDDEV MEDIAN MIN MAX.

* ---- Part 3: ROC curves for the three tests (Box 11.6).
ROC test1 test2 test3 BY disease (1)
  /PLOT=CURVE(REFERENCE)
  /PRINT=SE
  /CRITERIA=CUTOFF(INCLUDE) TESTPOS(LARGE) DISTRIBUTION(FREE) CIN(95)
  /MISSING=EXCLUDE.

* ---- Part 4: coordinates of the ROC curve for BiochemC (11.5.2).
ROC test3 BY disease (1)
  /PLOT=CURVE(REFERENCE)
  /PRINT=SE COORDINATES
  /CRITERIA=CUTOFF(INCLUDE) TESTPOS(LARGE) DISTRIBUTION(FREE) CIN(95)
  /MISSING=EXCLUDE.

* ---- Part 5: 2x2 tables at the three chosen BiochemC cut-off points.
* (test positive when BiochemC >= cut-off, as in the ROC coordinates).
RECODE test3 (15.75 THRU HIGHEST=1) (ELSE=2) INTO screen.
RECODE test3 (24.8 THRU HIGHEST=1) (ELSE=2) INTO optimal.
RECODE test3 (38.5 THRU HIGHEST=1) (ELSE=2) INTO diagnos.
VARIABLE LABELS screen 'BiochemC >= 15.75 (screening)'
  optimal 'BiochemC >= 24.8 (optimal)' diagnos 'BiochemC >= 38.5 (diagnostic)'.
VALUE LABELS screen optimal diagnos 1 'Test positive' 2 'Test negative'.
FORMATS screen optimal diagnos (F1.0).
EXECUTE.
CROSSTABS /TABLES=screen optimal diagnos BY disease
  /CELLS=COUNT COLUMN
  /COUNT ROUND CELL.

SAVE OUTFILE='D:\Lecture_SPSS\Ch11\xray_ch11.sav' /COMPRESSED.
OUTPUT EXPORT /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch11\week11_output.pdf'.
