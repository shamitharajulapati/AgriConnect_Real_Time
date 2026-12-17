import re
REV=r'D:\AgriConnect_Real_Time\report_revision\agriconnect_project_report_revised.md'
OUT=r'D:\AgriConnect_Real_Time\report_revision\output\sentences_new.txt'
t=open(REV,encoding='utf-8').read()
a=t.index('## Chapter 1: INTRODUCTION'); b=t.index('## REFERENCES'); t=t[a:b]
def prose(t):
    out=[]
    for l in t.splitlines():
        s=l.strip()
        if not s or s.startswith('#') or s.startswith('|') or s.startswith('$') or s=='---': continue
        if s.startswith('*Table') or s.startswith('*Figure'): continue
        s=re.sub(r'^\s*[-*]\s+','',s); s=re.sub(r'^\s*\d+\.\s+','',s)
        s=s.replace('**','').replace('*','')
        out.append(s)
    return ' '.join(out)
p=re.sub(r'\s+',' ',prose(t))
ss=[s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"(])', p) if len(s.strip())>2]
with open(OUT,'w',encoding='utf-8') as f:
    for i,s in enumerate(ss):
        f.write('%03d [%2d] %s\n' % (i, len(s.split()), s))
print('wrote', len(ss), 'sentences')
