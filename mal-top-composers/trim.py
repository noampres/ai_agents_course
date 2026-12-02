import sys
h=sys.stdin.buffer.read().decode('utf-8','replace')
i=h.find('Anime Staff Positions')
if i<0: sys.stdout.write('NOSTAFF'); sys.exit()
s=h[i:]; j=s.find('Published Manga')
sys.stdout.write(s[:j] if j>0 else s)
