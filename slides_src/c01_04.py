from gen import *

def ch1():
    d = Deck(1, 'การสร้างไฟล์ข้อมูล SPSS และเตรียมข้อมูลก่อนวิเคราะห์',
             'Creating an SPSS data file and preparing to analyse the data', '1–23', 'surgery.sav (n = 141)', '1')
    d.title()
    d.s('เป้าหมายการเรียนรู้ (CLO ของบท)', bul(
        'จำแนกตัวแปรได้ 3 มิติ: **ระดับการวัด** (nominal / ordinal / scale), **categorical vs continuous** และ **บทบาท** outcome / explanatory / intervening',
        'ตั้งค่า **Variable View** ให้ถูก: Type, Decimals, Label, Values, Missing, Measure',
        'ตรวจคุณภาพข้อมูล (Box 1.5–1.6) และแยก **system missing** ออกจากค่า valid',
        'Recode string → numeric ด้วย **Paste** แล้วเก็บ syntax เป็นหลักฐาน (§1.9 Documentation)',
        'รายงานตัวเลขตามกฎ **Table 1.8** และตอบคำถาม critical appraisal (Box 1.11)'))
    d.s('ทำไมต้องจัดข้อมูลก่อนวิเคราะห์', cols(
        bul('ข้อมูลทารก 141 รายที่ผ่าตัดในโรงพยาบาลเด็ก', 'ตัวแปร `place` เก็บเป็น **String** และใช้ "." แทนค่าที่หาย',
            'ตัวแปร string ไม่มี system missing → SPSS นับ "." เป็นอีกกลุ่มหนึ่งที่ **valid**',
            'ผล: Valid Percent ของทุกกลุ่มต่ำกว่าความจริง'),
        table(['ค่า', 'Frequency', 'Valid %'], [['"."', 9, '6.4'], ['L', 90, '63.8'], ['O', 9, '6.4'], ['R', 33, '23.4'], ['Total', 141, '100.0']], num=(1, 2)),
        cls='w6040'),
        warn('ข้อสังเกต', 'Local แสดง 63.8% ทั้งที่ควรเป็น 68.2% ของผู้ที่มีข้อมูล (90/132)'))
    d.s('ระดับการวัดใน Variable View', cols(
        table(['Measure', 'ความหมาย', 'ตัวอย่าง'], [
            ['Nominal', 'กลุ่มไม่มีลำดับ', 'เพศ, สถานที่เกิด, ชนิดผ่าตัด'],
            ['Ordinal', 'กลุ่มมีลำดับ', 'ระดับความเครียด 5 ระดับ, LOS ที่ตัดเป็นช่วง'],
            ['Scale', 'ต่อเนื่อง (interval/ratio)', 'น้ำหนัก, อายุครรภ์, °F, อายุ']]),
        bul('การจำแนกเพื่อเลือกสถิติ:', ['Continuous', 'Categorical–binary', 'Categorical–non-ordered', 'Not used (เช่น รหัส id)'],
            'Measure ผิด → เมนูกราฟ/สถิติบางอย่างเลือกตัวแปรไม่ได้หรือให้ผลผิด')))
    d.s('ตรวจ Variable View ของ surgery.sav', table(
        ['Name', 'Type ในไฟล์', 'Measure ในไฟล์', 'ควรเป็น', 'การจำแนก'], [
            ['id', 'Numeric', 'Scale', 'Nominal', 'ไม่ใช้วิเคราะห์'],
            ['gender', 'String', 'Nominal', 'Nominal', 'Categorical–binary'],
            ['place', 'String', 'Nominal', 'Nominal', 'Categorical (3 กลุ่ม)'],
            ['birthwt / lengthst', 'Numeric', 'Scale', 'Scale', 'Continuous'],
            ['gestatio', 'Numeric', '!!Ordinal!!', '**Scale**', 'Continuous'],
            ['infect / prematur', 'Numeric', '!!Scale!!', '**Nominal**', 'Categorical–binary'],
            ['surgery', 'Numeric', 'Nominal', 'Nominal', 'Categorical (3 กลุ่ม)']]),
        p('ไฟล์ต้นฉบับตั้ง Measure ผิด 3–4 ตัว — ให้นักศึกษาหาเองก่อนเฉลย', 'mute'))
    d.s('กฎการตั้งชื่อตัวแปร', cols(
        table(['ชื่อ', 'ใช้ได้?', 'เหตุผล'], [
            ['`birth weight`', '✗', 'มีช่องว่าง'], ['`birth_weight`', '✓', 'ขึ้นต้นด้วยตัวอักษร'],
            ['`2nd_visit`', '✗', 'ต้องขึ้นต้นด้วยตัวอักษร'], ['`bw%`', '✗', 'ห้ามใช้ %'],
            ['`los.` / `gest_`', '✗', 'ไม่ควรลงท้ายด้วย . หรือ _'], ['`q1_hrs`', '✓', 'คำถามเต็มใส่ใน Label']]),
        bul('ชื่อสั้น จำง่าย ใช้ซ้ำได้ใน syntax', 'รายละเอียดทั้งหมดใส่ใน **Label** และ **Values**',
            'โครงสร้างไฟล์: **1 แถว = 1 ผู้เข้าร่วม** (wide); matched pair อยู่แถวเดียวกัน',
            'ลบชื่อ/ที่อยู่ออกจาก working file')))
    d.s('Recode string → numeric ด้วย Paste', cols(
        spss('[[Transform → Recode into Different Variables]]', 'เลือก Place of birth → Name = `place2`, Label → [[Change]]',
             '[[Old and New Values]]: L→1, R→2, O→3 (กด Add ทุกคู่)', 'กด **[[Paste]]** (ไม่ใช่ OK) → [[Run → All]]', ref='Box 1.9'),
        code('''RECODE place ('L'=1) ('R'=2) ('O'=3) INTO place2.
VARIABLE LABELS place2 'Place of birth recoded'.
VALUE LABELS place2 1 'Local' 2 'Regional' 3 'Overseas'.
RECODE gender ('M'=1) ('F'=2) INTO gender2.
VALUE LABELS gender2 1 'Male' 2 'Female'.
FORMATS place2 gender2 (F1.0).
VARIABLE LEVEL place2 gender2 infect prematur surgery (NOMINAL)
  /gestatio (SCALE).
EXECUTE.''')))
    d.s('กับดักใน Box 1.9: ตัวอักษร O กับเลข 0', warn('หนังสือพิมพ์ Old Value ของ Overseas เป็น "0" (เลขศูนย์)',
        'ค่าในไฟล์คือ **ตัวอักษร O** → คำสั่ง `(\'0\'=3)` ไม่ตรงกับข้อมูลใดเลย',
        'ทารก Overseas 9 รายกลายเป็น system missing: valid เหลือ 123, missing 18, เหลือแค่ 2 กลุ่ม (Local 73.2%, Regional 26.8%)',
        '**SPSS ไม่แจ้ง error** — ยืนยันจากการรันจริง'),
        ok('นิสัยที่ต้องฝึก', 'รัน **Frequencies ซ้ำทุกครั้งหลัง recode** และเทียบจำนวนกับตัวแปรเดิม'))
    d.s('Frequencies หลัง recode', cols(
        table(['place2', 'n', 'Valid %'], [['Local', 90, '68.2'], ['Regional', 33, '25.0'], ['Overseas', 9, '6.8'], ['Valid', 132, ''], ['System missing', 9, '']], num=(1, 2)),
        report('จากทารก 132 รายที่มีข้อมูลสถานที่เกิด 90 ราย (68.2%) เกิดในพื้นที่ 33 ราย (25.0%) มาจากต่างจังหวัด และ 9 ราย (6.8%) มาจากต่างประเทศ ไม่มีข้อมูล 9 ราย',
               'ใช้ **valid percent**, ทศนิยม 1 ตำแหน่ง (n > 100), ไม่มีช่องว่างหน้า %, ระบุจำนวน missing')))
    d.s('ตรวจช่วงค่าและ missing (Box 1.6)', cols(
        spss('[[Analyze → Descriptive Statistics → Descriptives]]', 'เลือก birthwt, gestatio, lengthst → OK', 'ดู N, Minimum, Maximum, Valid N (listwise)'),
        table(['ตัวแปร', 'n', 'ช่วง', 'Mean (SD)'], [
            ['birthwt (g)', 139, '1150–3900', '2464.0 (514.6)'], ['gestatio (wk)', 133, '30–41', '36.6 (2.0)'], ['lengthst (d)', 132, '0–244', '38.1 (35.8)']], num=(1,))),
        note('ค่าที่ต้องตรวจกับเวชระเบียน', 'id 32: LOS = 0 วัน (ผ่าตัดแต่ไม่ได้นอน รพ.?)  ·  id 120 = 211 วัน, id 121 = 244 วัน',
             'หาเคสด้วย [[Data → Sort Cases]] หรือ [[Select Cases]] — **ห้ามแก้/ลบค่าโดยไม่มีหลักฐานจากต้นฉบับ**',
             'Valid N listwise = 126 คือทารกที่มีข้อมูลครบทั้ง 3 ตัวแปร'))
    d.s('บทบาทของตัวแปร (§1.4, Table 1.1)', cols(
        table(['บทบาท', 'ความหมาย'], [['Outcome', 'ตัวแปรผล / dependent (แกน y)'], ['Explanatory', 'ปัจจัย / exposure / independent'],
                                      ['Intervening', 'อยู่บนเส้นทางระหว่าง explanatory กับ outcome (alternative outcome)']]),
        bul('RCT ยาลดความดัน: outcome = SBP ที่ 12 สัปดาห์, explanatory = กลุ่มการรักษา',
            'surgery.sav: outcome = lengthst, explanatory = infect → t-test / Mann–Whitney (บทที่ 3)',
            '**Case–control**: สถานะโรคเป็นตัวกำหนดการเลือก → บทบาทสลับ (โรค = explanatory, การสัมผัส = outcome)',
            'hay fever กับ asthma อยู่บน allergic pathway เดียวกัน → ไม่ควรใส่เป็น explanatory')))
    d.s('ข้อมูลสูญหาย (§1.11)', cols(
        table(['ชนิด', 'ความหมาย'], [['MCAR', 'หายแบบสุ่มสมบูรณ์ ไม่เกี่ยวกับตัวแปรใด'], ['MAR', 'หายสัมพันธ์กับตัวแปรอื่นที่วัดได้'], ['MNAR', 'หายสัมพันธ์กับค่าที่หายเอง (เช่น ป่วยหนักจึงไม่มาติดตาม)']]),
        bul('Numeric: เว้นว่าง = system missing "." หรือกำหนด user missing เช่น 999 ใน [[Missing]]',
            '**LOCF** สมมติค่าไม่เปลี่ยนหลังวัดครั้งสุดท้าย → variance ต่ำเกินจริง และอาจเกิด bias',
            'mean/median imputation ก็ลด variance เช่นกัน', 'รายงานจำนวน missing และเทียบลักษณะผู้ที่หายกับผู้ที่อยู่ครบเสมอ')))
    d.s('กฎการรายงานตัวเลข (Table 1.8)', cols(
        table(['สถานการณ์', 'กฎ'], [['ร้อยละ, n > 100', 'ทศนิยม 1 ตำแหน่ง'], ['ร้อยละ, n < 100', 'ไม่ใช้ทศนิยม'], ['n < 20', 'ไม่ควรรายงานเป็นร้อยละ'],
                                     ['mean, SD', 'เพิ่มจากหน่วยวัด 1 ตำแหน่ง'], ['P ≥ 0.05', '2 ตำแหน่ง เช่น P = 0.06'], ['SPSS แสดง .000', 'รายงาน **P < 0.001**']]),
        warn('แก้ประโยคผิด', '"P = 0.000" → P < 0.001', '"35 %" → 35%', '"11.36% (n = 44)" → 11%', 'SPSS แสดง .000 เมื่อ P < 0.0005 จึงรายงาน P < 0.0001 ตามหนังสือไม่ได้')))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 1', fix([
        ['Box 1.9', 'Old Value = 0 (เลขศูนย์)', 'พิมพ์ตัวอักษร O ถ้าใช้ 0 Overseas หายเป็น missing โดยไม่มี error'],
        ['surgery.sav place', 'missing เก็บเป็น string "."', 'string มี system missing ไม่ได้ ต้อง recode เป็น numeric'],
        ['Table 1.5', '"One-sample sign test", "Two sample t-test"', 'one-sample t ↔ Wilcoxon signed rank; paired t ↔ sign/Wilcoxon'],
        ['§1.5', '"accept the null hypothesis"', '"ไม่ปฏิเสธ H₀" (fail to reject) และรายงาน CI คู่กันเสมอ'],
        ['Table 1.8', 'รายงาน 0.000 เป็น P < 0.0001', 'รายงาน P < 0.001'],
        ['ทั้งเล่ม', 'หน้าจอเป็น SPSS v21', 'ทดลองทุก Box บนรุ่นที่ติดตั้งจริง']]))
    d.s('Critical appraisal (Box 1.11)', bul(
        'ระบุวิธีทางสถิติและชื่อ/รุ่นโปรแกรมหรือไม่',
        'มีตัวแปรที่เป็น alternative outcome ถูกใส่เป็น explanatory หรือไม่ (hay fever–asthma)',
        'ตัดผู้เข้าร่วมออกโดยไม่บอกเหตุผล → อาจเป็น MNAR', 'รายงาน sample size calculation หรือไม่ — "ไม่พบความต่าง" ≠ "เท่ากัน" (type II error)',
        'รายงาน P = 0.000 หรือ P อย่างเดียวโดยไม่มี mean difference และ 95% CI'))
    files_slide(d, 'Ch01', [('Syntax week1.sps', 'week1.sps'), ('ข้อมูล surgery.sav', 'surgery.sav'), ('ข้อมูลหลัง recode surgery_clean.sav', 'surgery_clean.sav'), ('Output จริงจาก SPSS', 'week1_output.pdf')])
    return d

