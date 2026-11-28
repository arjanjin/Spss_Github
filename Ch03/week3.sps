* =====================================================================.
* 1020106 SPSS Lab 3 - Comparing two independent samples (Barton & Peat, Ch 3).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch03\babies.sav
*                    and D:\Lecture_SPSS\Ch02\surgery_ch2.sav.
* =====================================================================.

OUTPUT NEW NAME=week3.

* ===== A. babies.sav : two-sample t-test ==============================.
GET FILE='D:\Lecture_SPSS\Ch03\babies.sav'.
DATASET NAME babies3 WINDOW=FRONT.

* ---- Part 2-3: Explore by gender (Box 3.2).
EXAMINE VARIABLES=bweight blength bheadcir BY gender
  /PLOT BOXPLOT HISTOGRAM NPPLOT
  /COMPARE GROUPS
  /STATISTICS DESCRIPTIVES EXTREME
  /CINTERVAL 95
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 5: independent-samples t-test with effect sizes (Box 3.3).
T-TEST GROUPS=gender(1 2)
  /MISSING=ANALYSIS
  /VARIABLES=bweight blength bheadcir
  /ES DISPLAY(TRUE)
  /CRITERIA=CI(.95).

* ---- Part 7: dot plot with 95% CI error bars (Box 3.4).
GRAPH /ERRORBAR(CI 95)=bheadcir BY gender.

* ===== B. surgery_ch2.sav : Mann-Whitney U ===========================.
GET FILE='D:\Lecture_SPSS\Ch02\surgery_ch2.sav'.
DATASET NAME surg3 WINDOW=FRONT.

* ---- Part 8.1: Explore length of stay by infection.
EXAMINE VARIABLES=lengthst BY infect
  /PLOT BOXPLOT HISTOGRAM NPPLOT
  /COMPARE GROUPS
  /STATISTICS DESCRIPTIVES
  /CINTERVAL 95
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 8.2: exact quartiles by group.
SORT CASES BY infect.
SPLIT FILE LAYERED BY infect.
FREQUENCIES VARIABLES=lengthst
  /FORMAT=NOTABLE
  /PERCENTILES=25 50 75.
SPLIT FILE OFF.

* ---- Part 8.3: Mann-Whitney U, new dialog (Box 3.8).
NPTESTS
  /INDEPENDENT TEST (lengthst) GROUP (infect) MANN_WHITNEY
  /MISSING SCOPE=ANALYSIS USERMISSING=EXCLUDE
  /CRITERIA ALPHA=0.05 CILEVEL=95.

* ---- Part 8.4: Mann-Whitney U, legacy dialog (ranks table).
NPAR TESTS
  /M-W= lengthst BY infect(1 2)
  /MISSING ANALYSIS.

* ---- Export.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch03\week3_output.pdf'.
