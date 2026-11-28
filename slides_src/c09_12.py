from gen import *

def ch9():
    d = Deck(9, 'สถิติความเสี่ยง: Odds ratio, Relative risk และ Logistic regression', 'Risk statistics', '287–313', 'asthma.sav (n = 2464)', '11')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('แยก odds กับ probability, OR กับ RR และเลือกตาม study design', 'คำนวณ unadjusted OR/RR จาก Crosstabs และกลับทิศ protective OR',
        'สร้าง binary logistic regression แบบ sequential และอ่าน adjusted OR', 'ระบุ confounding และตรวจความเหมาะสมของโมเดล (Hosmer–Lemeshow)', 'คำนวณ NNEH'))
    d.s('Odds, OR และ RR', cols(
        formula('odds = p / (1 − p)'), formula('OR = odds₁ / odds₂   ·   RR = p₁ / p₂')),
        cols(bul('**Case–control**: ผู้วิจัยกำหนดจำนวน case/control → สัดส่วนโรคไม่ใช่ความเสี่ยงจริง → รายงาน **OR**', '**Cohort / random cross-sectional**: รายงาน RR ได้',
                 'OR ≈ RR เมื่อ outcome พบน้อย (< 10%)'),
             note('OR อยู่ห่างจาก 1 มากกว่า RR เสมอ', 'ทิศเสี่ยง: OR > RR', 'ทิศป้องกัน: OR < RR (เช่น 0.118 vs 0.190)', 'หนังสือว่า "OR always larger than RR" — ถูกเฉพาะ OR > 1')))
    d.s('Unadjusted odds ratios', cols(
        spss('[[Analyze → Descriptive Statistics → Crosstabs]]', 'Row(s) = hdm, infect, gender; Column = asthma', 'Statistics: Chi-square, **Risk**; Cells: Observed, Row %', ref='Box 9.1'),
        bul('n = 2464, expected ต่ำสุด 93.67 → Pearson χ²', 'CI ของ OR ทั้งสามไม่คร่อม 1', 'OR ของ HDM allergy ใหญ่กว่ามาก (8.47) แม้ P ทุกตัว < 0.01 — **P ไม่บอกขนาดผล**',
            'row % 19.7% = เด็กที่ **ไม่มี** early infection เป็น asthma 19.7%')))
    d.s('Protective OR และการกลับทิศ', cols(
        spss('[[Recode into Different Variables]]: hdm (2=1)(1=2) → hdm2', 'Crosstabs hdm2 × asthma ซ้ำ', ref='Box 1.9'),
        bul('OR 0.118 กับ 8.47 มีขนาดผลเท่ากัน', 'บน **log scale** อยู่ห่างจาก 1 เท่ากัน (สมมาตร) แต่บน linear scale ไม่สมมาตร', 'กลับทิศให้ OR > 1 เพื่อเทียบขนาดผลได้ง่าย')))
    d.s('Binary logistic regression แบบ sequential', cols(
        spss('[[Analyze → Regression → Binary Logistic]]: Dependent = asthma', 'Block 1: Covariates = hdm → Next → Block 2: infect', 'ทำซ้ำ Block 1 = hdm, infect; Block 2 = gender',
             'Options: CI for exp(B) 95%, **Hosmer–Lemeshow**', ref='Box 9.3'),
        bul('hdm ใส่เป็นตัวเลข 1/2 → constant คือค่าที่ hdm = 0 (ไม่มีจริง)', 'logit (hdm = 1) = −4.562 + 2.136 = −2.426', 'p = 1/(1 + e^2.426) = **8.1%** ตรงกับ crosstab',
            'SE ของ B ไม่เปลี่ยน (0.115 ทุกโมเดล) → ไม่มี multicollinearity')))
    d.s('Confounding: ทำไม gender หายไป', cols(
        spss('Crosstabs: Row = hdm, infect; Column = gender; Column %; Chi-square'),
        bul('confounder ต้องสัมพันธ์กับทั้ง exposure และ outcome', 'เด็กชายมี HDM allergy และ early infection มากกว่า', 'สองปัจจัยนี้สัมพันธ์กับ asthma',
            '→ เด็กชายเป็น asthma มากกว่า **เพราะมีปัจจัยเสี่ยงมากกว่า** ไม่ใช่เพราะเป็นชาย', 'เมื่อปรับใน logistic regression ผลของเพศหายไป')))
    d.s('Indicator coding และค่าทำนาย', cols(
        spss('Binary Logistic: Covariates = hdm infect gender', '[[Categorical]]: ทั้งสามตัว, Contrast = **Indicator**, Reference = First → Change', ref='§9.4.1'),
        bul('slope ไม่เปลี่ยน (1/2 กับ 0/1 ต่าง 1 หน่วยเท่ากัน) แต่ constant = log odds ของกลุ่มอ้างอิง', 'กลุ่มอ้างอิง: e^−2.507 = 0.082 → p = 7.6%',
            'มีครบทุกปัจจัย: logit = −2.507 + 2.118 + 0.302 + 0.058 = −0.029 → p = **49.3%**')),
        note('Classification table', 'cut value 0.5 แต่ความน่าจะเป็นสูงสุดที่ทำนายได้ 0.493 → ทุกรายถูกจัดเป็น No',
             'ไม่ได้แปลว่าโมเดลไร้ประโยชน์ เป้าหมายคือหาปัจจัยเสี่ยงอิสระและขนาด OR', 'Hosmer–Lemeshow P > 0.05 → โมเดล fit กับข้อมูล'))
    d.s('รายงาน adjusted OR', table(['ปัจจัย', 'Unadjusted OR', 'Adjusted OR', 'หมายเหตุ'], [
        ['HDM allergy', '8.5', '8.3 (8.313)', 'ปัจจัยหลัก'], ['Early infection', '—', '1.35 (1.353)', 'อิสระจาก HDM'], ['Gender (male)', '**1.3** (1.319)', 'ไม่มีนัยสำคัญ', 'confounded']]),
        formula('OR ร่วมของ HDM + infection = 8.313 × 1.353 = 11.2'),
        p('Table 9.6 ของหนังสือพิมพ์ OR ของเพศเป็น 1.4 และ OR ร่วมจากค่าปัดเป็น 8.3 × 1.4 = 11.6', 'mute'))
    d.s('Relative risk และ NNEH', bul('asthma.sav เป็น random cross-sectional sample → รายงาน RR ได้',
        'NNEH (number needed to be exposed for harm) = 1 / ARI', 'HDM: ทุก 3 คนที่แพ้ HDM จะมีเด็กเป็น asthma เพิ่ม 1 คน เทียบกับผู้ที่ไม่แพ้',
        'ตีความแบบนี้ได้ภายใต้สมมติฐานว่าเป็นความสัมพันธ์เชิงเหตุ'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 9', fix([
        ['§9.3.2', 'OR = P(event)/P(no event)', 'นั่นคือ odds; OR = odds กลุ่มหนึ่ง / odds อีกกลุ่ม'], ['§9.3.4', 'OR always larger than RR', 'เฉพาะ OR > 1; ทิศป้องกัน OR < RR'],
        ['Early infection', '"of children diagnosed with asthma, 19.7%…"', 'row %: เด็กที่ไม่มี infection เป็น asthma 19.7%'], ['Table 9.6', 'unadjusted OR gender 1.4', '1.3 (1.319)'],
        ['§9.5.7', '8.3 × 1.4 = 11.6', '8.313 × 1.353 = 11.2'], ['§9.6.4', 'asthma.sav มี HDM2', 'ไม่มีในไฟล์ ต้อง recode เอง']]))
    d.s('Critical appraisal', bul('study design รองรับการรายงาน RR หรือไม่', 'มี alternative outcome / intervening variable ในโมเดลหรือไม่ (HDM allergy กับ atopy)',
        'สร้างโมเดลอย่างไร (sequential ตามขนาด χ²) และตรวจ collinearity หรือไม่', 'จำนวน event ต่อตัวแปรพอหรือไม่', 'ตรวจ goodness of fit หรือไม่'))
    files_slide(d, 'Ch09', [('Syntax week9.sps', 'week9.sps'), ('ข้อมูล asthma.sav', 'asthma.sav'), ('Output จริงจาก SPSS', 'week9_output.pdf')])
    return d