def ch2():
    d = Deck(2, 'สถิติเชิงพรรณนาและการตรวจความปกติ', 'Descriptive statistics and checking for normality', '24–51', 'surgery.sav (ต่อจากบทที่ 1)', '2–3')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul(
        'ใช้ **Explore** สรุปค่ากลาง การกระจาย และรูปร่างของการแจกแจง',
        'ตัดสินความปกติจากหลายหลักฐาน: mean vs median, ±2 SD, skewness/kurtosis, test, กราฟ',
        'เลือกรายงาน **mean (SD)** หรือ **median (IQR)** ให้ตรงกับการแจกแจง',
        'ทำ **log transformation** และ back-transform เป็น geometric mean พร้อม 95% CI'))
    d.s('ทำไมต้องสนใจการแจกแจงปกติ', cols(
        bul('Parametric test มีอำนาจสูงกว่า rank-based test (~5%) เมื่อ n ไม่เล็ก', 'มีวิธีให้เลือกมากกว่า และ mean/SD สื่อสารง่ายกว่า median/rank',
            'ข้อมูลทางการแพทย์จำนวนมาก **เบ้ขวา** (LOS, ค่าแล็บ, ค่าใช้จ่าย)'),
        table(['ค่าสถิติ', 'ปกติ', 'ตีความ'], [['Skewness', '0', '+ เบ้ขวา, − เบ้ซ้าย'], ['Excess kurtosis', '0', '+ ยอดแหลม/หางหนา, − แบน']]),
        ))
    d.s('Explore: คำสั่งหลักของบทนี้', cols(
        spss('[[Analyze → Descriptive Statistics → Explore]]', 'Dependent List: Birth weight, Gestational age, Length of stay; Display: Both',
             '[[Statistics]]: Descriptives (95%) + Outliers', '[[Plots]]: Boxplots–Factor levels together, Histogram, **Normality plots with tests**',
             '[[Options]]: **Exclude cases pairwise** → OK', ref='Box 2.2'),
        note('listwise vs pairwise', 'listwise: ตัดทุกรายที่ขาดตัวแปรใดตัวหนึ่ง (เหลือ 126) ใช้บรรยายกลุ่มที่เข้า multivariate model',
             'pairwise: แต่ละตัวแปรใช้ข้อมูลที่มีครบ ใช้บรรยายกลุ่มตัวอย่างทั้งหมด')))
    d.s('หลักฐานที่ 1–2: mean vs median และ mean ± 2 SD', cols(
        bul('ถ้าปกติ mean ≈ median (ต่างกันไม่เกิน ~10%)', 'mean ± 2 SD ควรครอบคลุม ~95% ของข้อมูลและเป็นไปได้ทางคลินิก'),
        warn('Length of stay', 'mean 38.1, median 27.0 วัน', 'mean ± 2 SD = **−33.5 ถึง 109.6** วัน', 'ขอบล่างติดลบเป็นไปไม่ได้ ขอบบนต่ำกว่าค่าสูงสุด 244 มาก',
             'SD (35.8) > ครึ่งหนึ่งของ mean สำหรับตัวแปรที่ติดลบไม่ได้ → สัญญาณเบ้ขวา')))
    d.s('หลักฐานที่ 3: Critical value ของ skewness/kurtosis (Table 2.3)', formula('critical value = statistic / SE  → เทียบกับ ±1.96'),
        cols(bul('ใช้ได้ดีเมื่อ n ไม่ใหญ่มาก', 'เมื่อ **n > 100** เกณฑ์ ±1.96 ไวเกินไป ความเบ้เล็กน้อยก็เกินเกณฑ์',
                 'ให้ตัดสินร่วมกับค่าดิบ (skewness/kurtosis ในช่วง −1 ถึง +1) และกราฟ'),
             note('Gestational age', 'skewness −0.59, kurtosis 0.86 อยู่ในช่วง ±1, mean ใกล้ median, n = 133',
                  '→ ใช้ parametric ได้ เพราะ test ทนต่อการเบี่ยงเบนเล็กน้อยเมื่อ n ใหญ่')))
    d.s('หลักฐานที่ 4: Tests of normality', cols(
        bul('H₀: ข้อมูลมาจากการแจกแจงปกติ → **P > 0.05 คือผ่าน**', 'Shapiro–Wilk เหมาะกว่าเมื่อ n < 2000', 'n ใหญ่: test ไวเกิน; n เล็ก: test ไม่มีอำนาจ → ดูกราฟเสมอ',
            '`0.200*` หมายถึง lower bound ของ P (P ≥ 0.200)'),
        warn('Birth weight: Shapiro–Wilk P = 0.056', 'หนังสือ §2.4.7 เขียนว่า "marginally fails" — ผิด', 'P > 0.05 จึงไม่ปฏิเสธความปกติ'),
        ))
    d.s('K–S test: SPSS v21 กับรุ่นใหม่ให้ค่าไม่เท่ากัน', bul(
        'Box 2.3 ใช้ one-sample K–S แบบ **ไม่มี Lilliefors correction** ได้ P = 0.557 (อนุรักษ์นิยมมาก)',
        'SPSS รุ่นใหม่ใส่ Lilliefors ด้วย Monte Carlo 10,000 ตัวอย่าง → P ≈ 0.12–0.14 และเปลี่ยนเล็กน้อยทุกครั้งที่รัน',
        'ข้อสรุปเหมือนเดิม: birth weight ไม่ต่างจากการแจกแจงปกติ'),
        note('สอนว่า', 'ถ้าตัวเลขในจอต่างจากหนังสือ ให้ตรวจว่ารุ่นโปรแกรมและวิธีคำนวณต่างกันหรือไม่ ก่อนสรุปว่าทำผิด'))
    d.s('หลักฐานที่ 5: กราฟ', table(['กราฟ', 'ปกติ', 'Length of stay'], [
        ['Histogram', 'ระฆังสมมาตร', 'ยอดอยู่ใกล้ขอบล่าง หางยาวไปทางขวา'],
        ['Normal Q–Q plot', 'จุดเรียงชิดเส้นตรง', 'โค้งออกจากเส้นชัดที่ปลายบน'],
        ['Detrended Q–Q', 'กระจายรอบ 0 ไม่มีรูปแบบ', 'เป็นรูปตัว U'],
        ['Box plot', 'median กลางกล่อง หนวดยาวเท่ากัน', 'outlier/extreme เรียงด้านบน: case 121 (244), 120 (211), 110 (153)']]),
        p('Gestational age มี outlier ด้านล่าง (case 2, 4, 38, 77, 79, 117) สอดคล้องกับ skewness ติดลบ', 'mute'))
    d.s('สรุปการตัดสินความปกติ (Table 2.5)', table(['หลักฐาน', 'Birth weight', 'Gestational age', 'Length of stay'], [
        ['mean ≈ median', '✓', '✓', '✗'], ['±2 SD สมเหตุสมผล', '✓', '✓', '✗'], ['skew/kurt ในช่วง ±1', '✓', '✓', '✗'],
        ['Shapiro–Wilk', '✓ (P = 0.056)', '✗', '✗'], ['กราฟ', '✓', 'เบ้ซ้ายเล็กน้อย', '✗ เบ้ขวามาก'],
        ['**สรุป**', '**ปกติ** → mean (SD)', '**ใกล้ปกติ** → mean (SD)', '**ไม่ปกติ** → median (IQR)']]))
    d.s('Log transformation', cols(
        spss('[[Transform → Compute Variable]]: Target = `los2`', 'Numeric Expression = `LG10(lengthst)` → OK', 'Variable View: Label, Decimals = 3, Measure = Scale', 'รัน Explore ซ้ำกับ los2', ref='Box 2.4'),
        bul('skewness/SE = −0.52 → **ไม่เบ้แล้ว**, mean ใกล้ median', 'kurtosis/SE = 10.65 ยังยอดแหลม, S–W ยังไม่ผ่าน',
            'kurtosis ไม่ทำให้ mean เอนเอียง → los2 ให้ P ที่ bias น้อยกว่าเมื่อใช้ parametric test',
            '`LG10(0)` หาค่าไม่ได้ — ระวังค่าศูนย์ (id 32)')))
    d.s('Back transformation → geometric mean', formula('10^1.4725 = 29.7 วัน   (95% CI 10^1.4206 ถึง 10^1.5244 = 26.3 ถึง 33.4 วัน)'),
        bul('geometric mean 29.7 ใกล้ median ของข้อมูลเดิม (27.0) มากกว่า mean (38.1)', 'back-transform ได้เฉพาะ mean และ CI',
            '**SD ของ log** back-transform เป็นหน่วยวันโดยตรงไม่ได้'))
    d.s('IQR จาก Explore ปัดตาม format', note('ตาราง Explore แสดง IQR ของ LOS = 22', 'format ของตัวแปรไม่มีทศนิยม Explore จึงปัด',
        'ค่าจริง = Q3 − Q1 = 42.00 − 20.25 = **21.75** (จาก [[Frequencies → Statistics → Quartiles]])', 'หนังสือรายงาน 21.8 ถูกต้อง'),
        report('Length of stay ของทารก 132 ราย มี median 27.0 วัน (IQR 21.8) การแจกแจงเบ้ขวา',
               'Birth weight 139 ราย mean 2464.0 g (SD 514.6)'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 2', fix([
        ['Table 2.1', 'หน่วย gestational age = month', 'สัปดาห์'],
        ['§2.4.3', 'kurtosis ใช้ 1 เป็นจุดแบ่งแหลม/แบน', 'excess kurtosis ของปกติ = 0; บวก = แหลม, ลบ = แบน'],
        ['§2.4.7', 'birth weight "marginally fails" S–W (P = 0.056)', 'P > 0.05 คือผ่าน'],
        ['Box 2.3', 'one-sample K–S P = 0.557', 'รุ่นใหม่ใช้ Lilliefors แบบ Monte Carlo ≈ 0.12–0.14'],
        ['Table 2.6', 'IQR ของ LOS = 21.8 แต่ Explore แสดง 22', '42.00 − 20.25 = 21.75; Explore ปัดตาม format']]))
    d.s('Critical appraisal', cols(
        bul('ตรวจความปกติหลายวิธีและรายงานหรือไม่', 'ใช้ค่ากลาง/การกระจายเหมาะกับการแจกแจงหรือไม่', 'mean ± 2 SD เป็นช่วงที่เป็นไปได้หรือไม่',
            'ถ้าข้อมูลเบ้ mean ถูกประเมินสูง/ต่ำเกินไปหรือไม่'),
        warn('ตัวอย่างบทคัดย่อ', '"% body fat = 37.5 (SD 16.0), n = 50"', 'mean − 2 SD = 5.5% เป็นไปไม่ได้ทางคลินิก → เบ้ขวา',
             'SE = 16.0/√50 = 2.26 — SE ไม่ใช่ตัวบรรยายการกระจาย', 'ควรรายงาน median (IQR) และใช้ non-parametric test')))
    files_slide(d, 'Ch02', [('Syntax week2.sps', 'week2.sps'), ('ข้อมูล surgery_ch2.sav', 'surgery_ch2.sav'), ('Output จริงจาก SPSS', 'week2_output.pdf')])
    return d

