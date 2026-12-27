"""Run from the repository root after calendar edits. No athlete data is used."""
from pathlib import Path
import sys
import json,re,datetime as dt
D=dt.date.fromisoformat
p={}
for e in open('calendar.ics',encoding='utf8').read().replace('\n ','').split('BEGIN:VEVENT')[1:]:
 d,s,t=[re.search('^'+k+'(.*)',e,re.M)[1] for k in ['DTSTART[^:]*:', 'SUMMARY:', 'DESCRIPTION:']]
 p[dt.datetime.strptime(d[:8],'%Y%m%d').date().isoformat()]=[s,t.replace(chr(92),'')]

snapshot=D(sys.argv[1]).strftime('%-d %b %Y')
path=Path('roadmap.html')
html=path.read_text(encoding='utf8')
start=html.index('type=application/json>')+len('type=application/json>')
end=html.index('</script>',start)
seed=json.dumps(dict(plan=p,history={},health={},report=None),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
html=html[:start]+seed+html[end:]
path.write_text(re.sub(r'Calendar snapshot dated [^.]+','Calendar snapshot dated '+snapshot,html),encoding='utf8')
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="488" viewBox="0 0 1160 488"><rect width="1160" height="488" rx="20" fill="#0B1220"/><g font-family="Arial,sans-serif">']
mint='#56e1b1';gold='#ffcb65';blue='#88abff';grey='#a5b5d0'
def t(x,y,v,size=15,c=grey,w=400):s.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{w}">{v}</text>')
t(34,44,'///   RUNSYNC     /     TRAINING PLAN',15,mint,700)
t(34,92,'Road to a faster 2K',36,'#fff',700)
t(846,88,'16 NOV 2026   —   27 JAN 2027',17)
def X(d):return 235+(D(d)-D('2026-11-16')).days*12
for j in range(11):
 d=D('2026-11-16')+dt.timedelta(j*7);x=X(str(d))
 t(x-19,144,d.strftime('%-d %b'),14)
 s.append(f'<path d="M{x} 157v222" stroke="#293852"/>')
for i,(n,a,b,c) in enumerate([('2K build','2026-11-16','2026-12-06',blue),('Trial &amp; football','2026-12-07','2026-12-19',gold),('Short recoveries','2026-12-23','2027-01-02',mint),('Longer efforts','2027-01-03','2027-01-27',blue)]):
 y=185+i*55;t(34,y+5,n,17,'white',700);s.append(f'<path d="M220 {y}H1120" stroke="#293852"/><rect x="{X(a)-10}" y="{y-13}" width="{X(b)-X(a)+20}" height="26" fill="{c}" opacity=".2" rx="13"/>')
 for d in p:
  if a<=d<=b:
   x=X(d);s.append(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" fill="{gold}" transform="rotate(45 {x} {y})"/>' if d in ['2026-12-09','2027-01-27'] else f'<circle cx="{x}" cy="{y}" r="4.7" stroke="{c}" stroke-width="2" fill="#111A2E"/>')
t(548,245,'9 Dec · 2K trial',15,gold);t(515,300,'400 m repeats',15,mint);t(569,355,'600 m → 800 m → 1 km',15,blue)
t(34,422,'○   Calendar entry      ◆   Milestone',16,'#fff');t(34,455,'Calendar snapshot · '+snapshot+'      /      Open the offline viewer for individual sessions and private trends.',15)
open('roadmap.svg','w',encoding='utf8').write(''.join(s)+'</g></svg>')
