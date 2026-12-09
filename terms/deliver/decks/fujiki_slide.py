import json,sys
sys.path.insert(0,'/home/user/figs'); from svg import *
c=json.load(open('/mnt/project-files/terms/fujiki/compare_fujiki_v0.1.json'))['per_century']
k5=json.load(open('/mnt/project-files/terms/fujiki/check5_v0.1.json'))
S=[('ours_union_chron_diary','Our sources',TEAL),('fujiki_strict','Fujiki 2007',INK),('fujikawa','Fujikawa 1912',GOLD),('ogashima','Ogashima 1894',VERM)]
W,H=1660,560; L=120; gw=195; bw=40; mx=60
b=[]
for v in range(0,61,10):
    y=470-400*v/mx; b.append(line(L-10,y,L+6*gw,y)); b.append(t(L-20,y+8,str(v),20,SOFT,'end'))
for i,cc in enumerate(['900','1000','1100','1200','1300','1400']):
    x0=L+i*gw+10
    for j,(k,lab,col) in enumerate(S):
        n=c[cc][k]; h=400*n/mx; b.append(rect(x0+j*(bw+4),470-h,bw,h,col)); b.append(t(x0+j*(bw+4)+bw/2,462-h,str(n),18,INK,'middle'))
    b.append(t(x0+2*(bw+4),505,cc+('s' if cc!='1400' else '–1467'),22,INK,'middle'))
for j,(k,lab,col) in enumerate(S):
    b.append(rect(1360,60+j*50,26,26,col)); b.append(t(1396,80+j*50,lab,20,INK))
b.append(t(L,545,'Years with epidemic words per century, 901–1467 (Fujiki: strict word list).',20,SOFT))
svgs=svg(W,H,'Epidemic years per century: our sources, Fujiki, Fujikawa, Ogashima',b)
import xml.dom.minidom; xml.dom.minidom.parseString(svgs)
J=lambda s:f'<span class="jp">{s}</span>'
html=f'''<section id="fujiki" class="">
<p class="eyebrow">An independent check</p><h2>Fujiki’s disaster chronology: the medieval thinning is the compilers’</h2>
{svgs.replace('<svg ','<svg class="chart" style="width:1600px" ',1)}
<p class="foot">{J('藤木久志編『日本中世気象災害史年表稿』')} (Fujiki 2007), 13,578 rows 901–1650, parsed from the Shiryōhensanjo PDF: 1,058 epidemic rows in 247 years to 1467. Year overlap with our series: Jaccard 0.48, 0.52 with era chronologies and five dating fixes. Fujiki and our sources do not thin in the 12th–14th c.; Ogashima nearly vanishes there and Fujikawa stays low. Caveats: about 13% of Fujiki rows are modern paraphrases, and it includes individual illness. Unused by us: Nichiren’s letters, regional chronicles.</p>
</section>
'''
open('/home/user/pkg/fujiki.html','w').write(html); print(len(html))
