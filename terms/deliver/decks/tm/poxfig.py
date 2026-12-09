import json,math
V=json.load(open('/home/user/pkg/poxvocab.json'))
rows=[('疫瘡','“pestilential sores”','737: the first great epidemic'),
('豌豆瘡','“pea sores”','learned name, 735 and 790 only'),
('裳瘡','popular name for “pea sores”','the source says: “commonly called”'),
('皰瘡','“blister sores”, older spelling','850–1036'),
('疱瘡','“blister sores”, later spelling','after 1036; the Edo-period word for smallpox'),
('赤斑瘡','“red-spotted sores” (incl. “red blister sores”)','official name in the 737 instructions; later the word for measles'),
('痘','“pox”, medical-Chinese word','rare; individuals only')]
cents=[700,800,900,1000,1100,1200,1300,1400]
F='font-family="IBM Plex Sans, Noto Serif JP, Arial, sans-serif"'
W,H=1664,520; x0,dx=200,92; y0,dy=70,62
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-label="Sore words by century">']
for j,c in enumerate(cents):
  s.append(f'<text x="{x0+j*dx}" y="30" font-size="20" fill="#4A5568" text-anchor="middle" {F}>{c}s</text>')
for i,(k,g,n) in enumerate(rows):
  y=y0+i*dy
  s.append(f'<line x1="{x0-40}" y1="{y}" x2="{x0+7*dx+40}" y2="{y}" stroke="#E2DCCF"/>')
  s.append(f'<text x="20" y="{y+11}" font-size="32" fill="#1E2A3A" font-family="Noto Serif JP, serif">{k}</text>')
  for j,c in enumerate(cents):
    a=V[k]['all'].get(str(c),0); o=V[k]['out'].get(str(c),0)
    if a:
      r=7+4.2*math.sqrt(a)
      s.append(f'<circle cx="{x0+j*dx}" cy="{y}" r="{r:.1f}" fill="#B5533C" fill-opacity="{0.35+0.65*o/a:.2f}"/>')
      s.append(f'<text x="{x0+j*dx}" y="{y+7}" font-size="19" fill="#fff" text-anchor="middle" font-weight="600" {F}>{a}</text>')
  gx=x0+7*dx+80
  s.append(f'<text x="{gx}" y="{y-2}" font-size="23" fill="#1E2A3A" {F}>{g}</text>')
  s.append(f'<text x="{gx}" y="{y+24}" font-size="19" fill="#6B7280" {F}>{n}</text>')
s.append(f'<text x="20" y="{H-12}" font-size="19" fill="#6B7280" {F}>Number = passages with the word in the annals; darker circle = larger share of outbreak reports (the rest: one person’s illness, prayers, era changes).</text>')
s.append('</svg>')
open('/home/user/pkg/poxfig.svg','w').write(''.join(s))
import xml.dom.minidom;xml.dom.minidom.parseString(''.join(s));print('ok')
