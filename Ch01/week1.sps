* Encoding: UTF-8.
* =====================================================================.
* 1020106 SPSS Lab 1 - Creating an SPSS data file (Barton & Peat, Ch 1).
* Run: Run -> All.  Data: D:\Lecture_SPSS\Ch01\surgery.sav.
* =====================================================================.

GET FILE='D:\Lecture_SPSS\Ch01\surgery.sav'.
DATASET NAME week1 WINDOW=FRONT.

* ---- Part 1: variable types and measurement levels as stored in the file.
DISPLAY DICTIONARY.

* ---- Part 3: Frequencies of the string variable (Box 1.7).
FREQUENCIES VARIABLES=place /ORDER=ANALYSIS.

* ---- Part 4.2: the Box 1.9 misprint - digit 0 instead of letter O.
RECODE place ('L'=1) ('R'=2) ('0'=3) INTO place_trap.
VARIABLE LABELS place_trap 'Place of birth - recoded with digit 0 (wrong)'.
FREQUENCIES VARIABLES=place_trap.

* ---- Part 4.1: correct recode (Paste syntax from Box 1.9).
RECODE place ('L'=1) ('R'=2) ('O'=3) INTO place2.
VARIABLE LABELS place2 'Place of birth recoded'.
VALUE LABELS place2 1 'Local' 2 'Regional' 3 'Overseas'.
RECODE gender ('M'=1) ('F'=2) INTO gender2.
VARIABLE LABELS gender2 'Gender recoded'.
VALUE LABELS gender2 1 'Male' 2 'Female'.
FORMATS place2 gender2 (F1.0).
VARIABLE LEVEL place2 gender2 infect prematur surgery (NOMINAL) /gestatio (SCALE).
EXECUTE.
DELETE VARIABLES place_trap.

* ---- Part 5 and 6.1: Frequencies after recode.
FREQUENCIES VARIABLES=place2 gender2 /ORDER=ANALYSIS.

* ---- Part 6.2: range and missing values (Box 1.6).
DESCRIPTIVES VARIABLES=birthwt gestatio lengthst
  /STATISTICS=MEAN STDDEV MIN MAX.

* ---- Part 6.3: list cases with implausible length of stay.
TEMPORARY.
SELECT IF (lengthst = 0 OR lengthst > 200).
LIST VARIABLES=id lengthst surgery infect.

* ---- Save cleaned file and export output.
SAVE OUTFILE='D:\Lecture_SPSS\Ch01\surgery_clean.sav' /COMPRESSED.
OUTPUT EXPORT
  /CONTENTS EXPORT=VISIBLE
  /PDF DOCUMENTFILE='D:\Lecture_SPSS\Ch01\week1_output.pdf'.
