import html, re, os, importlib, sys

COURSE = "1020106 Basic Statistics for Medical Research"
BOOK = "Barton & Peat, Medical Statistics: A Guide to SPSS, Data Analysis and Critical Appraisal, 2nd ed. (2014)"

def md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'\[\[([^\]]+)\]\]', r'<span class="menu">\1</span>', s)   # [[menu]]
    s = re.sub(r'!!([^!]+)!!', r'<span class="red">\1</span>', s)
    s = re.sub(r'\^\(([^)]*)\)', r'<sup>\1</sup>', s)
    s = re.sub(r'\^([0-9A-Za-z.\-−]+)', r'<sup>\1</sup>', s)
    s = s.replace('->', '→')
    return s

# ---------- blocks ----------
def bul(*items):
    out = ['<ul>']
    for it in items:
        if isinstance(it, (list, tuple)):
            out.append('<ul>' + ''.join(f'<li>{md(x)}</li>' for x in it) + '</ul>')
        else:
            out.append(f'<li>{md(it)}</li>')
    out.append('</ul>')
    # put nested <ul> inside preceding <li>
    h = ''.join(out)
    return h.replace('</li><ul>', '<ul>').replace('</ul><li>', '</ul></li><li>').replace('</ul></ul>', '</ul></li></ul>')

def p(s, cls=''):
    return f'<div class="{cls}">{md(s)}</div>'

def spss(*steps, ref=''):
    lis = ''.join(f'<li>{md(s)}</li>' for s in steps)
    t = 'SPSS Commands' + (f' ({md(ref)})' if ref else '')
    return f'<div class="box spss"><div class="bt">{t}</div><ol>{lis}</ol></div>'

KW = set('''RECODE INTO VARIABLE LABELS VALUE FORMATS LEVEL EXECUTE FREQUENCIES VARIABLES DESCRIPTIVES EXAMINE PLOT STATISTICS COMPUTE
T-TEST GROUPS CRITERIA NPTESTS INDEPENDENT RELATED TEST ONEWAY POSTHOC UNIANOVA GLM WSFACTOR WSDESIGN DESIGN MIXED FIXED REPEATED
SUBJECT COVTYPE METHOD PRINT SAVE REGRESSION DEPENDENT ENTER CORRELATIONS NONPAR CORR PARTIAL CROSSTABS TABLES CELLS COUNT ROW
COLUMN TOTAL EXPECTED CHISQ RISK MCNEMAR KAPPA LOGISTIC CATEGORICAL CONTRAST RELIABILITY SCALE MODEL ICC ROC KM COXREG STATUS
STRATA SET RNG SEED MC CI GET FILE DATASET NAME LG10 MEAN WITH BY PAIRED SPLIT SORT CASES VARSTOCASES MAKE INDEX KEEP TIME PROGRAM
COMPARE ADJ EMMEANS INDICATOR CUTPOINT PROPORTIONAL BIVAR SPEARMAN KENDALL LIST SELECT IF NOMINAL ORDINAL FILTER EXACT OUTFILE
ES DISPLAY TRUE LAYERED SEPARATE ALL'''.split())

def code(txt):
    lines = []
    for ln in txt.strip('\n').split('\n'):
        e = html.escape(ln, quote=False)
        if ln.lstrip().startswith('*'):
            lines.append(f'<span class="cm">{e}</span>'); continue
        e = re.sub(r"('[^']*')", r'<span class="st">\1</span>', e)
        def kw(m):
            w = m.group(0)
            return f'<span class="kw">{w}</span>' if w.strip('/') in KW else w
        parts = re.split(r'(<span class="st">.*?</span>)', e)
        parts = [x if x.startswith('<span') else re.sub(r'/?[A-Z][A-Z0-9_\-]+', kw, x) for x in parts]
        lines.append(''.join(parts))
    return '<pre class="code">' + '\n'.join(lines) + '</pre>'

def box(kind, title, *content):
    inner = ''.join(c if c.startswith('<') else f'<div>{md(c)}</div>' for c in content)
    return f'<div class="box {kind}"><div class="bt">{md(title)}</div>{inner}</div>'

def note(title, *c): return box('note', title, *c)
def warn(title, *c): return box('warn', title, *c)
def ok(title, *c): return box('ok', title, *c)
def report(*c): return box('report', 'ตัวอย่างการรายงานผล', *c)

