import os, json, secrets, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
SRC='/mnt/user-data/uploads/Spss_Github'; OUT='site/keys'; ITER=310000
AL='abcdefghjkmnpqrstuvwxyz23456789'
TITLES={1:'Creating an SPSS data file',2:'Descriptive statistics and normality',3:'Comparing two independent samples',4:'Paired and one-sample t-tests',
5:'One-way ANOVA (+5S Factorial ANOVA, ANCOVA)',6:'Longitudinal data',7:'Correlation and regression',8:'Rates and proportions',9:'Risk statistics',
10:'Reliability and agreement',11:'Diagnostic statistics',12:'Survival analyses'}
pw_path='passwords.json'
pws=json.load(open(pw_path)) if os.path.exists(pw_path) else {}
def kdf(pw,salt): return PBKDF2HMAC(hashes.SHA256(),32,salt,ITER).derive(pw.encode())
chapters=[]
for n in range(1,13):
    F=f'Ch{n:02d}'; d=f'{SRC}/{F}'
    files=[(f'ch{n}-key.pdf','เฉลยใบงาน'),(f'week{n}.sps','Syntax ทั้งใบงาน'),(f'week{n}_output.pdf','Output จาก SPSS')]
    if n==5: files+= [('ch5s-key.pdf','เฉลยใบงานเสริม 5S'),('week5s.sps','Syntax ใบงานเสริม 5S'),('week5s_output.pdf','Output ใบงานเสริม 5S')]
    pw=pws.get(str(n)) or ''.join(secrets.choice(AL) for _ in range(4))+'-'+''.join(secrets.choice(AL) for _ in range(4))+'-'+''.join(secrets.choice(AL) for _ in range(4))
    pws[str(n)]=pw
    salt=os.urandom(16); key=AESGCM(kdf(pw,salt))
    od=f'{OUT}/{F}'; os.makedirs(od,exist_ok=True)
    for f in os.listdir(od): os.remove(f'{od}/{f}')
    man=[]
    for k,(fn,label) in enumerate(files,1):
        data=open(f'{d}/{fn}','rb').read(); iv=os.urandom(12)
        blob=f'f{k}.bin'; open(f'{od}/{blob}','wb').write(iv+key.encrypt(iv,data,None))
        mime='application/pdf' if fn.endswith('.pdf') else 'text/plain'
        man.append({'blob':blob,'name':fn,'label':label,'size':len(data),'mime':mime})
    iv=os.urandom(12)
    open(f'{od}/manifest.bin','wb').write(salt+iv+key.encrypt(iv,json.dumps(man,ensure_ascii=False).encode(),None))
    chapters.append({'n':n,'folder':F,'title':TITLES[n]})
json.dump({'iter':ITER,'chapters':chapters},open(f'{OUT}/chapters.json','w'),ensure_ascii=False)
json.dump(pws,open(pw_path,'w'),indent=1)
print(json.dumps(pws,indent=1))
