import re, statistics
from collections import Counter
REV=r'D:\AgriConnect_Real_Time\report_revision\agriconnect_project_report_revised.md'
t=open(REV,encoding='utf-8').read()
def body(t):
    a=t.index('## Chapter 1: INTRODUCTION'); b=t.index('## REFERENCES'); return t[a:b]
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
def sents(t):
    t=re.sub(r'\s+',' ',t)
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"(])', t) if len(s.strip())>2]
ss=sents(prose(body(t)))
lens=[len(s.split()) for s in ss]
print('n',len(ss),'mean',round(sum(lens)/len(lens),2))
print('sd',round(statistics.pstdev(lens),2))
b=[sum(1 for x in lens if x<=6),sum(1 for x in lens if 7<=x<=12),sum(1 for x in lens if 13<=x<=20),sum(1 for x in lens if 21<=x<=30),sum(1 for x in lens if x>=31)]
print('len buckets <=6 / 7-12 / 13-20 / 21-30 / >=31 :',b)
op=Counter(s.split()[0] for s in ss if s.split())
print('top10 openers:',op.most_common(10))
print('top10 share',round(sum(c for _,c in op.most_common(10))/len(ss),3))
print('top20:',op.most_common(20))
print('shortest 25:', sorted((len(s.split()),s[:70]) for s in ss)[:25])
