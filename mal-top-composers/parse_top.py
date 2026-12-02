import re,sys,glob
rows=[]
for f in sys.argv[1:]:
    h=open(f,encoding='utf-8').read()
    for tr in h.split('<tr class="ranking-list">')[1:]:
        rank=re.search(r'pepole-rank-text[^>]*>(\d+)<',tr).group(1)
        m=re.search(r'<a href="(https://myanimelist.net/people/(\d+)/[^"]*)" class="fs14 fw-b">([^<]*)</a>',tr)
        fav=re.search(r'class="favorites">\s*([\d,]+)',tr).group(1).replace(',','')
        rows.append((int(rank),m.group(2),m.group(3),fav,m.group(1)))
rows.sort()
for r in rows: print('\t'.join(map(str,r)))
