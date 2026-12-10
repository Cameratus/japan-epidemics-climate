"""Second OCR witness 1: PaddleOCR PP-OCRv6 small (onnxocr 4.0.0 wheel, bundled models, CPU) on each line strip. v0.2
v0.2: strip padded with a 60 px white border (v0.1 lost many lines in text detection on bare narrow strips).
Run with /tmp/ocrenv/bin/python. Output step15/ocr_paddle_v0.2.json {key: text}"""
import json,glob,os,cv2,logging
from onnxocr.onnx_paddleocr import ONNXPaddleOcr
S=os.environ.get('OCR_DIR','/mnt/project-files/terms/step15/')
m=ONNXPaddleOcr(use_angle_cls=False,use_gpu=False)
out={}
for f in sorted(glob.glob(S+'lines/*.png')):
    img=cv2.copyMakeBorder(cv2.imread(f),60,60,60,60,cv2.BORDER_CONSTANT,value=(255,255,255))
    r=m.ocr(img)[0] or []
    # keep detections in reading order of a vertical strip: top to bottom
    r=sorted(r,key=lambda x:min(p[1] for p in x[0]))
    out[os.path.basename(f)[:-4]]=''.join(x[1][0] for x in r)
json.dump(out,open(S+'ocr_paddle_v0.2.json','w'),ensure_ascii=False,indent=0)
print(len(out))