def ch10():
    d = Deck(10, 'การทดสอบความเที่ยงและความสอดคล้อง', 'Tests of reliability and agreement', '314–330', 'questionnaires.sav, observer-weights.sav', '13')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('แยก reliability กับ agreement', 'คำนวณและตีความ Cohen\'s kappa รวมอิทธิพลของ prevalence', 'ใช้ McNemar ตรวจ systematic bias',
        'เลือกรูปแบบ ICC ให้ตรงกับ design', 'สร้าง limits of agreement และ Bland–Altman plot'))
    d.s('Reliability กับ agreement', cols(
        formula('Reliability = σ²_between / (σ²_between + σ²_error)'),
        table(['', 'Reliability', 'Agreement'], [['ถามว่า', 'แยกบุคคลออกจากกันได้ไหม', 'วัดซ้ำใกล้กันแค่ไหน (หน่วยเดิม)'], ['ขึ้นกับความหลากหลายของตัวอย่าง', 'ใช่', 'ไม่'], ['สถิติ', 'kappa, ICC', 'LoA, measurement error']])),
        warn('Table 10.1 ของหนังสือ', 'นิยาม intra-rater ว่า "2 or more different raters" — นั่นคือ **inter-rater**', '§10.1.2 เรียก test–retest ว่า agreement ขัดกับตารางเอง'))
    d.s('Cohen\'s kappa', cols(
        spss('`questionnaires.sav`: [[Crosstabs]] Row = time1a, Column = time1b', 'Statistics: **Kappa** (และ McNemar); Cells: Total %', 'ทำซ้ำกับข้อ 2 และ 3', ref='Box 10.2'),
        formula('κ = (P_o − P_e) / (1 − P_e)')),
        bul('P ทดสอบเพียง κ ≠ 0 — การวัดซ้ำในคนเดิมย่อมสัมพันธ์อยู่แล้ว → ดู **ขนาด κ และ CI**', 'รายงาน % positive และ P_o คู่กับ κ',
            'ข้อมูลหลายระดับ/อันดับ → weighted kappa: SPSS v27+ มี [[Analyze → Scale → Weighted Kappa]]'))
    d.s('อิทธิพลของ prevalence', cols(
        table(['ข้อ', '% Yes', 'P_e'], [['ข้อ 2', '22%', '0.668'], ['ข้อ 3', '~50%', '0.505']]),
        bul('Yes น้อย → ตรงกันโดยบังเอิญได้มาก (P_e สูง) → κ ต่ำ', 'κ สูงขึ้นเมื่อสัดส่วน Yes/No **ใกล้ 50%** ไม่ใช่เพราะ Yes มากขึ้น', 'Yes 90% κ ก็ต่ำลงเช่นกัน',
            '**เทียบ κ ข้ามคำถาม/การศึกษาไม่ได้** ถ้า prevalence ต่างกัน')))
    d.s('Kappa ไม่บอก systematic bias → McNemar', bul('discordant pairs ไม่สมมาตร: No → Yes 15 ราย, Yes → No 4 ราย', 'สัดส่วน Yes เพิ่มจาก 30% เป็น 52% (McNemar **P = .019**)',
        'มี systematic change ระหว่างสองครั้ง เช่น การถามครั้งแรกกระตุ้นให้ตอบ Yes', 'kappa ไม่สะท้อนปัญหานี้ → รายงาน % Yes ทั้งสองครั้ง'))
    d.s('Intra-class correlation', cols(
        spss('`observer-weights.sav`: [[Analyze → Scale → Reliability Analysis]]', 'Items = weight1, weight2', 'Statistics: **Intraclass correlation coefficient**',
             'Model: Two-Way Random / Mixed / One-Way; Type: Absolute Agreement / Consistency', ref='Box 10.3'),
        table(['Model', 'ชื่อ (Shrout & Fleiss)'], [['One-way random', 'ICC(1,1)'], ['Two-way random', 'ICC(2,1)'], ['Two-way mixed', 'ICC(3,1)']])),
        report('พยาบาลสองคนเป็นตัวแทนพยาบาลทั่วไป → two-way random, absolute agreement, single measures: ICC(2,1) = 0.992 (95% CI 0.984–0.996)'))
    d.s('ICC: สิ่งที่หนังสือสับสน', bul('Box 10.3 ใช้ Two-Way **Mixed** แต่เรียกผลว่า ICC(2,1) — two-way mixed คือ **ICC(3,1)**',
        'หนังสือว่า ICC(2) "will always be larger" — ไม่จริงเสมอ ข้อมูลนี้ทั้งสี่รูปแบบได้ .992', 'Cronbach\'s alpha = ICC consistency, average measures (0.996)',
        'absolute กับ consistency แทบไม่ต่างเพราะ bias เพียง 0.0125 kg เทียบกับ SD ระหว่างทารก 0.54 kg'))
    d.s('ทำไม Pearson r ไม่ใช่ agreement', bul('r วัดความสัมพันธ์เชิงเส้น ไม่ใช่ความเท่ากัน', 'ถ้าคนที่ 2 อ่านค่าเป็น 2 เท่า หรือบวก 0.5 kg ทุกครั้ง → r = 1 แต่ไม่ตรงกันเลย',
        'r ขึ้นกับช่วงน้ำหนักในตัวอย่าง', 'การทดสอบว่าการวัดสองครั้งในคนเดิมสัมพันธ์กัน ไม่มีความหมาย'))
    d.s('Limits of agreement', cols(
        spss('[[Compute]]: `wmean = MEAN(weight1, weight2)`; `wdiff = weight1 − weight2`', '[[Descriptives]]: wdiff → mean d̄ และ SD', ref='§10.5.1'),
        formula('LoA = d̄ ± 1.96 × SD_diff')),
        report('95% ของความต่างระหว่างพยาบาลสองคนอยู่ในช่วง −0.12 ถึง 0.15 kg', 'error range: ทารกที่ชั่งได้ 4.01 kg น้ำหนักจริงน่าจะอยู่ในช่วง 3.92–4.10 kg'),
        p('ตัดสินทางคลินิก: แคบพอจะตรวจจับน้ำหนักเพิ่มรายสัปดาห์ (~0.15–0.2 kg) หรือไม่', 'mute'))
    d.s('Bland–Altman plot และ bias', cols(
        spss('Plot wdiff (y) กับ wmean (x) + เส้น 0, mean diff, LoA (GGRAPH)', '[[Correlate → Bivariate]]: Kendall\'s τ_b ของ wdiff–wmean และ |wdiff|–wmean', ref='§10.5.2'),
        bul('กระจายสม่ำเสมอรอบศูนย์ตลอดช่วง 3.75–5.59 kg ไม่มีจุดเกิน LoA', 'τ(diff, mean) → **proportional bias**', 'τ(|diff|, mean) → **heteroscedasticity**',
            'ทั้งสองไม่มีนัยสำคัญ → LoA ใช้ได้ตลอดช่วง', 'τ = 0.047 (หนังสือ 0.045) ต่างเพราะ ties จากการปัด')))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 10', fix([
        ['Table 10.1', 'intra-rater = "2 or more different raters"', 'นั่นคือ inter-rater'], ['§10.2', 'SPSS ไม่มี weighted kappa', 'v27+ มี Analyze → Scale → Weighted Kappa'],
        ['§10.2.1', 'Yes มากขึ้น kappa สูงขึ้น', 'kappa สูงขึ้นเมื่อ prevalence ใกล้ 50%'], ['§10.4', 'two-way mixed = ICC(2,1); ICC(2) > ICC(1) เสมอ', 'two-way mixed = ICC(3,1); ลำดับไม่แน่นอน'],
        ['§10.5.2', 'τ(diff, mean) "confirms uniformity of variance"', 'ตรวจ proportional bias; variance ใช้ |diff|'], ['Question 1', 'ไม่กล่าวถึง bias', 'McNemar P = .019 (Yes 30% → 52%)']]))
    d.s('Critical appraisal', bul('ขนาดตัวอย่างพอหรือไม่ (CI ของ kappa จาก n = 50 ยังกว้าง)', 'รายงาน % positive และ P_o คู่กับ kappa หรือไม่',
        'เลือกรูปแบบ ICC ตรงกับ design หรือไม่', 'มี Bland–Altman plot, LoA, error range และไม่ใช้ Pearson r เป็นตัววัด agreement',
        'ช่วงห่างระหว่างการวัดเหมาะสม ผู้วัด blind ต่อค่าแรกหรือไม่'))
    files_slide(d, 'Ch10', [('Syntax week10.sps', 'week10.sps'), ('ข้อมูล questionnaires.sav', 'questionnaires.sav'), ('ข้อมูล observer-weights.sav', 'observer-weights.sav'), ('Output จริงจาก SPSS', 'week10_output.pdf')])
    return d

