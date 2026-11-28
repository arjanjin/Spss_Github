* =====================================================================.
* 1020106 SPSS Lab 7 - Correlation and regression (Barton & Peat, ch 7).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch07\weights.sav.
* =====================================================================.

OUTPUT NEW NAME=week7.
GET FILE='D:\Lecture_SPSS\Ch07\weights.sav'.
DATASET NAME weights7 WINDOW=FRONT.

* ---- Part 1: scatter matrix and correlations (Box 7.2, 7.3).
GRAPH /SCATTERPLOT(MATRIX)=weight length headc /MISSING=LISTWISE.
CORRELATIONS /VARIABLES=weight length headc
  /PRINT=TWOTAIL NOSIG /MISSING=PAIRWISE.
NONPAR CORR /VARIABLES=weight length headc
  /PRINT=BOTH TWOTAIL NOSIG /MISSING=PAIRWISE.
PARTIAL CORR /VARIABLES=weight headc BY length
  /SIGNIFICANCE=TWOTAIL /MISSING=LISTWISE.

* ---- Part 2: restricted range, length < 55 cm (Box 7.4).
DESCRIPTIVES VARIABLES=length /STATISTICS=MEAN STDDEV MIN MAX.
TEMPORARY.
SELECT IF (length < 55).
CORRELATIONS /VARIABLES=weight length headc
  /PRINT=TWOTAIL NOSIG /MISSING=PAIRWISE.

* ---- Part 3: recode binary and dummy variables (7.3.5, 7.3.10).
RECODE gender (1=0) (2=1) INTO gender2.
RECODE parity (0=0) (1 thru 3=1) INTO parity2.
RECODE parity (1=1) (ELSE=0) INTO parityd1.
RECODE parity (2 thru 3=1) (ELSE=0) INTO parityd2.
VARIABLE LABELS gender2 'Gender recoded' parity2 'Parity recoded (binary)'
  parityd1 'Dummy variable - parity=1' parityd2 'Dummy variable - parity>=2'.
VALUE LABELS gender2 0 'Male' 1 'Female'
  /parity2 0 'Singleton' 1 'One or more siblings'
  /parityd1 parityd2 0 'No' 1 'Yes'.
FORMATS gender2 parity2 parityd1 parityd2 (F1.0).
EXECUTE.
FREQUENCIES VARIABLES=gender2 parity2 parityd1 parityd2.

* ---- Part 4: simple linear regression weight on length (Box 7.6).
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA
  /CRITERIA=PIN(.05) POUT(.10)
  /NOORIGIN
  /DEPENDENT weight
  /METHOD=ENTER length.

* ---- Part 4: scatter plot with regression line (Box 7.7).
GGRAPH /GRAPHDATASET NAME="g1" VARIABLES=length weight MISSING=LISTWISE
  /GRAPHSPEC SOURCE=INLINE.
BEGIN GPL
  SOURCE: s=userSource(id("g1"))
  DATA: length=col(source(s), name("length"))
  DATA: weight=col(source(s), name("weight"))
  GUIDE: axis(dim(1), label("Length (cm)"))
  GUIDE: axis(dim(2), label("Weight (kg)"))
  ELEMENT: point(position(length*weight))
  ELEMENT: line(position(smooth.linear(length*weight)))
END GPL.

* ---- Part 5: hierarchical models, length then gender (Box 7.8).
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA CHANGE
  /DEPENDENT weight
  /METHOD=ENTER length
  /METHOD=ENTER gender2.
MEANS TABLES=length BY gender2 /CELLS=MEAN COUNT MIN MAX.

* ---- Part 6: add parity2 (7.3.7).
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA CHANGE
  /DEPENDENT weight
  /METHOD=ENTER length gender2
  /METHOD=ENTER parity2.

* ---- Part 6: dummy variables instead of parity2 (7.3.10).
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA CHANGE
  /DEPENDENT weight
  /METHOD=ENTER length gender2
  /METHOD=ENTER parityd1 parityd2.

* ---- Part 7: add head circumference (7.3.11).
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA CHANGE COLLIN TOL
  /DEPENDENT weight
  /METHOD=ENTER length gender2 parity2
  /METHOD=ENTER headc.

* ---- Part 8: slopes by gender (Figures 7.7, 7.8).
COMPUTE caseno = $CASENUM.
EXECUTE.
SORT CASES BY gender2.
SPLIT FILE LAYERED BY gender2.
REGRESSION /STATISTICS COEFF R
  /DEPENDENT weight /METHOD=ENTER length.
REGRESSION /STATISTICS COEFF R
  /DEPENDENT weight /METHOD=ENTER headc.
SPLIT FILE OFF.
SORT CASES BY caseno.

* ---- Part 8: interaction term head x gender (Box 7.10).
COMPUTE headxgen = headc * gender2.
VARIABLE LABELS headxgen 'Head by gender interaction'.
EXECUTE.
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA CHANGE COLLIN TOL
  /DEPENDENT weight
  /METHOD=ENTER length gender2 parity2 headc
  /METHOD=ENTER headxgen.

* ---- Part 9: final model with assumption checks (Box 7.11).
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS CI(95) R ANOVA COLLIN TOL
  /DEPENDENT weight
  /METHOD=ENTER length gender2 parity2
  /SCATTERPLOT=(*ZRESID ,*ZPRED)
  /RESIDUALS HISTOGRAM(ZRESID) NORMPROB(ZRESID)
  /CASEWISE PLOT(ZRESID) OUTLIERS(3)
  /SAVE ZPRED ZRESID MAHAL COOK LEVER.
COMPUTE p_mahal = 1 - CDF.CHISQ(MAH_1, 3).
VARIABLE LABELS p_mahal 'P value of Mahalanobis distance (df=3)'.
EXECUTE.
DESCRIPTIVES VARIABLES=ZRE_1 MAH_1 COO_1 LEV_1 p_mahal
  /STATISTICS=MEAN STDDEV MIN MAX.
EXAMINE VARIABLES=ZRE_1
  /PLOT NONE /STATISTICS DESCRIPTIVES EXTREME /MISSING LISTWISE /NOTOTAL.

* ---- Part 10: curve estimation (Box 7.12).
CURVEFIT /VARIABLES=weight WITH length
  /CONSTANT
  /MODEL=LINEAR LOGARITHMIC QUADRATIC EXPONENTIAL
  /PLOT FIT.

* ---- Part 10: quadratic term and centering (7.9, 7.10).
COMPUTE lensq = length * length.
COMPUTE lencent = length - 54.841.
COMPUTE lencntsq = lencent * lencent.
VARIABLE LABELS lensq 'Length squared' lencent 'Length centered'
  lencntsq 'Length centered squared'.
EXECUTE.
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA CHANGE COLLIN TOL
  /DEPENDENT weight
  /METHOD=ENTER length
  /METHOD=ENTER lensq.
REGRESSION /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA CHANGE COLLIN TOL
  /DEPENDENT weight
  /METHOD=ENTER lencent
  /METHOD=ENTER lencntsq.

* ---- Save and export.
SAVE OUTFILE='D:\Lecture_SPSS\Ch07\weights_ch7.sav' /COMPRESSED.
OUTPUT EXPORT /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch07\week7_output.pdf'.
