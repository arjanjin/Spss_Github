from gen import *

def ch5():
    d = Deck(5, 'การวิเคราะห์ความแปรปรวนแบบทางเดียว (+ภาคเสริม Factorial ANOVA, ANCOVA)', 'One-way analysis of variance', '112–160', 'weights.sav (n = 550)', '9')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('อธิบายการแบ่ง variation เป็นส่วนที่อธิบายได้ (between) และไม่ได้ (within)', 'ตรวจ assumption: ขนาด cell, ความปกติ, homogeneity of variance',
        'อ่านตาราง ANOVA, effect size (η², ω²) และ post-hoc test', 'ทดสอบ linear trend เมื่อกลุ่มมีลำดับ', 'ภาคเสริม: two-way ANOVA, ANCOVA และการตรวจ assumption'))
    d.s('แนวคิดของ ANOVA', cols(
        table(['ส่วน', 'นิยาม', 'ความหมาย'], [['Between groups', 'group mean − grand mean', '**อธิบายได้** ด้วย factor'],
                                            ['Within groups (residual)', 'observation − group mean', '**อธิบายไม่ได้**']]),
        formula('F = MS_between / MS_within')),
        warn('§5.2.2 ของหนังสือเขียนกลับด้าน', 'เรียก within-group ว่า "explained" และเขียน F = unexplained/explained', 'นิยาม between-group difference เป็น grand mean − observed'),
        p('ขนาด cell: อย่างน้อย 10 (ควรเป็น 30) และอัตราส่วน cell เล็กสุด : ใหญ่สุด ไม่เกิน 1 : 4', 'mute'))
    d.s('ตรวจข้อมูลก่อนวิเคราะห์ (Table 5.3)', cols(
        spss('[[Analyze → Descriptive Statistics → Frequencies]]: Parity', '[[Explore]]: Dependent = Weight, Factor = Parity, Histogram, Normality plots', ref='Box 1.7 + 2.2'),
        bul('ทุกกลุ่ม skewness/kurtosis อยู่ในช่วง ±1, mean ใกล้ median', 'กลุ่มเล็กสุด 62 ราย, cell ratio 1 : 3', 'variance ratio 1 : 1.3',
            'ANOVA ทนต่อการเบี่ยงเบนเล็กน้อยเมื่อทุก cell ใหญ่และ variance ratio ต่ำ')))
    d.s('One-Way ANOVA', cols(
        spss('[[Analyze → Compare Means → One-Way ANOVA]]', 'Dependent = Weight, Factor = Parity', '[[Post Hoc]]: LSD, Bonferroni, Duncan, Games–Howell',
             '[[Options]]: Descriptive, Homogeneity of variance test, Welch, Means plot', '[[Contrasts]]: Polynomial, Degree = Linear', ref='Box 5.2'),
        bul('df_B = k − 1 = 3', 'df_W = N − k = 550 − 4 = 546', 'F = 1.159 / 0.358 = **3.24**, P = 0.022', 'ANOVA บอกว่า **มีอย่างน้อยหนึ่งคู่** ต่างกัน — ไม่บอกว่าคู่ใด → post-hoc')))
    d.s('Effect size', cols(
        formula('η² = SS_between / SS_total = 3.477 / 198.842 = 0.017'),
        formula('ω² = (SS_B − (k−1)·MS_W) / (SS_T + MS_W)')),
        bul('ω² = (3.477 − 3 × 0.358) / (198.842 + 0.358) = 2.403 / 199.200 = **0.012**', 'ω² ต่ำกว่า η² เพราะปรับ bias จากตัวอย่าง'),
        warn('หนังสือ §5.4', 'ใช้ (3 − 1) ทั้งที่ k = 4 กลุ่ม ได้ 0.014 — ไม่ถูก'))
    d.s('Post-hoc tests', cols(
        table(['Test', 'ลักษณะ', 'คู่ที่ต่าง'], [['LSD', 'ไม่ปรับ (liberal)', '3 คู่ (singleton กับทุกกลุ่ม)'], ['Bonferroni', 'P × จำนวนคู่ (6) (conservative)', '1 คู่: singleton vs 2 siblings, P = 0.029'],
                                               ['Duncan', 'ค่อนข้าง liberal', 'Subset 1: singleton, one sibling; Subset 2: one, 3+, 2'], ['Games–Howell', 'ใช้เมื่อ variance ไม่เท่ากัน', '—']]),
        bul('liberal test เสี่ยง **incorrect rejection** (type I error)', 'conservative test เสี่ยง type II error', 'งานจริง: **เลือก post-hoc เพียงวิธีเดียวไว้ล่วงหน้า**')))
    d.s('Linear trend, Welch test และ residuals', cols(
        bul('กลุ่ม parity มีลำดับ → ทดสอบ linear trend', 'ใช้แถว **Weighted** เพราะขนาดกลุ่มไม่เท่ากัน', 'Linear term P = 0.006: น้ำหนักเพิ่มตาม parity',
            'Deviation P = 0.375: เส้นตรงอธิบายได้เพียงพอ'),
        bul('Welch ใช้เมื่อ Levene มีนัยสำคัญ (โดยเฉพาะ n ไม่เท่ากัน)', 'ที่นี่ Levene P = 0.590 → ใช้ F ปกติได้', 'residual ใกล้ปกติ (skewness 0.23) แม้ S–W มีนัยสำคัญเพราะ n = 550',
            '2 กลุ่ม: one-way ANOVA ≡ t-test (**F = t²**)')))
    d.s('การรายงานผลและการนำเสนอ', report('น้ำหนักที่อายุ 1 เดือนต่างกันตาม parity (F = 3.24, df = 3, 546, P = 0.022, η² = 0.017) และมีแนวโน้มเชิงเส้นที่น้ำหนักเพิ่มตาม parity (P = 0.006) Bonferroni post-hoc พบความต่างเฉพาะ singleton กับทารกที่มีพี่ 2 คน (mean difference 0.20 kg, P = 0.029)'),
        warn('Means plot ของ SPSS', 'วาดเส้นเชื่อมระหว่างกลุ่ม — กลุ่มเป็นอิสระต่อกัน **ไม่ควรมีเส้นเชื่อม**', 'ใช้ dot plot ของ mean + 95% CI และแสดง mean difference + CI ของคู่ที่เปรียบเทียบ'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 5', fix([
        ['§5.2.2', 'within = "explained"; F = unexplained/explained', 'between (group mean − grand mean) อธิบายได้; within อธิบายไม่ได้'],
        ['§5.4', 'ω² ใช้ (3 − 1) ได้ 0.014', '(3.477 − 3 × 0.358)/(198.842 + 0.358) = 0.012'],
        ['§5.5', 'liberal → "incorrect acceptance of H₀"', 'incorrect rejection (type I error)'],
        ['Table 5.4', 'Duncan อยู่กลุ่ม conservative', 'Duncan ค่อนข้าง liberal'],
        ['Means plot', 'เส้นเชื่อมกลุ่ม', 'dot plot + 95% CI']]))
    d.section('ภาคเสริม 5S', 'Factorial ANOVA และ ANCOVA (§5.8–5.11) — เนื้อหาสาธิต/อ่านเสริม')
    d.s('เตรียม cell และรวมกลุ่ม parity', cols(
        spss('[[Crosstabs]]: Row = Maternal education, Column = Parity, Layer = Gender', '[[Recode into Different Variables]]: parity → parity1 (0=0, 1=1, 2 thru 3=2)', ref='Box 5.3–5.4'),
        bul('รวม "2 siblings" กับ "3 or more" เพราะ', ['มีเหตุผลทางทฤษฎี', 'post-hoc บทที่ 5 พบว่าสองกลุ่มไม่ต่างกัน (P = 0.78)'], 'cell เล็กมีขนาดพอ และ cell ratio เข้าเกณฑ์ 1 : 4')))
    d.s('Two-way factorial ANOVA: gender × parity', cols(
        spss('[[Analyze → General Linear Model → Univariate]]', 'Dependent = Weight, Fixed Factors = Gender, Parity1', 'Model: Full factorial', 'Plots: Horizontal = parity1, Separate lines = gender',
             'Options: Descriptives, Effect size, Homogeneity tests'),
        bul('Interaction: F = 1.10, P = 0.333, partial η² = 0.004 → เส้นขนานกัน', 'ตีความ main effect แยกกันได้', 'ถ้า interaction มีนัยสำคัญ → ตีความ interaction ก่อน ดู simple effects',
            'Levene P < .001 แต่ variance ratio 1 : 1.96 (< 2) และ cell 85–98 ใกล้กัน → ยอมรับได้')))
    d.s('Three-way ANOVA (main effects)', cols(
        spss('Univariate: Fixed Factors = gender, educatio, parity1', 'Model: Custom → Main effects', 'Contrasts: parity1 = Polynomial', 'EM Means: Compare main effects (LSD)', ref='Box 5.6'),
        bul('marginal mean ของเพศแทบไม่เปลี่ยน → educatio, parity1 ไม่ใช่ confounder', 'singleton − one sibling = −0.141 (P = 0.015)', 'singleton − two or more = −0.222 (P < 0.001)',
            'การศึกษามารดาไม่มีผล (P = 0.37)', '**hierarchical principle**: ถ้ามี interaction ต้องใส่ main effect ทุกตัวในนั้นเสมอ')))
    d.s('ANCOVA: ปรับด้วยความยาว', cols(
        spss('[[Correlate → Bivariate]]: weight, length; scatter by gender', 'Univariate: Fixed = gender, parity1; **Covariate = length**', 'Model: Main effects; EM Means compare; Effect size', ref='Box 5.8'),
        bul('ความต่างน้ำหนักระหว่างเพศ ~44% อธิบายได้ด้วยความยาว', 'ที่ความยาวเท่ากัน ชายยังหนักกว่า **0.26 kg**', 'R² เพิ่มจาก 0.164 เป็น 0.559 → error variance ลด การทดสอบแม่นขึ้น',
            'marginal mean = ค่าทำนายที่ length = 54.841 cm ทุกกลุ่ม')))
    d.s('ตรวจ assumption ของ ANCOVA', cols(
        spss('Model: Main effects + all 2-way interactions', 'Save: predicted, standardized residuals, Cook\'s, leverage', 'Options: Homogeneity, Spread vs level, Residual plot, Lack of fit', ref='Box 5.9'),
        warn('gender × length P < .001', 'ละเมิด **homogeneity of regression slopes**', 'ความชัน: ชาย 0.189 vs หญิง 0.130 kg/cm',
             'ทางแก้: regression ที่มี interaction + centring (บทที่ 7) หรือ ANCOVA แยกเพศ')),
        p('residual ปกติ, Cook\'s distance น้อยกว่า 1 มาก, residual เกิน 3 SD เพียง 1 ราย', 'mute'))
    d.s('จุดที่ต้องแก้ในภาคเสริม 5S', fix([
        ['§5.9', 'F = within-group MS / error MS', 'F = MS ของปัจจัย / error MS'],
        ['§5.9', 'Total SS มากกว่าผลรวมเพราะ "includes all possible interactions"', 'Total คือ Σy² แบบ uncorrected; Corrected Model รวม SS ปัจจัยไว้แล้ว'],
        ['§5.10.1', 'η² "add to over 1.0"; partial η² = SSB/SSB + SSE', 'partial η² ต่างหากที่รวมเกิน 1 ได้; สูตร SSB/(SSB + SSE)'],
        ['Two-way', 'Levene P < .001', 'variance ratio 1 : 1.96 และ cell ใกล้กัน จึงยอมรับได้'],
        ['ANCOVA', 'gender × length P < .001', 'ละเมิด homogeneity of slopes → regression หรือแยกเพศ']]))
    d.s('Critical appraisal', bul('ขนาด cell และ cell ratio ผ่านเกณฑ์หรือไม่ (1 : 4)', 'ตรวจ homogeneity of variance และรายงาน variance ratio หรือไม่',
        'เลือก post-hoc test ไว้ล่วงหน้าหรือเลือกตามผล', 'ถ้ากลุ่มมีลำดับ ทดสอบ trend หรือไม่', 'ANCOVA: ตรวจ homogeneity of regression slopes หรือไม่',
        'นำเสนอด้วยกราฟที่เหมาะสม (ไม่มีเส้นเชื่อมกลุ่มอิสระ)'))
    files_slide(d, 'Ch05', [('ใบงานเสริม ch5s-worksheet.pdf', 'ch5s-worksheet.pdf'), ('Syntax week5.sps', 'week5.sps'), ('Syntax week5s.sps', 'week5s.sps'), ('ข้อมูล weights.sav', 'weights.sav'),
                            ('Output บทที่ 5', 'week5_output.pdf'), ('Output ภาคเสริม 5S', 'week5s_output.pdf')])
    return d