def ch11():
    d = Deck(11, 'สถิติการวินิจฉัย: Sensitivity, Specificity, Likelihood ratio และ ROC', 'Diagnostic statistics', '331–349', 'xray.sav (n = 150)', '14')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('คำนวณ sensitivity, specificity, PPV, NPV และ 95% CI แบบ exact', 'ใช้ likelihood ratio หา post-test probability',
        'สร้าง ROC curve และตีความ AUC', 'เลือก cut-off ด้วย Youden index / ระยะถึงมุมบนซ้าย และตามวัตถุประสงค์ (screening vs diagnosis)'))
    d.s('ตาราง 2 × 2 ของการวินิจฉัย', cols(
        table(['', 'Disease +', 'Disease −'], [['Test +', 'TP = 36', 'FP = 24'], ['Test −', 'FN = 8', 'TN = 82'], ['รวม', '44', '106']], num=(1, 2)),
        bul('Gold standard = การผ่าตัด', 'ผู้อ่าน X-ray ต้อง blind ต่อผลผ่าตัด (ป้องกัน **review bias**)', 'test ต้องไม่เป็นส่วนหนึ่งของ gold standard', 'prevalence ในตัวอย่าง = 44/150 = 29.3%')))
    d.s('Crosstabs สำหรับ diagnostic test', cols(
        spss('[[Crosstabs]]: Row = xray (test), Column = fracture (disease)', 'Cells: Observed, **Row**, **Column**, Total', ref='Box 11.1'),
        table(['สถิติ', 'สูตร', 'ค่า', 'อ่านจาก'], [['Sensitivity', 'TP/(TP+FN)', '0.82', 'column %'], ['Specificity', 'TN/(TN+FP)', '0.77', 'column %'],
                                                  ['PPV', 'TP/(TP+FP)', '0.60', 'row %'], ['NPV', 'TN/(TN+FN)', '0.91', 'row %']])),
        note('PPV/NPV ขึ้นกับ prevalence', 'ใช้ในคลินิกที่ prevalence ต่ำกว่า 29% → PPV ลด NPV เพิ่ม'))
    d.s('SnNout และ SpPin', cols(
        ok('SnNout', 'Sensitivity สูง → FN น้อย', 'ผล **ลบ** ตัดโรคออกได้ (rule out)', 'เหมาะกับ **screening**'),
        ok('SpPin', 'Specificity สูง → FP น้อย', 'ผล **บวก** ยืนยันโรคได้ (rule in)', 'เหมาะกับ **diagnostic test** ในผู้มีอาการ')),
        p('CI ของ sensitivity กว้างกว่า specificity เพราะคำนวณจากผู้มีโรคเพียง 44 ราย (exact CI 0.67–0.92)', 'mute'))
    d.s('Likelihood ratio และ post-test probability', formula('LR+ = sensitivity / (1 − specificity) = (36/44) / (24/106) = 3.61'),
        cols(bul('LR คือ **อัตรา** TP / อัตรา FP ไม่ใช่จำนวน 36/24', 'หนังสือได้ 3.56 จากค่าที่ปัดแล้ว', 'LR 2–5 เปลี่ยนความน่าจะเป็นได้น้อย'),
             bul('pre-test odds × LR = post-test odds', 'pre-test 0.293 (= prevalence ในตัวอย่าง)', 'post-test = **0.60 = PPV** พอดี (Bayes\' theorem)')))
    d.s('ROC curve', cols(
        spss('[[Graphs → Legacy → Scatter/Dot]]: test1/2/3 vs disease', '[[Analyze → Classify → ROC Curve]]: Test = test1 test2 test3, State = disease, Value = 1',
             'ROC Curve, Diagonal reference line, SE and CI', ref='Box 11.5–11.6'),
        bul('AUC ของ BiochemC (test3) = **0.886**', '= โอกาสที่ผู้มีโรคที่สุ่มมา 1 ราย มีค่าสูงกว่าผู้ไม่มีโรค 1 ราย', 'AUC 0.5 = เดาสุ่ม, 1.0 = สมบูรณ์')),
        warn('เปรียบเทียบ AUC', 'CI ซ้อนกันน้อย **ไม่ใช่การทดสอบ**', 'AUC มาจากคนกลุ่มเดียวกัน (correlated) → paired test เช่น **DeLong** ([[Analyze → Classify → ROC Analysis]] ในรุ่นใหม่)'))
    d.s('Optimal cut-off', cols(
        formula('Youden J = sensitivity + specificity − 1'), formula('d = √[(1 − sens)² + (1 − spec)²]')),
        bul('Youden = ระยะแนวตั้งสูงสุดจากเส้นทแยง; d = ระยะถึงมุมบนซ้าย (0, 1)', 'สองเกณฑ์อาจให้ cut-off ต่างกัน — ข้อมูลนี้ได้ **24.8** ทั้งคู่',
            'cut-off ใน SPSS = ค่าเฉลี่ยของค่าที่สังเกตได้สองค่าที่ติดกัน; test + เมื่อ ≥ cut-off', 'หนังสือเรียกจุดใกล้มุมบนซ้ายว่า Youden และสูตร distance ไม่มีราก (0.055 คือ d², d = 0.234)'))
    d.s('Cut-off สำหรับ screening และ diagnosis', cols(
        spss('ROC: Display **Coordinate points**', '[[Recode]]: test3 (cut-off thru Highest = 1)(Else = 2) → Crosstabs กับ disease, Column %'),
        table(['ใช้เพื่อ', 'Cut-off', 'Sens', '1 − Spec'], [['Screening', '15.75', '0.980', '0.535'], ['Youden / d', '24.8', '—', '—'], ['Diagnosis', '38.5', '0.510', '0.020']])),
        bul('ต่ำกว่า 15.75: sens คงที่ แต่ FP เพิ่ม → เสีย spec ฟรี', 'สูงกว่า 38.5: FP ไม่ลด แต่ sens ลด (41.1 → 0.388)', 'LR+ ที่ 38.5 = 0.510/0.0198 = **25.8**',
            'การเลือกจริงต้องชั่ง FN vs FP ค่าใช้จ่าย และวัตถุประสงค์ ร่วมกับผู้เชี่ยวชาญทางคลินิก'))
    d.s('รายงานผล: ใช้ exact CI', warn('Wald CI เมื่อสัดส่วนใกล้ 0 หรือ 1', 'sensitivity 0.98: Wald CI 0.940 ถึง **1.019** — เกิน 1 เป็นไปไม่ได้', 'ใช้ exact binomial หรือ Wilson CI (0.89–1.00)'),
        report('BiochemC มี AUC 0.886 ที่ cut-off 38.5 มี sensitivity 0.51 และ specificity 0.98 (LR+ 25.8) เหมาะเป็น diagnostic test ส่วนที่ cut-off 15.75 sensitivity 0.98 เหมาะสำหรับ screening'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 11', fix([
        ['§11.4', 'LR = 3.56; "ratio of TP to FP"', '3.61; อัตรา TP / อัตรา FP'], ['§11.5.1', 'CI AUC ซ้อนกันน้อย → C ดีกว่า B', 'ต้องใช้ paired AUC test (DeLong)'],
        ['§11.5.3', 'จุดใกล้มุมบนซ้าย = Youden; distance ไม่มีราก', 'Youden = sens + spec − 1; 0.055 คือ d², d = 0.234'],
        ['§11.5.4', 'cut-off "below" 38.5 … 41.10', '"above"; Table 11.5 สลับ 38.50/38.25'], ['Table 11.6', 'CI ของ sens 0.94–1.02; LR 25.5', 'exact CI (0.89–1.00); LR = 25.8']]))
    d.s('Critical appraisal', bul('มี gold standard และใช้กับทุกรายหรือไม่', 'ผู้อ่านผล test blind ต่อ gold standard หรือไม่ (review bias)', 'ระยะห่างระหว่าง test กับ gold standard สั้นพอหรือไม่',
        'จำนวน disease positive พอหรือไม่ (44 ราย → CI ของ sensitivity กว้าง)', 'รายงาน CI ของ sensitivity และ specificity แบบ exact หรือไม่', 'prevalence ในตัวอย่างตรงกับประชากรที่จะใช้หรือไม่'))
    files_slide(d, 'Ch11', [('Syntax week11.sps', 'week11.sps'), ('ข้อมูล xray.sav', 'xray.sav'), ('Output จริงจาก SPSS', 'week11_output.pdf')])
    return d

