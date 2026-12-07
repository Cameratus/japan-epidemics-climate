# Japanese era names 697-1467 era starts for detection (Claude's knowledge of the standard
# nengo table; verify against an authoritative table before publication). Glyph classes are
# used ONLY to detect headings in OCR text; stored text is never changed.
V={'寶':'[寶宝寳賓實賣賽]','龜':'[龜亀]','靈':'[靈霊]','觀':'[觀観]','曆':'[曆暦]','應':'[應応]','壽':'[壽寿]','齊':'[齊斉]','寛':'[寛寬]','歲':'[歲歳]'}
def pat(s): return ''.join(V.get(c,c) for c in s)
_E=[("大寶",701),("慶雲",704),("和銅",708),("靈龜",715),("養老",717),("神龜",724),("天平感寶",749),
("天平勝寶",749),("天平寶字",757),("天平神護",765),("神護景雲",767),("天平",729),("寶龜",770),("天應",781),
("延曆",782),("大同",806),("弘仁",810),("天長",824),("承和",834),("嘉祥",848),("仁壽",851),("齊衡",854),
("天安",857),("貞觀",859),("元慶",877),("仁和",885),("寛平",889)]
ERAS=[(pat(n),y) for n,y in _E]
NUM={'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9}
def kan2int(s):
    if s=='元': return 1
    n=0;cur=0
    for ch in s:
        if ch=='十': n+=(cur or 1)*10; cur=0
        elif ch=='元': cur=1
        elif ch=='廿': n+=20; cur=0
        elif ch=='卅': n+=30; cur=0
        else: cur=NUM[ch]
    return n+cur
