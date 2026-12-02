import re,sys,html,os
d=sys.argv[1]
top=[l.rstrip('\n').split('\t') for l in open(os.path.join(d,'top500.tsv'),encoding='utf-8')]
def fmt(n): return f'{n/1e6:.2f}M' if n>=1e6 else f'{n/1e3:.0f}K'
out=[]
for rank,pid,name,fav,url in top:
    p=os.path.join(d,'persons',pid+'.html')
    if not os.path.exists(p): continue
    sec=open(p,encoding='utf-8').read()
    works={}
    for tr in sec.split('<tr class="js-people-staff')[1:]:
        t=re.search(r'class="js-people-title">([^<]*)<',tr)
        pos=re.search(r'</a> <small>([^<]*)</small>',tr)
        mem=re.search(r'js-people-favorites"[^>]*>(\d+)<',tr)
        if not(t and pos and mem): continue
        if any(re.fullmatch(r'Music( \(.*\))?',r.strip()) for r in pos.group(1).split(',')):
            ti=html.unescape(t.group(1)); works[ti]=max(int(mem.group(1)),works.get(ti,0))
    w=sorted(works.items(),key=lambda x:-x[1])
    if not w or w[0][1]<50000: continue
    pick=[]
    for ti,m in w:
        if any(ti.lower().startswith(pt.split(':')[0].lower()) for pt,_ in pick): continue
        pick.append((ti,m))
        if len(pick)==2: break
    if ', ' in name: last,first=name.split(', ',1); name=f'{first} {last}'
    out.append((rank,name,fav,pick))
print('| # | MAL rank | Composer | Favorites | Top work 1 (members) | Top work 2 (members) |')
print('|---|---|---|---|---|---|')
for i,(r,n,f,p) in enumerate(out,1):
    cells=[f'{t} ({fmt(m)})' for t,m in p]+['—']*(2-len(p))
    print(f'| {i} | {r} | {n} | {int(f):,} | {cells[0]} | {cells[1]} |')
