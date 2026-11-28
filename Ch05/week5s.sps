* =====================================================================.
* 1020106 SPSS Lab 5S - Factorial ANOVA and ANCOVA (Barton & Peat, 5.8-5.11).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch05\weights.sav.
* =====================================================================.

OUTPUT NEW NAME=week5s.
GET FILE='D:\Lecture_SPSS\Ch05\weights.sav'.
DATASET NAME weights5s WINDOW=FRONT.

* ---- Part 1: cell sizes (Box 5.3) and recode parity to 3 levels.
CROSSTABS /TABLES=gender BY parity
  /CELLS=COUNT.
CROSSTABS /TABLES=educatio BY parity BY gender
  /CELLS=COUNT.

RECODE parity (0=0) (1=1) (2 thru 3=2) INTO parity1.
VARIABLE LABELS parity1 'Parity recoded (3 levels)'.
VALUE LABELS parity1 0 'Singleton' 1 'One sibling' 2 'Two or more siblings'.
FORMATS parity1 (F1.0).
VARIABLE LEVEL parity1 (ORDINAL).
EXECUTE.

CROSSTABS /TABLES=educatio BY parity1 BY gender
  /CELLS=COUNT.

* ---- Part 1: summary means (Box 5.5).
MEANS TABLES=weight BY gender /weight BY educatio /weight BY parity1
  /CELLS=MEAN COUNT STDDEV.

* ---- Part 2: two-way factorial ANOVA gender x parity1 with interaction.
UNIANOVA weight BY gender parity1
  /METHOD=SSTYPE(3)
  /PLOT=PROFILE(parity1*gender) TYPE=LINE ERRORBAR=CI MEANREFERENCE=NO
  /EMMEANS=TABLES(gender*parity1)
  /PRINT=ETASQ DESCRIPTIVE HOMOGENEITY
  /CRITERIA=ALPHA(.05)
  /DESIGN=gender parity1 gender*parity1.

* ---- Part 3: three-way ANOVA, main effects only (Box 5.6).
UNIANOVA weight BY gender educatio parity1
  /CONTRAST(parity1)=POLYNOMIAL
  /METHOD=SSTYPE(3)
  /PLOT=PROFILE(gender*parity1)
  /EMMEANS=TABLES(gender) COMPARE ADJ(LSD)
  /EMMEANS=TABLES(educatio) COMPARE ADJ(LSD)
  /EMMEANS=TABLES(parity1) COMPARE ADJ(LSD)
  /PRINT=ETASQ
  /CRITERIA=ALPHA(.05)
  /DESIGN=gender educatio parity1.

* ---- Part 4: covariate - linearity with the outcome.
CORRELATIONS /VARIABLES=weight length
  /PRINT=TWOTAIL NOSIG.
GRAPH /SCATTERPLOT(BIVAR)=length WITH weight BY gender.

* ---- Part 4: ANCOVA, gender + parity1 adjusted for length (Box 5.8).
UNIANOVA weight BY gender parity1 WITH length
  /CONTRAST(parity1)=POLYNOMIAL
  /METHOD=SSTYPE(3)
  /EMMEANS=TABLES(gender) WITH(length=MEAN) COMPARE ADJ(LSD)
  /EMMEANS=TABLES(parity1) WITH(length=MEAN) COMPARE ADJ(LSD)
  /PRINT=ETASQ
  /CRITERIA=ALPHA(.05)
  /DESIGN=length gender parity1.

* ---- Part 5: assumptions - all 2-way interactions (Box 5.9).
UNIANOVA weight BY gender parity1 WITH length
  /METHOD=SSTYPE(3)
  /SAVE=PRED ZRESID COOK LEVER
  /PRINT=ETASQ HOMOGENEITY LOF
  /PLOT=SPREADLEVEL RESIDUALS
  /CRITERIA=ALPHA(.05)
  /DESIGN=gender parity1 length gender*parity1 gender*length parity1*length.

EXAMINE VARIABLES=ZRE_1 COO_1
  /PLOT HISTOGRAM NPPLOT
  /STATISTICS DESCRIPTIVES EXTREME
  /MISSING PAIRWISE
  /NOTOTAL.

* ---- Part 6: gender x length interaction -> ANCOVA within each gender.
SORT CASES BY gender.
SPLIT FILE SEPARATE BY gender.
UNIANOVA weight BY parity1 WITH length
  /METHOD=SSTYPE(3)
  /EMMEANS=TABLES(parity1) WITH(length=MEAN)
  /PRINT=ETASQ PARAMETER
  /CRITERIA=ALPHA(.05)
  /DESIGN=length parity1.
SPLIT FILE OFF.

* ---- Save and export.
SAVE OUTFILE='D:\Lecture_SPSS\Ch05\weights_ch5s.sav' /COMPRESSED.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch05\week5s_output.pdf'.
