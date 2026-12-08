# Timeline: medieval list of pox years (Ruiju fusensho bk3, under 皰瘡事) vs our annals' pox outbreak years.
F='font-family="IBM Plex Sans, Noto Serif JP, Arial, sans-serif"'
L=[735,737,790,814,853,879,915,947,974,993,1020,1036]
A=[735,737,790,850,853,915,947,974,993,997,998,1020]   # annals: outbreak reports with a sore word (740/785 duplicates removed); 737 = 疫瘡
W,H=1664,330; x0,x1=230,1560; a,b=700,1050
X=lambda y:x0+(y-a)/(b-a)*(x1-x0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-label="Medieval list of pox years vs annals">']
for y in range(700,1051,50):
  s.append(f'<line x1="{X(y):.1f}" y1="40" x2="{X(y):.1f}" y2="250" stroke="#E2DCCF"/><text x="{X(y):.1f}" y="280" font-size="20" fill="#4A5568" text-anchor="middle" {F}>{y}</text>')
rows=[('list of c. 1040',L,'#1E2A3A',90),('our annals',A,'#B5533C',200)]
for lab,ys,col,yy in rows:
  s.append(f'<text x="20" y="{yy+9}" font-size="26" fill="#1E2A3A" {F}>{lab}</text>')
  for y in ys:
    both=(y in L and y in A)
    s.append(f'<circle cx="{X(y):.1f}" cy="{yy}" r="11" fill="{col}" fill-opacity="{1 if both else 0.35}"/>')
for y in L:
  s.append(f'<text x="{X(y):.1f}" y="{62 if y!=737 else 128}" font-size="18" fill="#1E2A3A" text-anchor="middle" {F}>{y}</text>')
for y in A:
  if y not in L: s.append(f'<text x="{X(y):.1f}" y="{238 if y!=998 else 172}" font-size="18" fill="#B5533C" text-anchor="middle" {F}>{y}</text>')
s.append(f'<text x="20" y="{H-6}" font-size="19" fill="#6B7280" {F}>Solid = year in both. Pale = in one only. Our annals: outbreak reports using a sore word.</text></svg>')
open('/home/user/pkg/poxlist.svg','w').write(''.join(s))
import xml.dom.minidom;xml.dom.minidom.parseString(''.join(s));print('ok')
