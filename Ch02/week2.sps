* =====================================================================.
* 1020106 SPSS Lab 2 - Descriptive statistics (Barton & Peat, Ch 2).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch01\surgery_clean.sav.
* =====================================================================.

OUTPUT NEW NAME=week2.
GET FILE='D:\Lecture_SPSS\Ch01\surgery_clean.sav'.
DATASET NAME week2 WINDOW=FRONT.

* ---- Part 2, 6.1, 7: Explore with pairwise missing (Box 2.2).
EXAMINE VARIABLES=birthwt gestatio lengthst
  /PLOT BOXPLOT HISTOGRAM NPPLOT
  /COMPARE GROUPS
  /STATISTICS DESCRIPTIVES EXTREME
  /CINTERVAL 95
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 2.2: listwise N - see Valid N (listwise).
DESCRIPTIVES VARIABLES=birthwt gestatio lengthst
  /STATISTICS=MEAN STDDEV MIN MAX.

* ---- Part 6.3: one-sample K-S test (Box 2.3).
* Newer SPSS applies Lilliefors correction by Monte Carlo:
* Sig. for birth weight varies slightly between runs (about .12-.14).
NPTESTS
  /ONESAMPLE TEST (birthwt gestatio lengthst) KOLMOGOROV_SMIRNOV(NORMAL=SAMPLE)
  /MISSING SCOPE=ANALYSIS USERMISSING=EXCLUDE
  /CRITERIA ALPHA=0.05 CILEVEL=95.

* ---- Part 6.3 (compare): legacy one-sample K-S (also Lilliefors-corrected).
NPAR TESTS
  /K-S(NORMAL)=birthwt gestatio lengthst
  /MISSING ANALYSIS.

* ---- Part 10.1: exact quartiles of length of stay.
FREQUENCIES VARIABLES=lengthst
  /FORMAT=NOTABLE
  /PERCENTILES=25 50 75.

* ---- Part 9: log transformation (Box 2.4).
COMPUTE los2=LG10(lengthst).
VARIABLE LABELS los2 'Log length of stay'.
FORMATS los2 (F8.3).
VARIABLE LEVEL los2 (SCALE).
EXECUTE.

EXAMINE VARIABLES=los2
  /PLOT BOXPLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES EXTREME
  /CINTERVAL 95
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Save and export.
SAVE OUTFILE='D:\Lecture_SPSS\Ch02\surgery_ch2.sav' /COMPRESSED.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch02\week2_output.pdf'.