def ch6():
    d = Deck(6, 'การวิเคราะห์ข้อมูลระยะยาว: Repeated measures ANOVA และ Linear mixed models', 'Analyses of longitudinal data', '161–196',
             'BMD_study_wide_file.sav / BMD_study_long_file.sav', '12')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('อธิบายว่าทำไมการวัดซ้ำต้องใช้วิธีเฉพาะ', 'ตรวจ Box\'s M, Levene และ **sphericity** (Mauchly, ε)',
        'อ่าน interaction time × group และ simple effects', 'ปรับรูปข้อมูล wide ↔ long', 'สร้าง linear mixed model เลือก covariance structure (UN/CS/AR1)'))
    d.s('Study design: BMD 3 เวลา × 2 กลุ่ม', cols(
        bul('BMD วัดที่ baseline, 6 เดือน, 1 ปี', 'กลุ่ม control vs intervention', 'ผู้เข้าร่วม 60 ราย — ครบ 3 เวลา 47 ราย'),
        warn('ถ้าทดสอบแยกทีละเวลา', 'การวัดซ้ำในคนเดียวกัน correlated', 'เพิ่ม type I error', 'ไม่ได้ทดสอบว่ากลุ่มเปลี่ยนตามเวลาต่างกันหรือไม่ (**interaction**)')),
        note('Sphericity', 'ความแปรปรวนของผลต่างระหว่างทุกคู่เวลาเท่ากัน', 'mixed model ไม่ต้องการ เพราะกำหนด covariance structure เองได้ และใช้ทุกค่าที่มีแม้มี missing'))
    d.s('สถิติบรรยายและ outliers', cols(
        spss('[[Frequencies]]: Group', '[[Explore]]: Dependent = BMD.1 BMD.2 BMD.3, Factor = Group, Outliers, Boxplots, Normality plots', ref='Box 6.1'),
        bul('case 52 สูงทุกเวลา (0.95, 1.04, 1.02); case 49 สูงที่ 6 เดือน', 'intervention เบ้ขวา (skewness 0.75–1.11) ไม่ผ่าน S–W ที่ baseline และ 6 เดือน',
            '**ไม่ลบค่าเพียงเพราะสูง** → ตรวจ standardized residual เกิน ±3')))
    d.s('GLM Repeated Measures', spss('[[Analyze → General Linear Model → Repeated Measures]]', 'Within-Subject Factor Name = Time, Levels = 3 → Add → Define',
        'Within-Subjects Variables = BMD.1 BMD.2 BMD.3; Between-Subjects Factor = Group', 'Plots: Horizontal = Time, Separate Lines = Group; Save: Standardized residuals',
        'EM Means: Group, Time, Group*Time, Compare main effects (Bonferroni)', 'Options: Descriptives, Effect size, Homogeneity tests', ref='Box 6.2'))
    d.s('Assumption: Box\'s M, Levene, Mauchly', cols(
        table(['Test', 'ทดสอบ', 'ผล'], [['Box\'s M', 'covariance matrix เท่ากันระหว่างกลุ่ม', '—'], ['Levene', 'variance เท่ากันในแต่ละเวลา', '6 เดือนไม่ผ่าน'],
                                       ['Mauchly', 'sphericity', '**P = .009 ไม่ผ่าน**']]),
        bul('ε (Huynh–Feldt) = 0.888 > 0.75 → ใช้แถว **Huynh–Feldt**', 'ε < 0.75 → Greenhouse–Geisser (conservative กว่า)',
            'Mauchly ไวเกินต่อการละเมิดเมื่อ n ใหญ่ และไม่ไวเมื่อ n เล็ก → ดู ε ประกอบเสมอ')))
    d.s('Within-subjects tests: interaction', formula('df = (k − 1) × ε = 2 × 0.888 = 1.776   ·   error df = (k − 1)(N − g) × ε = 90 × 0.888 = 79.92'),
        report('มี interaction ระหว่างเวลากับกลุ่มอย่างมีนัยสำคัญ (Huynh–Feldt F = 21.20, df = 1.78, 79.92, P < 0.001) รูปแบบการเปลี่ยนแปลง BMD ตามเวลาต่างกันระหว่างสองกลุ่ม'),
        note('Between-subjects effect', 'ค่าเฉลี่ยรวม 3 เวลา (0.845 vs 0.874) บดบังรูปแบบจริง เพราะที่ baseline ไม่ต่าง แต่ 6 เดือนและ 1 ปีต่าง → วิเคราะห์ simple effects'))
    d.s('Simple effects และ profile plot', cols(
        code('''GLM BMD.1 BMD.2 BMD.3 BY Group
  /WSFACTOR=Time 3
  /EMMEANS=TABLES(Group*Time) COMPARE(Group) ADJ(LSD)
  /EMMEANS=TABLES(Group*Time) COMPARE(Time) ADJ(BONFERRONI)
  /WSDESIGN=Time /DESIGN=Group.'''),
        table(['เวลา', 'Control', 'Intervention'], [['Baseline', '0.842', '0.839'], ['6 เดือน', '0.847', '0.894'], ['1 ปี', '0.844', '0.888']], num=(1, 2))),
        p('control เกือบราบ; intervention เพิ่มชัดที่ 6 เดือนแล้วคงที่ — เส้นไม่ขนาน = ภาพของ interaction', 'mute'))
    d.s('Contrast: Difference กับ Repeated', bul('**Difference** (reverse Helmert): เทียบแต่ละระดับกับ **ค่าเฉลี่ยของทุกระดับก่อนหน้า**',
        '**Repeated**: เทียบกับระดับก่อนหน้าทีละคู่', 'หนังสือนิยาม Difference ว่า "เทียบกับเวลาก่อนหน้า" — นั่นคือ Repeated'))
    d.s('ปรับรูปข้อมูล wide → long', cols(
        spss('[[Data → Restructure]] → Restructure selected variables into cases', 'Target = BMD จาก BMD.1 BMD.2 BMD.3, Index = Time, Fixed = ID Group',
             '(หรือเปิด BMD_study_long_file.sav)', '[[Graphs → Legacy → Error Bar → Clustered]]: BMD by Time, clusters = Group', ref='Box 6.4'),
        table(['รูปแบบ', 'โครงสร้าง', 'ใช้กับ'], [['Wide', '1 แถว / 1 คน', 'GLM Repeated Measures'], ['Long', '1 แถว / 1 การวัด', 'Linear Mixed Models']])))
    d.s('Linear mixed model', cols(
        spss('[[Analyze → Mixed Models → Linear]]', 'Subjects = ID, Repeated = Time, Covariance = **Unstructured**', 'Dependent = BMD, Factors = Group Time',
             'Fixed: Group, Time, Group*Time (Include intercept)', 'Estimation: **ML**; Statistics: Parameter estimates, Tests for covariance parameters', ref='Box 6.5'),
        bul('SPSS ตั้ง **ค่าสุดท้าย** เป็น reference: [Group=2] intervention, [Time=3] 1 ปี', 'Intercept 0.880 = intervention ที่ 1 ปี', '[Group=1] = −0.037 คือ control − intervention ที่ 1 ปี',
            'ตรวจ: 0.8798 − 0.0373 − 0.0452 + 0.0467 = 0.844 = control ที่ baseline')))
    d.s('เลือก covariance structure', cols(
        table(['Structure', 'ลักษณะ', 'Parameters'], [['UN', 'ทุก variance/covariance อิสระ', '6'], ['CS', 'variance เท่ากัน, correlation คงที่', '2'], ['AR1', 'correlation ลดตามระยะห่าง', '2']]),
        bul('Δ(−2LL) UN vs CS = −679.743 − (−705.284) = **25.54**, df = 12 − 8 = 4 (χ² วิกฤต 9.49) → P < 0.001',
            'UN มี AIC/BIC ต่ำสุด (smaller is better)', 'CS กับ AR1 มี parameter เท่ากัน → เทียบด้วย AIC/BIC เท่านั้น', 'เปรียบเทียบ fixed effects ต่างกันต้องใช้ **ML** ไม่ใช่ REML')))
    d.s('RM-ANOVA กับ mixed model', table(['', 'RM-ANOVA', 'Linear mixed model'], [
        ['ข้อมูลที่ใช้', '47 รายที่ครบ (listwise)', '60 ราย 167 การวัด'], ['Sphericity', 'ต้องการ (แก้ด้วย ε)', 'ไม่ต้องการ'],
        ['Missing', 'ตัดทั้งราย', 'ใช้ทุกค่า (ภายใต้ MAR)'], ['Covariance', 'กำหนดตายตัว', 'เลือกได้ (UN, CS, AR1…)'], ['ข้อสรุป', 'interaction P < 0.001', 'ตรงกัน']]),
        p('การตัดผู้มี missing 13 จาก 60 ราย (22%) กระทบ generalizability → รายงานและใช้ mixed model ยืนยัน', 'mute'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 6', fix([
        ['§6.5 Mauchly', '"over detects sphericity"', 'ไวเกินต่อการละเมิด sphericity เมื่อ n ใหญ่ ให้ดู ε ประกอบ'],
        ['§6.5 contrasts', 'Difference = เทียบกับเวลาก่อนหน้า', 'Difference เทียบกับค่าเฉลี่ยทุกระดับก่อนหน้า; ทีละคู่คือ Repeated'],
        ['§6.6 fixed effects', 'กลุ่มอ้างอิงคือ control', 'reference = intervention และ 1 ปี; Intercept = intervention ที่ 1 ปี'],
        ['§6.6 covariance', 'UN(3,2) = second (baseline)', 'เวลาที่ 2 คือ 6 เดือน'],
        ['§6.6 −2LL', 'restricted, df = 1, "sum of squared errors"', 'ใช้ ML; df = ผลต่างจำนวน parameter (4); −2LL = −2 × log likelihood']]))
    d.s('Critical appraisal', bul('Sphericity และ homogeneity ผ่านหรือไม่ — ใช้ correction ใด', 'จัดการ missing อย่างไร ตัดผู้ไม่ครบกี่ราย',
        'mixed model เลือก covariance structure อย่างมีเหตุผล (LRT, AIC/BIC) หรือไม่', 'ตีความ main effect ทั้งที่ interaction มีนัยสำคัญหรือไม่'))
    files_slide(d, 'Ch06', [('Syntax week6.sps', 'week6.sps'), ('ข้อมูล BMD_study_wide_file.sav', 'BMD_study_wide_file.sav'), ('ข้อมูล BMD_study_long_file.sav', 'BMD_study_long_file.sav'), ('Output จริงจาก SPSS', 'week6_output.pdf')])
    return d