def ch3():
    d = Deck(3, 'การเปรียบเทียบสองกลุ่มอิสระ', 'Comparing two independent samples', '52–89', 'babies.sav (n = 256), surgery_ch2.sav', '6 และ 8')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('ตรวจ assumption ของ two-sample t-test ในแต่ละกลุ่ม', 'อ่าน Levene\'s test และเลือกแถว equal / not assumed',
        'รายงาน mean difference, 95% CI และ effect size (Cohen\'s d)', 'เลือก Mann–Whitney U เมื่อข้อมูลไม่ปกติ และรายงาน median (IQR)',
        'ประเมินขนาดตัวอย่างและความเสี่ยง type II error'))
    d.s('Assumption ของ independent-samples t-test', cols(bul(
        'กลุ่มเป็นอิสระต่อกัน แต่ละคนอยู่กลุ่มเดียว', 'แต่ละคนมีค่าในกลุ่มเพียงครั้งเดียว', 'ตัวแปรผลเป็นมาตราต่อเนื่อง',
        'ตัวแปรผล **แจกแจงปกติในแต่ละกลุ่ม**', 'ความแปรปรวนสองกลุ่มใกล้เคียงกัน (ถ้าไม่ ใช้ t ที่ปรับแล้ว)'),
        note('One- หรือ two-sided?', 'ผลอาจเกิดได้ทั้งสองทิศ (ประโยชน์หรืออันตราย) → ใช้ **two-sided** เป็นค่าตั้งต้น',
             'one-sided ต้องกำหนดทิศก่อนเก็บข้อมูล และทิศตรงข้ามต้องเป็นไปไม่ได้')))
    d.s('สถิติบรรยายแยกกลุ่ม', cols(
        spss('เปิด `babies.sav` → [[Analyze → Descriptive Statistics → Explore]]', 'Dependent: Birth weight, Birth length, Head circumference', 'Factor List: **Gender**',
             'Plots: Histogram, Normality plots with tests; Options: Exclude pairwise', ref='Box 3.2'),
        bul('Birth length บันทึกทุก 0.5 cm ในช่วงแคบ 49–52 → histogram เป็นแท่งห่างและแบน (kurtosis ลบ) **ไม่ใช่เบ้**',
            'Head circumference หญิง: case 184 = 29.5 cm, z = −3.44 → univariate outlier 1 ราย', 'outlier 1 รายใน n ใหญ่ กระทบผลน้อย')))
    d.s('Effect size และ variance ratio (Table 3.3)', cols(
        formula('d = (mean₁ − mean₂) / pooled SD'),
        table(['d', 'ขนาด'], [['0.2', 'เล็ก'], ['0.5', 'ปานกลาง'], ['0.8', 'ใหญ่']])),
        bul('ยึดเกณฑ์ใน **Table 3.1** (ข้อความ §3.3.1 ที่ว่า "0.3–0.5 medium" ไม่ตรงกับตาราง)',
            'SPSS (`/ES DISPLAY(TRUE)`) ใช้ pooled SD ถ่วงด้วย n: d = −0.230 (weight), 0.067 (length), 0.511 (head)',
            'variance ratio (มาก/น้อย) < 2 ถือว่าใกล้เคียงกัน'))
    d.s('Independent-Samples T Test', cols(
        spss('[[Analyze → Compare Means → Independent-Samples T Test]]', 'Test Variable(s): Birth weight, Birth length, Head circumference',
             'Grouping Variable: Gender → [[Define Groups]]: 1 และ 2', 'เลือก **Estimate effect sizes** → OK', ref='Box 3.3'),
        bul('**Levene P < 0.05** → อ่านแถว *Equal variances not assumed*', 'ผลต่าง = group 1 − group 2 (ชาย − หญิง)',
            'SPSS รุ่นใหม่แสดง One-Sided p และ Two-Sided p → อ่าน **Two-Sided**')))
    d.s('ผล t-test ของ babies.sav', table(['ตัวแปร', 'Levene P', 'Mean diff (ชาย − หญิง)', '95% CI', 'P'], [
        ['Birth weight (kg)', '0.009 → not assumed', '−0.09', '−0.18 to 0.01', '0.063'],
        ['Birth length (cm)', '—', 'เล็กน้อย', 'คร่อม 0 กว้าง', '0.59'],
        ['Head circumference (cm)', '—', '**0.69**', '**0.36 to 1.02**', '**< 0.001**']]),
        report('ทารกชายมีเส้นรอบศีรษะใหญ่กว่าทารกหญิง 0.69 cm (95% CI 0.36 to 1.02, P < 0.001, d = 0.51) ส่วนน้ำหนักแรกเกิด (P = 0.063) และความยาว (P = 0.59) ไม่ต่างกันอย่างมีนัยสำคัญ'))
    d.s('95% CI: ทำไมไม่ตรงกับ mean ± 1.96 SE', bul(
        'SPSS ใช้ค่าวิกฤต **t** ตาม df เช่น t₁₁₈ = 1.980 แทน 1.96', 'ความต่างยิ่งน้อยเมื่อ n ใหญ่',
        'CI ของ mean สองกลุ่มไม่ซ้อนกัน → ต่างอย่างมีนัยสำคัญสูง', 'CI ซ้อนกันบางส่วน **ไม่ได้แปลว่าไม่มีนัยสำคัญ** → ดู CI ของผลต่าง'),
        note('ข้อมูลในหนังสือ', 'Levene P = 0.007, P = 0.057, mean diff −0.09021 มาจากข้อมูลคนละรุ่น', 'babies.sav ที่แจกได้ 0.009, 0.063, −0.0886 — ข้อสรุปเหมือนเดิม'))
    d.s('Mann–Whitney U: LOS ตาม infection', cols(
        spss('เปิด `surgery_ch2.sav` → Explore: LOS by Infection', '[[Analyze → Nonparametric Tests → Independent Samples]]', 'Fields: Test = LOS, Groups = Infection',
             'Settings: Customize → Mann–Whitney U → Run', 'เทียบกับ [[Legacy Dialogs → 2 Independent Samples]]', ref='Box 3.8'),
        bul('ทั้งสองกลุ่มเบ้ขวามาก (skewness > 2), ไม่ผ่าน S–W', 'มี outlier รุนแรง (ห่าง mean 6.36 SD)', '→ ใช้ rank-based test')))
    d.s('เมนูใหม่กับ Legacy ให้ U ต่างกัน — ไม่ผิด', table(['', 'เมนูใหม่', 'Legacy'], [['U', '2690', '1470'], ['W', '4068', '4710'], ['Z', '2.843', '−2.843'], ['P', '0.004', '0.004']], num=(1, 2)),
        bul('อ้างกลุ่มต่างกัน: U₁ + U₂ = n₁n₂ = 80 × 52 = **4160**', 'W = ผลรวม rank ของกลุ่มหนึ่ง', 'Z ต่างแค่เครื่องหมาย → **P เท่ากัน**'))
    d.s('รายงานผล Mann–Whitney (Table 3.11)', report('Length of stay: no infection (n = 80) median 22.5 วัน (IQR 19.8); infection (n = 52) median 37.0 วัน (IQR 28.5); P = 0.004 (Mann–Whitney U test)',
        'ทารกที่ติดเชื้อนอนโรงพยาบาลนานกว่าอย่างมีนัยสำคัญ (mean rank 78.23 vs 58.88)'),
        note('IQR', 'Explore ปัดตาม format เป็น 20 และ 29', 'ค่าจริงจาก Frequencies: 38.75 − 19.00 = 19.75 และ 49.75 − 21.25 = 28.50'))
    d.s('ขนาดตัวอย่างและ type II error', bul(
        'effect size ของ birth weight เล็ก (~0.2–0.3) ต้องใช้ > 200 คนต่อกลุ่ม แต่การศึกษานี้มี 119 และ 137',
        'สรุปว่า "ไม่พบความต่างที่มีนัยสำคัญ" ไม่ใช่ "น้ำหนักเท่ากัน"', 'รายงาน 95% CI ของผลต่าง (−0.18 to 0.01 kg) ให้ผู้อ่านเห็นขนาดที่เป็นไปได้'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 3', fix([
        ['§3.3.1', '"0.3–0.5 medium"; pooled SD = "average"', 'ยึด 0.2 / 0.5 / 0.8; pooled SD เป็น root mean square ถ่วงด้วย n'],
        ['หน้า 63', '"P less than 0.05 … not significantly different from normal"', 'ต้องเป็น greater than'],
        ['Independent Samples Test', 'Levene 0.007, P 0.057, diff −0.09021', 'babies.sav ได้ 0.009, 0.063, −0.0886'],
        ['§3.7', 'CI = mean ± 1.96 × SE', 'SPSS ใช้ t (1.980 ที่ df 118)'],
        ['Table 3.11', 'IQR 20 และ 29', '19.75 และ 28.50'],
        ['Mann–Whitney', 'U ต่างระหว่างเมนู', 'U₁ + U₂ = n₁n₂ P เท่ากัน']]))
    d.s('Critical appraisal', bul(
        'ถ้า variance ไม่เท่ากัน รายงาน P จากแถว *not assumed* หรือไม่ (birth weight: Levene P = 0.009)',
        'มี outlier ที่ทำให้ mean ต่างมากขึ้นหรือไม่ (head circumference หญิง case 184) — median ก็ต่าง 1 cm สอดคล้องกัน',
        'มี sample size calculation หรือไม่', 'รายงาน mean difference + 95% CI ไม่ใช่ P อย่างเดียว'))
    files_slide(d, 'Ch03', [('Syntax week3.sps', 'week3.sps'), ('ข้อมูล babies.sav', 'babies.sav'), ('ข้อมูล surgery_ch2.sav (Mann–Whitney)', '../Ch02/surgery_ch2.sav'), ('Output จริงจาก SPSS', 'week3_output.pdf')])
    return d

