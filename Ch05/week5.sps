* =====================================================================.
* 1020106 SPSS Lab 5 - One-way analysis of variance (Barton & Peat, Ch 5).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch05\weights.sav.
* =====================================================================.

OUTPUT NEW NAME=week5.
GET FILE='D:\Lecture_SPSS\Ch05\weights.sav'.
DATASET NAME weights5 WINDOW=FRONT.

* ---- Part 2: cell sizes (Box 1.7).
FREQUENCIES VARIABLES=parity.

* ---- Part 2: normality and outliers in each group (Box 2.2).
EXAMINE VARIABLES=weight BY parity
  /PLOT BOXPLOT HISTOGRAM NPPLOT
  /COMPARE GROUPS
  /STATISTICS DESCRIPTIVES
  /CINTERVAL 95
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 3-6: one-way ANOVA, Levene, Welch, post-hoc, means plot,
* ---- linear trend (Box 5.2 + Polynomial contrast).
ONEWAY weight BY parity
  /POLYNOMIAL=1
  /STATISTICS DESCRIPTIVES HOMOGENEITY WELCH
  /PLOT MEANS
  /MISSING ANALYSIS
  /POSTHOC=LSD BONFERRONI DUNCAN GH ALPHA(0.05).

* ---- Part 4: eta squared from Means (section 5.4).
MEANS TABLES=weight BY parity
  /CELLS=MEAN COUNT STDDEV
  /STATISTICS=ANOVA.

* ---- Part 7: residuals of the model (section 5.11).
UNIANOVA weight BY parity
  /METHOD=SSTYPE(3)
  /SAVE=ZRESID
  /PRINT=ETASQ HOMOGENEITY
  /CRITERIA=ALPHA(.05)
  /DESIGN=parity.

EXAMINE VARIABLES=ZRE_1
  /PLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES EXTREME
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 8: two groups - F equals t squared.
ONEWAY weight BY gender
  /STATISTICS DESCRIPTIVES.
T-TEST GROUPS=gender(1 2)
  /VARIABLES=weight
  /CRITERIA=CI(.95).

* ---- Save and export.
SAVE OUTFILE='D:\Lecture_SPSS\Ch05\weights_ch5.sav' /COMPRESSED.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch05\week5_output.pdf'.
