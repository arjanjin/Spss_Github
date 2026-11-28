* =====================================================================.
* 1020106 SPSS Lab 6 - Analyses of longitudinal data (Barton & Peat, Ch 6).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch06\BMD_study_wide_file.sav.
* =====================================================================.

OUTPUT NEW NAME=week6.
GET FILE='D:\Lecture_SPSS\Ch06\BMD_study_wide_file.sav'.
DATASET NAME bmdwide WINDOW=FRONT.

* ---- Part 1: cell sizes, boxplots and outliers at each time point.
FREQUENCIES VARIABLES=Group.
EXAMINE VARIABLES=BMD.1 BMD.2 BMD.3 BY Group
  /PLOT BOXPLOT NPPLOT
  /COMPARE GROUPS
  /STATISTICS DESCRIPTIVES EXTREME
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 2-4: repeated measures ANOVA (Box 6.2) + simple effects.
GLM BMD.1 BMD.2 BMD.3 BY Group
  /WSFACTOR=Time 3 Polynomial
  /METHOD=SSTYPE(3)
  /PLOT=PROFILE(Time*Group)
  /SAVE=ZRESID
  /EMMEANS=TABLES(Group) COMPARE ADJ(BONFERRONI)
  /EMMEANS=TABLES(Time) COMPARE ADJ(BONFERRONI)
  /EMMEANS=TABLES(Group*Time) COMPARE(Group) ADJ(LSD)
  /EMMEANS=TABLES(Group*Time) COMPARE(Time) ADJ(BONFERRONI)
  /PRINT=ETASQ HOMOGENEITY
  /CRITERIA=ALPHA(.05)
  /WSDESIGN=Time
  /DESIGN=Group.

EXAMINE VARIABLES=ZRE_1 ZRE_2 ZRE_3
  /PLOT HISTOGRAM
  /STATISTICS DESCRIPTIVES EXTREME
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 5: restructure wide -> long (Box 6.4).
VARSTOCASES
  /MAKE BMD FROM BMD.1 BMD.2 BMD.3
  /INDEX=Time(3)
  /KEEP=ID Group
  /NULL=KEEP.
VARIABLE LABELS BMD 'Bone mineral density' Time 'Time'.
VALUE LABELS Time 1 'Baseline' 2 '6 months' 3 '1 year'.
VARIABLE LEVEL Time (ORDINAL) /BMD (SCALE).
DATASET NAME bmdlong WINDOW=FRONT.
DESCRIPTIVES VARIABLES=BMD ID.

* ---- Part 5: error bar graph (Box 6.5).
GRAPH /ERRORBAR(CI 95)=BMD BY Time BY Group.

* ---- Part 6-8: linear mixed model, unstructured covariance, ML (Box 6.6).
MIXED BMD BY Group Time
  /CRITERIA=CIN(95) MXITER(100) MXSTEP(10) SCORING(1) SINGULAR(0.000000000001)
    HCONVERGE(0, ABSOLUTE) LCONVERGE(0, ABSOLUTE) PCONVERGE(0.000001, ABSOLUTE)
  /FIXED=Group Time Group*Time | SSTYPE(3)
  /METHOD=ML
  /PRINT=SOLUTION TESTCOV
  /REPEATED=Time | SUBJECT(ID) COVTYPE(UN)
  /EMMEANS=TABLES(Group)
  /EMMEANS=TABLES(Time)
  /EMMEANS=TABLES(Group*Time) COMPARE(Group) ADJ(LSD)
  /SAVE=RESID.

* ---- Part 7: same fixed effects, other covariance structures (fit only).
MIXED BMD BY Group Time
  /FIXED=Group Time Group*Time | SSTYPE(3)
  /METHOD=ML
  /REPEATED=Time | SUBJECT(ID) COVTYPE(CS).
MIXED BMD BY Group Time
  /FIXED=Group Time Group*Time | SSTYPE(3)
  /METHOD=ML
  /REPEATED=Time | SUBJECT(ID) COVTYPE(AR1).

* ---- Part 8: residuals of the mixed model.
EXAMINE VARIABLES=RESID_1
  /PLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES EXTREME
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Save long file and export.
SAVE OUTFILE='D:\Lecture_SPSS\Ch06\BMD_long_ch6.sav' /COMPRESSED.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch06\week6_output.pdf'.
