* =====================================================================.
* 1020106 SPSS Lab 4 - Paired and one-sample t-tests (Barton & Peat, Ch 4).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch04\growth.sav.
* =====================================================================.

OUTPUT NEW NAME=week4.
GET FILE='D:\Lecture_SPSS\Ch04\growth.sav'.
DATASET NAME growth4 WINDOW=FRONT.

* ---- Part 2: differences 3 mo - 1 mo (Box 4.2).
COMPUTE diffwt=weight3m - weight1m.
COMPUTE diffleng=length3m - length1m.
COMPUTE diffhead=head3m - head1m.
VARIABLE LABELS diffwt 'Weight 3mo-1mo' /diffleng 'Length 3mo-1mo' /diffhead 'Head 3mo-1mo'.
FORMATS diffwt diffleng diffhead (F8.2).
VARIABLE LEVEL diffwt diffleng diffhead (SCALE).
EXECUTE.

* ---- Part 2: normality of the differences (Box 4.3 + Explore).
EXAMINE VARIABLES=diffwt diffleng diffhead
  /PLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES
  /CINTERVAL 95
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 3: paired t-test, 3 mo entered first (Box 4.4).
T-TEST PAIRS=weight3m length3m head3m WITH weight1m length1m head1m (PAIRED)
  /ES DISPLAY(TRUE) STANDARDIZER(SD)
  /CRITERIA=CI(.9500)
  /MISSING=ANALYSIS.

* ---- Part 5: Wilcoxon signed rank test, new dialog (Box 4.5).
NPTESTS
  /RELATED TEST(head1m head3m) WILCOXON
  /MISSING SCOPE=ANALYSIS USERMISSING=EXCLUDE
  /CRITERIA ALPHA=0.05 CILEVEL=95.

* ---- Part 5: Wilcoxon signed rank test, legacy dialog (ranks table).
NPAR TESTS
  /WILCOXON=head1m WITH head3m (PAIRED)
  /MISSING ANALYSIS.

* ---- Part 6: per cent change from baseline (Box 4.6).
COMPUTE perwt=(weight3m - weight1m)*100/weight1m.
COMPUTE perleng=(length3m - length1m)*100/length1m.
COMPUTE perhead=(head3m - head1m)*100/head1m.
VARIABLE LABELS perwt 'Percent change in weight' /perleng 'Percent change in length'
  /perhead 'Percent change in head'.
FORMATS perwt perleng perhead (F8.2).
VARIABLE LEVEL perwt perleng perhead (SCALE).
EXECUTE.

EXAMINE VARIABLES=perwt perleng perhead
  /PLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 7: one-sample t-test against 0 (Box 4.7).
T-TEST
  /TESTVAL=0
  /VARIABLES=perwt perleng perhead
  /ES DISPLAY(TRUE)
  /CRITERIA=CI(.95)
  /MISSING=ANALYSIS.

* ---- Part 8: two-sample t-test of per cent change by gender (Box 3.3).
T-TEST GROUPS=gender(1 2)
  /VARIABLES=perwt perleng perhead
  /ES DISPLAY(TRUE)
  /CRITERIA=CI(.95)
  /MISSING=ANALYSIS.

* ---- Part 9: one-sample t-test within each gender (Box 4.8).
SORT CASES BY gender.
SPLIT FILE SEPARATE BY gender.
T-TEST
  /TESTVAL=0
  /VARIABLES=perwt perleng perhead
  /CRITERIA=CI(.95)
  /MISSING=ANALYSIS.
SPLIT FILE OFF.

* ---- Part 9: summary means by gender (Box 4.9).
MEANS TABLES=weight1m length1m head1m weight3m length3m head3m perwt perleng perhead BY gender
  /CELLS=MEAN COUNT STDDEV.

* ---- Save and export.
SAVE OUTFILE='D:\Lecture_SPSS\Ch04\growth_ch4.sav' /COMPRESSED.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch04\week4_output.pdf'.