def table(head, rows, cls='t', num=()):
    th = ''.join(f'<th class="{"num" if k in num else ""}">{md(h)}</th>' for k, h in enumerate(head))
    trs = ''
    for r in rows:
        trs += '<tr>' + ''.join(f'<td class="{"num" if k in num else ""}">{md(str(c))}</td>' for k, c in enumerate(r)) + '</tr>'
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'

def fix(rows):
    return table(['ตำแหน่ง', 'หนังสือเขียน', 'สอนว่า'], rows, cls='t fix')

def formula(s): return f'<div class="formula">{md(s)}</div>'

def cols(*blocks, cls=''):
    return f'<div class="cols {cls}">' + ''.join(f'<div>{b}</div>' for b in blocks) + '</div>'

def links(items):
    return '<ul>' + ''.join(f'<li><a href="{html.escape(u)}">{md(t)}</a></li>' for t, u in items) + '</ul>'

# ---------- slides ----------
class Deck:
    def __init__(self, num, th, en, pages, dataset, week):
        self.num, self.th, self.en, self.pages, self.dataset, self.week = num, th, en, pages, dataset, week
        self.slides = []
    def title(self):
        chips = ''.join(f'<span class="chip">{md(c)}</span>' for c in
                        [f'หนังสือบทที่ {self.num} หน้า {self.pages}', f'Dataset: {self.dataset}', f'สัปดาห์ที่ {self.week}'])
        self.slides.append(('title', f'''<div class="kicker">{md(COURSE)} · SPSS Lab</div>
<h1>บทที่ {self.num} {md(self.th)}</h1><div class="en">{md(self.en)}</div><div class="meta">{chips}</div>
<div style="margin-top:40px;font-size:18px;opacity:.8">อ้างอิง {md(BOOK)}<br>รศ.ดร.อาจินต์ น่วมสำราญ</div>'''))
    def section(self, title, sub=''):
        self.slides.append(('section', f'<h2>{md(title)}</h2><div class="body">{md(sub)}</div>'))
    def s(self, title, *blocks, sub=''):
        t = md(title) + (f'<small>{md(sub)}</small>' if sub else '')
        self.slides.append(('', f'<h2>{t}</h2><div class="body">{"".join(blocks)}</div>'))
    def render(self):
        foot = f'<div class="foot"><span>1020106 · SPSS บทที่ {self.num} — {md(self.en)}</span><span class="pg"></span></div>'
        secs = '\n'.join(f'<section class="slide {k}">{c}{foot}</section>' for k, c in self.slides)
        return f'''<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="../assets/favicon.svg"><meta name="description" content="สไลด์ปฏิบัติการ SPSS สำหรับรายวิชา 1020106 Basic Statistics for Medical Research">
<title>SPSS บทที่ {self.num}: {html.escape(self.en)} — 1020106</title>
<link rel="stylesheet" href="../assets/deck.css">
</head><body>
<div id="bar"></div>
<div id="stage"><div id="deck">
{secs}
</div></div>
<div id="hud"><a href="../index.html">☰ สารบัญ</a><button id="bPrev">◀</button><button id="bNext">▶</button><button id="bOv" title="O">ภาพรวม</button><button id="bFs" title="F">เต็มจอ</button><button id="bPr" title="P">PDF</button></div>
<script src="../assets/deck.js"></script>
</body></html>'''

def files_slide(d, folder, extra=()):
    n = d.num
    items = [(f'ใบงาน ch{n}-worksheet.pdf', f'ch{n}-worksheet.pdf')] + [x for x in extra if not (x[1].endswith('.sps') or x[1].endswith('_output.pdf'))]
    items.append(('🔒 เฉลย + syntax + output (ต้องใช้รหัส)', f'../keys/?ch={n}'))
    d.s('ไฟล์ประกอบบทนี้', cols(links(items),
        note('ก่อนเข้าคาบปฏิบัติ', 'ดาวน์โหลดใบงานและไฟล์ .sav ไว้ในโฟลเดอร์เดียวกัน',
             'ทุกขั้นตอนให้กด [[Paste]] แล้วเก็บ syntax ของตัวเองเป็นไฟล์ `week{n}.sps`'.replace('{n}', str(n)),
             'ส่ง: ใบงาน + ไฟล์ .sav ที่แก้แล้ว + syntax ของตัวเอง + output (PDF)')))