def ch7():
    d = Deck(7, 'สหสัมพันธ์และการถดถอย', 'Correlation and regression', '197–248', 'weights.sav (n = 550)', '10')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('เลือกใช้ Pearson / Spearman / Kendall และ partial correlation', 'สร้างและตีความ simple และ multiple linear regression',
        'ใช้ dummy variables, ตรวจ multicollinearity และ interaction', 'วินิจฉัย residuals, outliers และ influential points', 'ทดลอง non-linear model และ centring'))
    d.s('Correlation กับ regression', cols(
        table(['', 'Correlation', 'Regression'], [['คำถาม', 'สัมพันธ์แรงแค่ไหน ทิศใด', 'ทำนาย y จาก x ได้อย่างไร'], ['บทบาทตัวแปร', 'ไม่แยก', 'outcome (y) vs explanatory (x)'], ['Causality', 'ไม่บอก', 'ไม่บอก']]),
        bul('Assumption ของ regression:', ['ความสัมพันธ์เชิงเส้น (scatter)', 'residual ปกติ (histogram, P–P)', 'homoscedasticity (ZRESID vs ZPRED)', 'multicollinearity ต่ำ (tolerance/VIF)', 'ไม่มี multivariate outlier (Cook\'s, leverage, Mahalanobis)'])))
    d.s('Scatter matrix และ correlation', cols(
        spss('[[Graphs → Legacy → Scatter/Dot → Matrix]]: weight, length, headc', '[[Analyze → Correlate → Bivariate]]: Pearson, Kendall\'s tau-b, Spearman', '[[Correlate → Partial]]: weight, headc controlling for length', ref='Box 7.2–7.3'),
        bul('weight–head circumference **r = 0.62** (หนังสือ §7.1.5 พิมพ์ 0.32)', 'Kendall τ_b = 0.540 = P(concordant) − P(discordant)', '→ concordant ≈ (1 + 0.54)/2 = **77%** (หนังสือว่า 54%)')))
    d.s('อิทธิพลของช่วงข้อมูล', cols(
        spss('[[Data → Select Cases]] → If: `length < 55`', 'รัน Bivariate Correlations ซ้ำ', 'เสร็จแล้วกลับ **All cases**', ref='Box 7.4'),
        bul('r ขึ้นกับช่วง (variance) ของ x', 'ช่วงแคบ → สัดส่วน noise สูงขึ้น → r ลดลง แม้ slope ไม่เปลี่ยน', 'เทียบ r ได้เฉพาะเมื่อมาจาก random sample ที่มีช่วงเหมือนกัน')))
    d.s('Simple linear regression', cols(
        spss('[[Analyze → Regression → Linear]]: Dependent = weight, Independent = length', 'Method = Enter; Statistics: Confidence intervals', 'Scatter + Fit Line at Total (Linear, CI: Mean)', ref='Box 7.6–7.7'),
        formula('Weight = −5.412 + 0.178 × Length')),
        bul('ยาวขึ้น 1 cm หนักขึ้นเฉลี่ย 0.178 kg; ที่ 55 cm ทำนาย 4.38 kg', 'intercept −5.412 = ค่าที่ length = 0 ไม่มีความหมายทางคลินิก',
            'R² = 0.51 (R = 0.71); Std. error of estimate = √MS_residual'))
    d.s('ตาราง ANOVA ของ regression', table(['แหล่ง', 'ความหมาย'], [['Regression (due to)', '**อธิบายได้** ด้วยโมเดล'], ['Residual (about)', '**อธิบายไม่ได้**'], ['F', 'MS_reg / MS_res มีค่า ≥ 0 (น้อยกว่า 1 ได้)']]),
        warn('หนังสือ §7.2', 'เขียน due/about กลับด้าน, F "มีช่วง 1 ถึงค่ามาก", "adjusted R value" (ที่ถูก adjusted R²)', 'Std. error of estimate ไม่ใช่ SE "ที่ค่าเฉลี่ย length"'))
    d.s('Hierarchical regression: length + gender', cols(
        spss('[[Recode]] gender (1=0, 2=1) → gender2; parity (0=0, 1 thru 3=1) → parity2', '[[Linear]]: Block 1 = length → Next → Block 2 = gender2', 'Statistics: R squared change, CI', ref='Box 7.8'),
        bul('Weight = −4.563 + 0.165 × Length − 0.251 × Gender', 'ที่ความยาวเท่ากัน หญิงเบากว่าชาย 0.251 kg (95% CI 0.181–0.321)', 'เส้นสองเพศขนานกัน',
            'MS_reg ลดจาก 101.1 เป็น 54.6 เพราะ **df เพิ่ม** (SS_reg เพิ่มจริง) — ไม่ใช่เพราะ "อธิบายได้มากขึ้น"')))
    d.s('Dummy variables และ multicollinearity', cols(
        bul('ตัวแปร k กลุ่มใช้ dummy **k − 1** ตัว (ใส่ครบ k = perfect collinearity กับ constant)', 'กลุ่มที่ทุก dummy = 0 คือกลุ่มอ้างอิง',
            'parity2 (binary) ดีพอ: Adj R² เท่ากัน (0.556) แต่ใช้ parameter น้อยกว่า'),
        bul('Tolerance = 1 − R²_j, VIF = 1/tolerance', 'สัญญาณ: tolerance < 0.2 หรือ VIF ≥ 4 (ระวังเมื่อ < 0.5)', 'headc อยู่บน pathway เดียวกับ length → alternative outcome',
            'เพิ่ม R² เพียง 3.7% (ของ variation ใน **weight**) แต่ SE ของ length เพิ่ม ~29% → ตัดออก')))
    d.s('Interaction และ centring', cols(
        spss('[[Split File]] by gender2 → regression แยกเพศ', '[[Compute]] `headxgen = headc * gender2`', 'Block 1 = length gender2 parity2 headc; Block 2 = headxgen', ref='Box 7.10'),
        bul('slope ของ headc ในเพศหญิงต่ำกว่าชาย 0.065 kg/cm', 'interaction term สัมพันธ์สูงกับตัวแปรตั้งต้น → SE พอง', 'แก้ด้วย **centring** ก่อนคูณ',
            'ทางปฏิบัติ: ตัด headc และ interaction เพราะโมเดล over-fitted')))
    d.s('Residuals, outliers และ remote points', cols(
        spss('Linear: weight on length gender2 parity2', 'Statistics: Collinearity diagnostics, Casewise (outside 3 SD)', 'Plots: *ZRESID vs *ZPRED, Histogram, P–P', 'Save: standardized residuals, Mahalanobis, Cook\'s, Leverage', ref='Box 7.11'),
        bul('residual ใกล้ปกติ และ homoscedastic', 'Cook\'s < 1, Mahalanobis < 16.27 → ไม่มี influential outlier', 'casewise outlier อยู่แถว **243** (ID L266) — หนังสือ 404 เพราะเรียงแถวต่าง',
            'คาด residual นอก ±3 SD = 0.27% × 550 ≈ **1.5 ราย** (หนังสือว่า 1% → 5 ราย)')))
    d.s('Non-linear regression', cols(
        spss('[[Analyze → Regression → Curve Estimation]]: weight vs length; Linear, Logarithmic, Quadratic, Exponential', '[[Compute]]: lencent = length − 54.841; lencntsq = lencent²', ref='Box 7.12'),
        bul('Exponential: **Weight = b₀ · e^(b₁·Length)** (หนังสือเขียน a + b·e^length)', 'centring: tolerance 0.001 → 0.973 โดย R² ไม่เปลี่ยน', 'พจน์กำลังสอง P = 0.863 → โมเดลเชิงเส้นเหมาะสมที่สุด')))
    d.s('รายงานผล', report('ความยาวเพียงตัวเดียวอธิบายความแปรปรวนของน้ำหนักที่ 1 เดือนได้ 51% (ยาวขึ้น 1 cm หนักขึ้น 0.18 kg) เมื่อปรับความยาวแล้ว ทารกหญิงเบากว่าชาย 0.25 kg (95% CI 0.18–0.32) และทารกที่มีพี่หนักกว่า singleton (t = 3.41, df = 546, P < 0.001); โมเดล length + gender + parity มี adjusted R² = 0.556'),
        note('ขอบเขตการใช้', 'length 48–62 cm — ไม่ควรทำนายนอกช่วง และใช้กับทารกครบกำหนดเท่านั้น', 'Table 7.6: R² = 0.51 สำหรับ step 1 (0.71 คือ R)'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 7', fix([
        ['§7.1.2 Kendall', '0.540 = 54% concordant', 'τ = ผลต่างสัดส่วน; concordant ≈ 77%'], ['§7.1.5', 'weight–head r = 0.32', 'r = 0.62'],
        ['§7.2.1, ANOVA', 'about regression = explained; F ≥ 1', 'due to regression = explained; F ≥ 0'], ['§7.2.4–7.2.5', 'adjusted R; SE ที่ mean length', 'adjusted R²; √MS residual'],
        ['§7.3.5–7.3.7', 'MS reg ลดเพราะอธิบายได้มากขึ้น', 'SS reg เพิ่ม แต่ df เพิ่ม'], ['§7.3.11', '3.7% of variation in length', 'in weight'],
        ['§7.5', '1% นอก ±3 SD, คาด 5 ราย', '0.27%, ≈ 1.5 ราย'], ['§7.9', 'a + b·e^length', 'b₀·e^(b₁·length)'], ['Table 7.6', 'R² = 0.71', 'R² = 0.51']]))
    d.s('Critical appraisal', bul('ขนาดตัวอย่างพอสำหรับจำนวน predictor หรือไม่ (Table 7.2)', 'มี collinearity ที่ลดความแม่นหรือไม่ (tolerance ≥ 0.93 ในโมเดลสุดท้าย)',
        'มี alternative outcome อยู่ในโมเดลหรือไม่ (headc)', 'ตรวจ residual และ influential points หรือไม่', 'ทำนายนอกช่วงข้อมูลหรือไม่'))
    files_slide(d, 'Ch07', [('Syntax week7.sps', 'week7.sps'), ('ข้อมูล weights.sav', 'weights.sav'), ('Output จริงจาก SPSS', 'week7_output.pdf')])
    return d