def ch4():
    d = Deck(4, 'Paired t-test และ one-sample t-test', 'Paired and one-sample t-tests', '90–111', 'growth.sav (n = 277)', '5 และ 7')
    d.title()
    d.s('เป้าหมายการเรียนรู้', bul('ระบุรูปแบบข้อมูลแบบจับคู่และจัดไฟล์ให้ถูก (wide)', 'ตรวจความปกติของ **ผลต่าง** ภายในคู่',
        'ใช้ paired t-test / Wilcoxon signed rank และรายงานให้ถูก', 'ปรับ baseline ด้วย per cent change และใช้ one-sample t-test',
        'แยกการใช้ one- vs two-sided P'))
    d.s('ข้อมูลแบบจับคู่', cols(bul(
        'วัดซ้ำในคนเดียวกันต่างเวลา (ก่อน–หลัง, longitudinal)', 'วัดสองตำแหน่งในคนเดียวกัน (ตาซ้าย–ขวา)', 'matched case–control'),
        warn('ถ้าใช้ two-sample t-test', 'นับขนาดตัวอย่างเกินจริงเป็น 554 และไม่ใช้ประโยชน์จากความแปรปรวนภายในคู่'),
        ), note('Assumption', 'ตัวแปรผลต่อเนื่อง และ **ผลต่างระหว่างคู่แจกแจงปกติ** (ไม่ใช่ตัวแปรแต่ละตัว)', 'แต่ละคู่อยู่แถวเดียวกัน (wide) จำนวนแถว = จำนวนทารก'))
    d.s('สร้างตัวแปรผลต่างและตรวจความปกติ', cols(
        spss('[[Transform → Compute Variable]]: `diffwt = weight3m − weight1m`', 'ทำซ้ำ diffleng, diffhead → Variable View: Decimals = 2, Measure = Scale',
             '[[Explore]]: diffwt diffleng diffhead → Histogram, Normality plots', ref='Box 4.2'),
        bul('ผลต่างน้ำหนักและความยาว **ใกล้ปกติ** (n = 277)', 'ผลต่างเส้นรอบศีรษะ **เบ้ขวาชัด** → Wilcoxon', 'ตั้ง label และทศนิยมใน **Variable View** ไม่ใช่ Data View')))
    d.s('Paired-Samples T Test', cols(
        spss('[[Analyze → Compare Means → Paired-Samples T Test]]', 'Variable 1 = ค่าที่ 3 เดือน, Variable 2 = 1 เดือน (ให้ผลต่างเป็นบวก)', 'ทำ 3 คู่ → Estimate effect sizes → OK', ref='Box 4.4'),
        bul('weight: mean diff 1.7167 kg, SE = 0.4961/√277 = 0.02981', '**t = 1.7167 / 0.02981 = 57.59**, df = 276', 't สูงมากเพราะความแปรปรวน **ระหว่างทารก** ถูกตัดออก')))
    d.s('Effect size และ one-tailed P', cols(
        note('Cohen\'s d ของ paired data', 'หนังสือ: d = mean diff / SD ของผลต่าง → คือ **d_z**', 'd_z สูงกว่า d ที่หารด้วย SD ของค่าวัด (weight: 1.717/0.69 ≈ 2.5)', 'ต้องระบุวิธีคำนวณเมื่อรายงาน'),
        note('One-sided p', '= Two-sided p / 2 เมื่อผลไปทางที่คาด', 'SPSS รุ่นใหม่แสดงให้แล้ว ไม่ต้องหารเอง', 'ใช้ได้เมื่อกำหนดทิศล่วงหน้า และทิศตรงข้ามเป็นไปไม่ได้ทางชีววิทยา (เช่น ทารกโตขึ้น)')))
    d.s('Wilcoxon signed rank test', cols(
        spss('[[Analyze → Nonparametric Tests → Related Samples]]', 'Fields: Head circumference 1 mo, 3 mo', 'Customize → Wilcoxon matched-pair signed-rank → Run', 'เทียบ [[Legacy → 2 Related Samples]]', ref='Box 4.5'),
        bul('เมนูใหม่: W⁺ = ผลรวม rank ผลต่างบวก = 38503, Z = 14.470', 'Legacy: Z = −14.470 (คำนวณจาก negative ranks) — **P เท่ากัน**',
            '"Ties = 0" คือ **ไม่มีคู่ที่ผลต่างเป็นศูนย์** ไม่ได้แปลว่าไม่มี rank ซ้ำ')),
        report('เส้นรอบศีรษะเพิ่มขึ้นจาก 1 ถึง 3 เดือน median 3.00 cm (IQR 1.00) ทารกทั้ง 277 รายมีค่าเพิ่มขึ้น (Wilcoxon signed rank test, Z = 14.47, P < 0.001)'))
    d.s('Per cent change from baseline', cols(
        spss('[[Compute]]: `perwt = (weight3m − weight1m)*100/weight1m`', 'Paste → Run All; ทำซ้ำ perleng perhead', 'รัน Explore', ref='Box 4.6'),
        bul('ปรับขนาดตั้งต้นที่ต่างกันของทารกแต่ละคน', 'ทุกตัวแปรอยู่หน่วยเดียวกัน (%) → เทียบอัตราการเติบโตข้ามตัวแปรได้',
            'median % change: 38.33, 11.93, 7.89', 'แม้ไม่ผ่าน S–W แต่เบ้น้อยและ n = 277 → ใช้ t-test ได้')))
    d.s('One-sample t-test', cols(
        spss('[[Analyze → Compare Means → One-Sample T Test]]', 'Test Variable(s): perwt, perleng, perhead', '**Test Value = 0** → OK', ref='Box 4.7'),
        bul('paired t-test **คือ** one-sample t-test ของผลต่างเทียบกับ 0 (ได้ t = 57.591, df = 276 เท่ากัน)',
            'one-sample t ยืดหยุ่นกว่า: เทียบกับค่าอ้างอิงอื่น เช่น IQ = 100, ค่ามาตรฐานประชากร')))
    d.s('เปรียบเทียบอัตราการเติบโตระหว่างเพศ', warn('SPSS สรุปอัตโนมัติว่า "significant" จาก One-Sided p = .036', 'ทิศของความต่างระหว่างเพศ **ไม่ทราบล่วงหน้า**',
        'ต้องใช้ **Two-Sided p = .072 → ไม่มีนัยสำคัญ**', 'อย่าเชื่อข้อความสรุปอัตโนมัติของ SPSS — อ่านช่อง Two-Sided p เอง'),
        cols(spss('[[Data → Split File]] → Compare groups by Gender → One-Sample T Test ซ้ำ', '[[Analyze → Compare Means → Means]]: ตัวแปรทั้งหมด by Gender', 'เสร็จแล้วกลับ **Analyze all cases**', ref='Box 4.8–4.9'),
             p('ลืมปิด Split File → การวิเคราะห์ถัดไปถูกแยกกลุ่มต่อโดยไม่รู้ตัว', 'red')))
    d.s('การนำเสนอผล', bul('กราฟแท่งต้องเริ่มที่ 0 → ใช้เมื่อศูนย์มีความหมาย เช่น % change',
        'ค่าที่ศูนย์ไม่มีความหมาย (ความยาวทารก) → **dot plot + 95% CI**', 'รายงานค่าบรรยายของทั้งสองจุดเวลาคู่กับผลต่าง (Table 4.1, 4.3)'))
    d.s('จุดที่ต้องแก้หรือเน้นในบทที่ 4', fix([
        ['§4.1.4', 'ให้หาร P ครึ่งเองเมื่อ one-tailed', 'SPSS รุ่นใหม่แสดง One-Sided p ให้แล้ว ใช้ได้เฉพาะเมื่อกำหนดทิศล่วงหน้า'],
        ['เปรียบเทียบเพศ (perleng)', 'สรุป "significant" จาก One-Sided p = .036', 'ต้องใช้ Two-Sided p = .072 (ไม่มีนัยสำคัญ)'],
        ['§4.1.5', 'd = mean diff / SD ของผลต่าง', 'คือ d_z ต้องระบุวิธีคำนวณ'],
        ['Wilcoxon', '"no ties"; "smaller summed total is the statistic"', 'Ties = 0 คือไม่มีผลต่างเป็นศูนย์; เมนูใหม่รายงาน W⁺ = 38503'],
        ['§4.1.3', 'ตั้ง label/ทศนิยมใน Data View', 'ทำใน Variable View']]))
    d.s('Critical appraisal', bul('ผลต่างภายในคู่แจกแจงปกติหรือไม่ (weight, length ใช่; head ไม่ใช่ → Wilcoxon)',
        'ต้องปรับผลต่างตาม baseline หรือไม่ (ชายตัวใหญ่กว่าตั้งแต่ 1 เดือน → ใช้ % change)', 'รายงานค่าทั้งสองจุดเวลาคู่กับผลต่างหรือไม่',
        'ใช้ one-sided P มีเหตุผลรองรับล่วงหน้าหรือไม่'))
    files_slide(d, 'Ch04', [('Syntax week4.sps', 'week4.sps'), ('ข้อมูล growth.sav', 'growth.sav'), ('Output จริงจาก SPSS', 'week4_output.pdf')])
    return d

DECKS = [ch1, ch2, ch3, ch4]
