"""자료에 직접 담지 않은 원본 3건을 국가법령정보센터에서 받아 hwp/ 에 넣고, 측정한 파일과 같은지 SHA-256으로 확인한다.
쓰는 법: python fetch_missing.py"""
import hashlib,os,urllib.request
F=[('adm_3191097.hwpx','162661057','d4911029e8cbc1b6f54dacef87bf9fcdd45085586598a51f94498f6887976742'),
   ('adm_3264085.hwpx','167040235','b59a11d84631330e823589dd9a13a0474b8f497d0056181cfd40fd124c60506b'),
   ('adm_3358667.hwpx','171677027','adb09a9a0fc8f8406afbea9aa682eb2b61692526ee0fb3ce9f2898099e205c3c')]
here=os.path.dirname(os.path.abspath(__file__))
for name,seq,sha in F:
    u='https://www.law.go.kr/LSW/flDownload.do?flSeq='+seq; d=b''
    for a in range(3):
        try: d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read(); break
        except Exception: pass
    if not d: print(name,'받지 못했습니다. 브라우저로 받아 hwp/ 에 넣어 주십시오:',u)
    elif hashlib.sha256(d).hexdigest()!=sha: print(name,'측정한 파일과 달라 저장하지 않았습니다. 원본이 바뀌었을 수 있습니다:',u)
    else: open(os.path.join(here,'hwp',name),'wb').write(d); print(name,'받았습니다')
