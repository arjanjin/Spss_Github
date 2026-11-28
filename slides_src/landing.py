import html, importlib, sys
sys.path.insert(0,'.')
from gen import md, COURSE, BOOK
decks=[]
for m in ['c01_04','c05_08','c09_12']:
    for f in importlib.import_module(m).DECKS: decks.append(f())
cards=''
for d in decks:
    n=d.num; F=f'Ch{n:02d}'
    extra=f'<a href="{F}/ch5s-worksheet.pdf">ใบงานเสริม 5S</a>' if n==5 else ''
    cards+=f'''<article class="card"><div class="no">{n:02d}</div><div class="ct">
<h3><a href="{F}/index.html">{md(d.th)}</a></h3><p class="en">{md(d.en)}</p>
<p class="meta">หนังสือหน้า {d.pages} · สัปดาห์ {d.week} · {md(d.dataset)} · {len(d.slides)} สไลด์</p>
<p class="lk"><a class="pri" href="{F}/index.html">▶ สไลด์</a><a href="{F}/ch{n}-worksheet.pdf">ใบงาน PDF</a>{extra}<a href="keys/?ch={n}">🔒 เฉลย</a></p></div></article>'''
weeks=[('1','แนะนำรายวิชา, ตัวแปร','1'),('2–3','สถิติเชิงพรรณนา, ความปกติ','2'),('4','การแจกแจง t, χ², F','1 §1.5–1.7'),('5, 7','ประมาณค่า/ทดสอบ 1 กลุ่ม, จับคู่','4'),
('6, 8','ประมาณค่า/ทดสอบ 2 กลุ่มอิสระ','3'),('9','ANOVA','5'),('10','สหสัมพันธ์, การถดถอย','7'),('11','χ², OR/RR, logistic','8, 9'),
('12','ข้อมูลตามยาว','6'),('13','ความเที่ยง/ความสอดคล้อง','10'),('14','การวินิจฉัย','11'),('15','การรอดชีพ','12')]
wrows=''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in weeks)
page=f'''<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="assets/favicon.svg"><meta name="description" content="สไลด์ปฏิบัติการ SPSS 12 บท (Barton & Peat) สำหรับรายวิชา 1020106 Basic Statistics for Medical Research"><meta property="og:title" content="สไลด์ปฏิบัติการ SPSS 12 บท — 1020106"><meta property="og:type" content="website">
<title>SPSS Lab — 1020106 Basic Statistics for Medical Research</title>
<style>
{open('site/assets/deck.css').read().split('*{{box-sizing'.replace('{{','{'))[0].replace('url(fonts/','url(assets/fonts/')}
*{{box-sizing:border-box}}
body{{margin:0;font-family:Sarabun,"Noto Sans Thai",Tahoma,sans-serif;color:#1b2430;background:#f5f6f8;line-height:1.55}}
header{{background:linear-gradient(135deg,#0f3570,#14468c 55%,#1f5fb8);color:#fff;padding:48px 24px 40px}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
header h1{{margin:6px 0 4px;font-size:40px;line-height:1.2}} header p{{margin:4px 0;opacity:.9}}
.kick{{letter-spacing:.04em;opacity:.85}}
main{{padding:28px 0 50px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(480px,1fr));gap:16px}}
.card{{background:#fff;border:1px solid #d9dee6;border-radius:12px;padding:16px 18px;display:flex;gap:16px}}
.no{{font-size:34px;font-weight:700;color:#14468c;min-width:52px}}
.card h3{{margin:0;font-size:20px;line-height:1.35}} .card h3 a{{color:#0d2f60;text-decoration:none}}
.en{{margin:2px 0;color:#5b6675;font-size:15px}} .meta{{margin:4px 0 8px;font-size:14px;color:#5b6675}}
.lk a{{display:inline-block;margin:2px 6px 2px 0;padding:3px 10px;border-radius:999px;background:#eef3fb;color:#14468c;text-decoration:none;font-size:14px}}
.lk a.pri{{background:#14468c;color:#fff;font-weight:600}}
h2{{color:#14468c;border-bottom:2px solid #14468c;padding-bottom:6px;margin-top:36px}}
table{{border-collapse:collapse;width:100%;background:#fff;font-size:15px}} th{{background:#14468c;color:#fff;text-align:left;padding:7px 10px}} td{{border-bottom:1px solid #d9dee6;padding:6px 10px}}
.tips{{background:#fff8e8;border:1px solid #e0a23a;border-radius:10px;padding:12px 16px;font-size:15px}}
kbd{{background:#fff;border:1px solid #bbb;border-bottom-width:2px;border-radius:4px;padding:0 5px;font-size:13px}}
footer{{color:#5b6675;font-size:14px;padding:20px 0 40px}}
@media(max-width:560px){{.grid{{grid-template-columns:1fr}} header h1{{font-size:30px}}}}
</style></head><body>
<header><div class="wrap"><div class="kick">{html.escape(COURSE)}</div><h1>สไลด์ปฏิบัติการ SPSS 12 บท</h1>
<p>อ้างอิง {html.escape(BOOK)}</p><p>รศ.ดร.อาจินต์ น่วมสำราญ</p></div></header>
<main class="wrap">
<div class="tips">ใช้สไลด์: <kbd>→</kbd>/<kbd>←</kbd> หรือ <kbd>Space</kbd> เลื่อน · <kbd>O</kbd> ภาพรวม · <kbd>F</kbd> เต็มจอ · <kbd>P</kbd> พิมพ์/บันทึก PDF · บนมือถือปัดซ้าย–ขวา
· ทุกตัวเลขในสไลด์รันยืนยันกับไฟล์ข้อมูลใน IBM SPSS Statistics และมีสไลด์ "จุดที่ต้องแก้" ของหนังสือในทุกบท</div>
<p style="margin:14px 0 0"><a href="keys/" style="display:inline-block;background:#14468c;color:#fff;padding:8px 16px;border-radius:8px;text-decoration:none;font-weight:700">🔒 เฉลยและไฟล์ดาวน์โหลด (ต้องใช้รหัส)</a></p>
<h2>บทเรียน</h2><div class="grid">{cards}</div>
<h2>แผนการสอน 15 สัปดาห์</h2>
<table><thead><tr><th>สัปดาห์</th><th>หัวข้อตาม มคอ.3</th><th>บทในหนังสือ</th></tr></thead><tbody>{wrows}</tbody></table>
<p class="meta">บท 1–4 ก่อนสอบกลางภาค · บท 5–12 ก่อนสอบปลายภาค · Factorial ANOVA/ANCOVA (5S) และ linear mixed models (บทที่ 6) เป็นเนื้อหาสาธิต/อ่านเสริม</p>
<h2>ไฟล์ข้อมูลต้นฉบับ (13 ไฟล์)</h2><p class="lk"><a href="Original_SPSS_data_sets/asthma.sav">asthma.sav</a><a href="Original_SPSS_data_sets/babies.sav">babies.sav</a><a href="Original_SPSS_data_sets/BMD_study_long_file.sav">BMD_study_long_file.sav</a><a href="Original_SPSS_data_sets/BMD_study_wide_file.sav">BMD_study_wide_file.sav</a><a href="Original_SPSS_data_sets/growth.sav">growth.sav</a><a href="Original_SPSS_data_sets/health-camp.sav">health-camp.sav</a><a href="Original_SPSS_data_sets/observer-weights.sav">observer-weights.sav</a><a href="Original_SPSS_data_sets/questionnaires.sav">questionnaires.sav</a><a href="Original_SPSS_data_sets/surgery.sav">surgery.sav</a><a href="Original_SPSS_data_sets/survival.sav">survival.sav</a><a href="Original_SPSS_data_sets/therapy.sav">therapy.sav</a><a href="Original_SPSS_data_sets/weights.sav">weights.sav</a><a href="Original_SPSS_data_sets/xray.sav">xray.sav</a></p>
</main><footer class="wrap">ภาควิชาวิศวกรรมการวัดและควบคุม คณะวิศวกรรมศาสตร์ สจล. · ฟอนต์ Sarabun และ JetBrains Mono (SIL OFL)</footer>
</body></html>'''
open('site/index.html','w',encoding='utf-8').write(page)
print('ok', len(decks))
