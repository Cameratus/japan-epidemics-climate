"""Cut the 209 target-line images out of the captured tiles (step15/tiles/tile_NN.jpg, browser zoom of the 1260x940
layout; real size 1263x943) -> step15/lines/<pid>_<frame>_<lineid>.png (vertical strips). v0.1"""
import json,os
from PIL import Image
S='/mnt/project-files/terms/step15/'
T=json.load(open(S+'layout_v0.1.json')); os.makedirs(S+'lines',exist_ok=True)
n=0
for i,t in enumerate(T):
    im=Image.open(S+f'tiles/tile_{i:02d}.jpg').convert('L'); sx=im.width/1260; sy=im.height/940
    for it in t:
        x,y,w,h=it['dst']; im.crop((round(x*sx),round(y*sy),round((x+w)*sx),round((y+h)*sy))).save(S+f"lines/{it['key']}.png"); n+=1
print('crops',n)
