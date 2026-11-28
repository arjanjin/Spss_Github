* =====================================================================.
* 1020106 SPSS Lab 12 - Survival analyses (Barton & Peat, ch 12).
* Run: Run -> All.  Needs D:\Lecture_SPSS\Ch12\survival.sav.
* =====================================================================.

OUTPUT NEW NAME=week12.
GET FILE='D:\Lecture_SPSS\Ch12\survival.sav'.
DATASET NAME surv12 WINDOW=FRONT.

* ---- Part 1: data check.
CROSSTABS /TABLES=group gender BY event /CELLS=COUNT ROW.

* ---- Part 2: Kaplan-Meier by treatment group (Box 12.2).
KM days BY group
  /STATUS=event(1)
  /PRINT TABLE MEAN
  /PLOT SURVIVAL
  /TEST LOGRANK BRESLOW TARONE
  /COMPARE OVERALL POOLED.

* ---- Part 3: Kaplan-Meier by gender (needed for Table 12.2).
KM days BY gender
  /STATUS=event(1)
  /PRINT MEAN
  /PLOT SURVIVAL
  /TEST LOGRANK BRESLOW TARONE
  /COMPARE OVERALL POOLED.

* ---- Part 4: Cox regression, block 1 = group, block 2 = gender (Box 12.3).
COXREG days
  /STATUS=event(1)
  /CONTRAST (gender)=Indicator
  /METHOD=ENTER group
  /METHOD=ENTER gender
  /SAVE=PRESID
  /PRINT=CI(95)
  /CRITERIA=PIN(.05) POUT(.10) ITERATE(20).

* ---- Part 5: both factors categorical, reference = last (standard, female).
COXREG days
  /STATUS=event(1)
  /CONTRAST (group)=Indicator
  /CONTRAST (gender)=Indicator(2)
  /METHOD=ENTER group gender
  /PRINT=CI(95)
  /CRITERIA=PIN(.05) POUT(.10) ITERATE(20).

* ---- Part 6: proportional hazards - log minus log plot (Box 12.4).
COXREG days
  /STATUS=event(1)
  /STRATA=group
  /CONTRAST (gender)=Indicator
  /METHOD=ENTER gender
  /PLOT LML
  /CRITERIA=PIN(.05) POUT(.10) ITERATE(20).

* ---- Part 7: partial residuals against rank of time (Box 12.5).
RANK VARIABLES=days (A) /RANK /PRINT=YES /TIES=MEAN.
GRAPH /SCATTERPLOT(BIVAR)=Rdays WITH PR1_1.
GRAPH /SCATTERPLOT(BIVAR)=Rdays WITH PR2_1.
NONPAR CORR /VARIABLES=PR1_1 PR2_1 WITH Rdays /PRINT=SPEARMAN TWOTAIL NOSIG.

* ---- Part 8: extended Cox model - time x covariate interactions.
TIME PROGRAM.
COMPUTE T_grp = T_ * group.
COMPUTE T_sex = T_ * gender.
COXREG days
  /STATUS=event(1)
  /METHOD=ENTER group gender T_grp T_sex
  /PRINT=CI(95)
  /CRITERIA=PIN(.05) POUT(.10) ITERATE(20).

SAVE OUTFILE='D:\Lecture_SPSS\Ch12\survival_ch12.sav' /COMPRESSED.
OUTPUT EXPORT /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch12\week12_output.pdf'.