def ch12():
    d = Deck(12, 'การวิเคราะห์การรอดชีพ: Kaplan–Meier และ Cox regression', 'Survival analyses', '350–369', 'survival.sav (n = 56)', '15')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('อธิบาย censoring และ assumption ของ survival analysis', 'สร้าง Kaplan–Meier, อ่าน survival table, mean/median survival',
        'เลือก log rank / Breslow / Tarone–Ware ล่วงหน้า', 'สร้าง Cox regression และอ่านทิศของ hazard ratio ให้ถูก', 'ตรวจ proportional hazards (LML plot, partial residuals, extended Cox)'))
    d.s('Censoring', cols(
        bul('ผู้ป่วยที่ไม่เกิด event ระหว่างติดตาม → รู้เพียงว่ารอดอย่างน้อยถึงเวลานั้น', 'สาเหตุ: การศึกษาสิ้นสุด, ขาดการติดตาม, ถอนตัว',
            'survival analysis ใช้ทั้งเวลาถึง event และเวลาติดตามที่ไม่เท่ากัน', 'logistic regression ดูเพียงว่าเกิด event หรือไม่'),
        note('Assumption', '**Non-informative censoring** — ถ้าผู้ป่วยหนักหลุดมากในกลุ่มหนึ่ง กลุ่มนั้นดูรอดดีเกินจริง', 'survival prospects คงที่ตลอดการรับผู้ป่วย',
             'เวลาเริ่มต้นและ event นิยามชัดเจน วัดได้แม่น')))
    d.s('Kaplan–Meier', cols(
        spss('[[Analyze → Survival → Kaplan-Meier]]', 'Time = days, Status = event ([[Define Event]]: 1), Factor = group', '[[Compare Factor]]: Log rank, Breslow, Tarone–Ware, Pooled over strata',
             '[[Options]]: Survival table, Mean and median survival, Plot: Survival', ref='Box 12.2'),
        bul('KM คูณ conditional probability **เฉพาะ ณ เวลาที่เกิด event**', 'censored case ไม่ทำให้กราฟลด แต่ลดจำนวน at risk ช่วงถัดไป',
            'ตัวอย่าง: 0.963 × 0.96 = 0.924 (หนังสือพิมพ์ 0.936)')))
    d.s('Mean และ median survival', bul('**Median** = เวลาที่ survival ลดถึง 0.5', 'ทั้งสองกลุ่มไม่ลดต่ำกว่า 0.5 (ต่ำสุด 0.711 และ 0.563) → คำนวณ median ไม่ได้',
        '**Mean** = พื้นที่ใต้ KM curve ถึงเวลาสูงสุดที่สังเกตได้ (restricted mean)', 'เมื่อเวลาสุดท้ายเป็น censored ค่านี้ต่ำกว่าจริง และขึ้นกับระยะติดตาม (59 vs 65 วัน)'),
        warn('หนังสือ §12.3.2', 'นิยาม mean survival = ผลรวมเวลา / จำนวนผู้ที่ไม่ censored — ไม่ถูก'))
    d.s('Log rank, Breslow, Tarone–Ware', table(['Test', 'น้ำหนัก', 'ไวต่อ'], [['Log rank', 'ทุกเวลาเท่ากัน', 'hazard เป็นสัดส่วนคงที่'], ['Breslow (Wilcoxon)', 'จำนวน at risk', 'ความต่างช่วงต้น'], ['Tarone–Ware', '√จำนวน at risk', 'อยู่ระหว่างสองแบบ']]),
        warn('ต้องกำหนด test หลักไว้ล่วงหน้า', 'หนังสือเลือก Breslow **หลังเห็น** ว่า P < .05 → data dredging เพิ่ม type I error',
             'Breslow มีนัยสำคัญแต่ log rank ไม่มี → ความต่างเกิดช่วงต้น (standard เสียชีวิต 8 รายใน 7 วันแรก) แล้วเส้นเข้าใกล้กัน → สัญญาณ non-PH',
             'รายงานทั้งสองอย่างโปร่งใส: มีหลักฐานความต่างช่วงต้นเท่านั้น'))
    d.s('Survival curves', bul('ช่วง 0–7 วันแรกเกิด event ส่วนใหญ่ (8 จาก 11 ราย ในกลุ่ม standard)', 'ควรตัดกราฟประมาณวันที่ 31 เมื่อแต่ละกลุ่มมี at risk < 10 ราย',
        'แสดงจำนวน at risk ใต้กราฟ', 'KM ตาม gender: mean 30.5 วันเป็นของ **เพศชาย**'))
    d.s('Cox regression', cols(
        spss('[[Analyze → Survival → Cox Regression]]', 'Time = days, Status = event(1)', 'Block 1 = group → Next → Block 2 = gender', '[[Categorical]]: gender, Indicator, Reference = Last',
             'Save: Partial residuals; Options: CI for Exp(B)', ref='Box 12.3'),
        bul('17 events / 2 ตัวแปร = 8.5 events ต่อตัวแปร (< 10) → ค่าไม่เสถียร CI กว้าง', 'HR เปรียบเทียบอัตราการเกิด event ณ ขณะใด ๆ (instantaneous) สมมติว่าคงที่',
            'RR เปรียบเทียบ cumulative risk ณ เวลาหนึ่ง')))
    d.s('ทิศทางของ hazard ratio', formula('group: 1 = new, 2 = standard   →   HR = e^0.885 = 2.42 ต่อการเพิ่ม group 1 หน่วย'),
        report('ผู้ที่ได้ standard treatment มี hazard ของการเสียชีวิตเป็น 2.42 เท่าของผู้ที่ได้ new treatment (95% CI 0.89–6.55, P = 0.083) หรือ new vs standard HR = 0.414'),
        warn('หนังสือ §12.4', 'ตีความว่า HR 2.42 เป็นของ new vs standard — **กลับทิศ**', 'ขัดกับข้อมูลเอง (standard เสียชีวิต 42%, new 20%)'))
    d.s('ตรวจ proportional hazards', cols(
        spss('Cox: Covariate = gender, Strata = group, Plots: **Log minus log**', '[[Transform → Rank Cases]]: days → Rdays; scatter partial residuals vs Rdays',
             'Extended Cox (syntax): `TIME PROGRAM` สร้าง T_ × group และ T_ × gender', ref='Box 12.4–12.5'),
        bul('T_ × group **P = .049** → HR ของ treatment ไม่คงที่ ลดลงตามเวลา', 'HR 2.42 จึงเป็นค่าเฉลี่ยที่ไม่สะท้อนช่วงเวลาใด', 'partial residual ของ gender มีแนวโน้มตามเวลา (P = .030)',
            'หนังสือสรุปว่า PH ผ่าน — มั่นใจเกินหลักฐาน', 'ทางเลือก: รายงานแยกช่วงเวลา หรือ time-varying effect')))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 12', fix([
        ['§12.4 Cox', 'HR 2.422 = new vs standard', 'HR คือ standard vs new; new vs standard = 0.414'], ['Table 12.2', 'แถว "Treatment (new)", "Gender (female)"', 'standard และ male (mean 30.5 เป็นของชาย)'],
        ['§12.3.2', 'mean = ผลรวมเวลา / จำนวน uncensored', 'พื้นที่ใต้ KM curve (restricted mean)'], ['§12.3.3', 'เลือก Breslow หลังเห็น P < .05', 'กำหนด test ล่วงหน้า; ความต่างบอก non-PH'],
        ['§12.4.2', 'สรุป PH ผ่าน', 'extended Cox: T × group P = .049; gender residual P = .030'], ['Survival table / means', '0.936 × 0.96; Gender 446', '0.963; .446']]))
    d.s('Critical appraisal', bul('ขนาดตัวอย่างและจำนวน event พอหรือไม่ (< 30 ต่อกลุ่ม, 17 events)', 'censoring เกี่ยวกับความรุนแรงของโรคหรือไม่ (censored new 80% vs standard 58%)',
        'กำหนด test หลักไว้ล่วงหน้าหรือไม่', 'ตรวจ proportional hazards หรือไม่', 'นำเสนอกราฟพร้อมจำนวน at risk และตัดเมื่อ at risk < 10'))
    files_slide(d, 'Ch12', [('Syntax week12.sps', 'week12.sps'), ('ข้อมูล survival.sav', 'survival.sav'), ('Output จริงจาก SPSS', 'week12_output.pdf')])
    return d

DECKS = [ch9, ch10, ch11, ch12]
