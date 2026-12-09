"""Second OCR witness 3: Tesseract 5.5.5 (conda-forge) with tessdata_best jpn_vert, --psm 5 (single vertical block). v0.2 (strip padded 60 px white, as Paddle v0.2)
Output step15/ocr_tess_v0.2.json"""
import json,glob,os,subprocess
from PIL import Image, ImageOps
S='/mnt/project-files/terms/step15/'; out={}
for f in sorted(glob.glob(S+'lines/*.png')):
    ImageOps.expand(Image.open(f).convert('L'),60,255).save('/tmp/_t.png')
    r=subprocess.run(['/tmp/tess/bin/tesseract','/tmp/_t.png','-','--tessdata-dir','/tmp/tessdata','-l','jpn_vert','--psm','5'],capture_output=True,text=True)
    out[os.path.basename(f)[:-4]]=r.stdout.replace('\n','').replace(' ','')
json.dump(out,open(S+'ocr_tess_v0.2.json','w'),ensure_ascii=False,indent=0); print(len(out))
