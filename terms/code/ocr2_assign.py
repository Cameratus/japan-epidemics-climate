"""Match captured browser zooms (1263x943) to step18 layout tiles by ink mask, copy to step18/tiles/tile_NN.jpg,
then cut line crops to step18/lines/. v0.1 2026-12-10"""
import json,glob,os,shutil,sys
import numpy as np
from PIL import Image
S='/mnt/project-files/terms/step18/'
T=json.load(open(S+'layout_v0.1.json'))
fs=[f for f in glob.glob(sys.argv[1]+'/*.jpg') if os.path.getmtime(f)>float(sys.argv[2])]
fs=[f for f in fs if Image.open(f).size==(1263,943)]
def mask(t):
    m=np.zeros((94,126),bool)
    for it in t:
        x,y,w,h=it['dst']; m[y//10:(y+h)//10,x//10:(x+w)//10]=True
    return m
M=[mask(t) for t in T]
best={}
for f in fs:
    a=np.asarray(Image.open(f).convert('L').resize((126,94)))<235
    sc=[(a&m).sum()/max(1,(a|m).sum()) for m in M]
    i=int(np.argmax(sc))
    if i not in best or sc[i]>best[i][0]: best[i]=(sc[i],f)
print('assigned',len(best),'of',len(T),sorted((i,round(s,2)) for i,(s,f) in best.items()))
os.makedirs(S+'tiles',exist_ok=True); os.makedirs(S+'lines',exist_ok=True)
n=0
for i,(s,f) in best.items():
    if i!=0: shutil.copy(f,S+f'tiles/tile_{i:02d}.jpg')
for i,t in enumerate(T):
    p=S+f'tiles/tile_{i:02d}.jpg'
    if not os.path.exists(p): print('missing tile',i); continue
    im=Image.open(p).convert('L'); sx=im.width/1260; sy=im.height/940
    for it in t:
        x,y,w,h=it['dst']; im.crop((round(x*sx),round(y*sy),round((x+w)*sx),round((y+h)*sy))).save(S+f"lines/{it['key']}.png"); n+=1
print('crops',n)
