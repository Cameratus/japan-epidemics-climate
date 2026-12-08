# minimal SVG helpers for deck figures (hand-rolled, editable labels)
F="font-family=\"IBM Plex Sans, Noto Serif JP, Arial, sans-serif\""
INK='#1E2A3A'; SOFT='#4A5568'; GRID='#E2DCCF'; TEAL='#3C7A89'; VERM='#B5533C'; GOLD='#C9962B'; GREY='#8A8F99'; PLUM='#6B4E71'
def svg(w,h,label,body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-label="{label}">'+''.join(body)+'</svg>'
def t(x,y,s,size=24,fill=SOFT,anchor='start',weight=400,extra=''): return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {F} {extra}>{s}</text>'
def line(x1,y1,x2,y2,stroke=GRID,w=1,extra=''): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}" {extra}/>'
def rect(x,y,w,h,fill,extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(0,w):.1f}" height="{max(0,h):.1f}" fill="{fill}" {extra}/>'
def poly(pts,stroke,w=3,extra=''): return f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x,y in pts)}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'
