* =====================================================================.
* 1020106 SPSS Lab 10 - Reliability and agreement (Barton & Peat, ch 10).
* Run: Run -> All.  Needs questionnaires.sav and observer-weights.sav
* in D:\Lecture_SPSS\Ch10.
* =====================================================================.

OUTPUT NEW NAME=week10.
GET FILE='D:\Lecture_SPSS\Ch10\questionnaires.sav'.
DATASET NAME quest10 WINDOW=FRONT.

* ---- Part 1: test-retest reliability, Cohen's kappa (Box 10.2).
CROSSTABS /TABLES=time1a BY time1b /time2a BY time2b /time3a BY time3b
  /STATISTICS=KAPPA MCNEMAR
  /CELLS=COUNT TOTAL
  /COUNT ROUND CELL.

* ---- Part 2: intra-class correlation (Box 10.3) - four ICC models.
GET FILE='D:\Lecture_SPSS\Ch10\observer-weights.sav'.
DATASET NAME obs10 WINDOW=FRONT.
DESCRIPTIVES VARIABLES=weight1 weight2 /STATISTICS=MEAN STDDEV MIN MAX.
RELIABILITY /VARIABLES=weight1 weight2
  /SCALE('Weight') ALL /MODEL=ALPHA
  /ICC=MODEL(MIXED) TYPE(ABSOLUTE) CIN=95 TESTVAL=0.
RELIABILITY /VARIABLES=weight1 weight2
  /SCALE('Weight') ALL /MODEL=ALPHA
  /ICC=MODEL(MIXED) TYPE(CONSISTENCY) CIN=95 TESTVAL=0.
RELIABILITY /VARIABLES=weight1 weight2
  /SCALE('Weight') ALL /MODEL=ALPHA
  /ICC=MODEL(RANDOM) TYPE(ABSOLUTE) CIN=95 TESTVAL=0.
RELIABILITY /VARIABLES=weight1 weight2
  /SCALE('Weight') ALL /MODEL=ALPHA
  /ICC=MODEL(ONEWAY) CIN=95 TESTVAL=0.

* ---- Part 3: agreement - means, differences, limits of agreement (10.5).
COMPUTE wmean = MEAN(weight1, weight2).
COMPUTE wdiff = weight1 - weight2.
VARIABLE LABELS wmean 'Mean of observer 1 and 2 (kg)'
  wdiff 'Difference: observer 1 - observer 2 (kg)'.
EXECUTE.
DESCRIPTIVES VARIABLES=wdiff wmean /STATISTICS=MEAN STDDEV MIN MAX.
EXAMINE VARIABLES=wdiff
  /PLOT NONE /STATISTICS DESCRIPTIVES /MISSING LISTWISE /NOTOTAL.

* ---- Part 3: Pearson r is not agreement; paired t-test for bias.
CORRELATIONS /VARIABLES=weight1 weight2 /PRINT=TWOTAIL NOSIG.
T-TEST PAIRS=weight1 WITH weight2 (PAIRED) /CRITERIA=CI(.95).
GRAPH /SCATTERPLOT(BIVAR)=weight1 WITH weight2.

* ---- Part 4: differences-vs-means (Bland-Altman) plot.
GGRAPH /GRAPHDATASET NAME="ba" VARIABLES=wmean wdiff MISSING=LISTWISE
  /GRAPHSPEC SOURCE=INLINE.
BEGIN GPL
  SOURCE: s=userSource(id("ba"))
  DATA: wmean=col(source(s), name("wmean"))
  DATA: wdiff=col(source(s), name("wdiff"))
  GUIDE: axis(dim(1), label("Mean: observer 1 and observer 2 (kg)"))
  GUIDE: axis(dim(2), label("Difference: observer 1 - observer 2 (kg)"))
  SCALE: linear(dim(2), min(-0.3), max(0.3))
  ELEMENT: point(position(wmean*wdiff))
  GUIDE: form.line(position(*, 0.0125))
  GUIDE: form.line(position(*, -0.1206))
  GUIDE: form.line(position(*, 0.1456))
  GUIDE: form.line(position(*, 0))
END GPL.

* ---- Part 4: systematic bias with size of measurement.
NONPAR CORR /VARIABLES=wdiff wmean /PRINT=KENDALL TWOTAIL NOSIG.

SAVE OUTFILE='D:\Lecture_SPSS\Ch10\observer_ch10.sav' /COMPRESSED.
OUTPUT EXPORT /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch10\week10_output.pdf'.