def ch8():
    d = Deck(8, 'อัตราและสัดส่วน', 'Rates and proportions', '249–286', 'surgery.sav, therapy.sav, health-camp.sav', '11')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('แยก rate, incidence, prevalence และ proportion', 'ใช้ Crosstabs: chi-square, Fisher\'s exact, exact/Monte Carlo',
        'คำนวณ 95% CI ของสัดส่วนและผลต่าง', 'ทดสอบ trend, คำนวณ NNT', 'ใช้ McNemar กับข้อมูลจับคู่'))
    d.s('Rate, incidence, prevalence', cols(
        table(['คำ', 'นิยาม'], [['Incidence', 'ผู้ป่วยรายใหม่ / ประชากรเสี่ยงในช่วงเวลา'], ['Prevalence', 'ผู้ป่วยทั้งหมด / ประชากรเสี่ยง'], ['Proportion / %', 'ใช้กับตัวอย่างที่ไม่ได้สุ่มจากประชากร']]),
        bul('surgery.sav เป็นทารกที่มาผ่าตัดติดต่อกัน → รายงานเป็น **%** ไม่ใช่ incidence', 'Assumption ของ χ²:', ['แต่ละ observation อิสระ อยู่ในตารางครั้งเดียว', 'expected > 5 ใน ≥ 80% ของ cell และทุก cell > 1'])),
        formula('expected = row total × column total / grand total'))
    d.s('ตาราง 2 × 2: gender กับ prematurity', cols(
        spss('[[Analyze → Descriptive Statistics → Crosstabs]]', 'Row = gender2 (explanatory), Column = prematur (outcome)', 'Statistics: Chi-square; Cells: Observed, Expected, **Row %**', ref='Box 8.3'),
        report('ทารกชายคลอดก่อนกำหนดมากกว่าทารกหญิงอย่างมีนัยสำคัญ (40.2% vs 20.3%, Fisher\'s exact P = 0.017)', 'ผลต่าง 19.9% (95% CI 5.1–34.7%)')),
        note('อ่านแถวใด', 'expected ต่ำสุด 18.8 → Pearson ใช้ได้', 'Fisher\'s exact ให้ **ค่า P อย่างเดียว ไม่มีค่า χ²**', 'เกณฑ์เลือกคือ expected count (Box 8.2) ไม่ใช่ n > 1000'))
    d.s('CI ของสัดส่วน: ดู CI ของผลต่าง', bul('CI ของสองกลุ่ม 29.6–50.8% กับ 10.0–30.6% ซ้อนกันเล็กน้อย', 'การซ้อนกันเล็กน้อย **ไม่ได้แปลว่าไม่มีนัยสำคัญ**',
        'CI ของผลต่าง 5.1–34.7% ไม่คร่อม 0 สอดคล้องกับ P = 0.017'))
    d.s('Cell เล็ก: exact test และการรวมกลุ่ม', cols(
        spss('Crosstabs: Row = place2, Column = prematur, Row %', '[[Exact]]: Monte Carlo (95%, 10000 samples) และ Exact', 'Recode place (L=1, R/O=2) → place3 แล้วทำซ้ำ', ref='§8.7'),
        bul('กลุ่ม overseas มี 9 ราย (expected 2.73)', 'Monte Carlo P = .075 เท่ากับ asymptotic **โดยบังเอิญ** — ต้องตั้ง seed (`SET RNG=MC SEED=624387341`)', 'Exact test จริง P = **.079**',
            'จำนวน cell สูงสุด ≈ n/20 = 7; รวมกลุ่มเมื่อ cell < 10 ถ้ามีเหตุผล')))
    d.s('ตารางใหญ่และการเปรียบเทียบหลายคู่', bul('prematurity × procedure (3 กลุ่ม): เปรียบเทียบรายคู่เพิ่ม type I error',
        'Bonferroni: α = 0.05/3 = 0.017', 'P รายคู่ที่หนังสือรายงาน (0.011, 0.031, 1.0) เป็น continuity correction — Fisher\'s exact = **.007, .022, 1.000**',
        'ทางเลือก: 95% CI ของแต่ละสัดส่วน (Table 8.12) แสดงเป็นกราฟ'))
    d.s('LOS quintiles และ chi-square trend', cols(
        spss('[[Transform → Visual Binning]]: lengthst → losq; Equal Percentiles, 4 cutpoints', 'Crosstabs: Row = losq (ordered), Column = infect, Row %', 'Clustered bar chart: % of cases', ref='Box 8.6–8.7'),
        bul('Pearson (df 4): มี quintile ใดต่างบ้าง ไม่สนลำดับ', '**Linear-by-linear (df 1)**: แนวโน้มตามลำดับ → ตรงคำถามกว่า', 'อัตราติดเชื้อเพิ่มตาม LOS (P = 0.002)',
            'omnibus P = 0.033 **ไม่บอก** ว่าคู่ใดต่าง (หนังสือสรุปว่า quintile ต่ำสุดต่างจากสูงสุด)')))
    d.s('Number needed to treat', cols(
        spss('`therapy.sav`: Crosstabs Row = outcome1–3, Column = group', 'Cells: Column %; Statistics: Chi-square'),
        formula('ARR = p_control − p_treat   ·   NNT = 1 / ARR → ปัดขึ้น')),
        bul('disability: NNT = 7.1 → **8** (ปัดขึ้นเสมอ; หนังสือปัดเป็น 7)', 'ต้องให้ new therapy ~8 รายจึงป้องกัน disability ได้เพิ่ม 1 ราย', 'death: 2 cell expected = 4 (50%) → Fisher\'s exact',
            'rule of three (3/n) ให้ 3% ต่ำกว่า exact 3.6% → **ไม่ conservative**'))
    d.s('ข้อมูลจับคู่: McNemar\'s test', cols(
        spss('`health-camp.sav`: Crosstabs Row = before, Column = after', 'Statistics: **McNemar**; Cells: Total %', 'ทำซ้ำกับ before2 × after2', ref='Box 8.9'),
        bul('เด็กคนเดิมตอบสองครั้ง → ไม่อิสระ', 'McNemar ใช้เฉพาะ discordant pairs (b, c)', 'ทดสอบว่าการเปลี่ยนสองทิศเท่ากันหรือไม่')),
        report('สัดส่วนเด็กที่รู้วิธีจัดการโรคเพิ่มจาก 34.9% เป็น 61.6% (เพิ่ม 26.7%, 95% CI 14.5–39.0%, McNemar P < 0.001) ส่วนความรู้เรื่องยา rescue เปลี่ยนจาก 65.1% เป็น 67.4% (P = 0.84)'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 8', fix([
        ['ตลอดบท', '"Fisher\'s exact test chi-square value"', 'Fisher ให้ค่า P อย่างเดียว'], ['Table 8.4', 'Pearson ใช้เมื่อ n > 1000', 'เกณฑ์คือ expected count (Box 8.2)'],
        ['§8.10', 'P รายคู่ 0.011, 0.031, 1.0', 'เป็น continuity correction; Fisher = .007, .022, 1.000'], ['§8.12', 'สรุปคู่ที่ต่างจาก omnibus P = 0.033', 'omnibus ไม่บอกคู่ที่ต่าง'],
        ['§8.13 NNT', 'ปัด to nearest = 7', 'ปัดขึ้น → 8'], ['§8.13 rule of three', '3/n "conservative"', '3% ต่ำกว่า exact 3.6%'], ['§8.7', 'Monte Carlo "identical" กับ asymptotic', 'บังเอิญ; exact .079']]))
    d.s('Critical appraisal', bul('cell เล็กทำให้ P เอนเอียงหรือไม่ → exact test หรือรวมกลุ่ม', 'missing data มีผลอย่างไร (place หาย 9/141 = 6.4% → N = 132)',
        'แสดงผลต่างพร้อม 95% CI หรือไม่', 'ข้อมูลจับคู่ใช้ McNemar หรือไม่', 'NNT รายงานพร้อม CI ของ ARR หรือไม่'))
    files_slide(d, 'Ch08', [('Syntax week8.sps', 'week8.sps'), ('ข้อมูล surgery.sav', 'surgery.sav'), ('ข้อมูล therapy.sav', 'therapy.sav'), ('ข้อมูล health-camp.sav', 'health-camp.sav'), ('Output จริงจาก SPSS', 'week8_output.pdf')])
    return d

DECKS = [ch5, ch6, ch7, ch8]
