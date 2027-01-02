"""documents.csv 에 적힌 원본을 공공데이터포털(data.go.kr)에서 받아 hwp/ 에 넣는다. 측정한 파일과 같은지 sha256 으로 확인한다.
쓰는 법: python fetch.py            (전체 1,004건, 약 5.2GB)
         python fetch.py 15004876_000 15097293_000     (고른 문서만)
포털에서 한 번에 하나씩 받는다. 포털이 내려받기를 제한하면 멈추며, 나중에 다시 실행하면 남은 것부터 받는다."""
import csv,hashlib,http.cookiejar,io,json,os,re,sys,time,urllib.parse,urllib.request,zipfile
here=os.path.dirname(os.path.abspath(__file__)); B='https://www.data.go.kr'; OUT=os.path.join(here,'hwp')
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); op.addheaders=[('User-Agent','Mozilla/5.0 (compatible; hwp-benchmark-fetch)')]
class Limit(Exception): pass
def get(path,data=None,**q):
    u=B+path+('?'+urllib.parse.urlencode(q) if q else ''); d=urllib.parse.urlencode(data).encode() if data else None
    for n in range(15):
        try: return op.open(u,d,timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code in(403,429): raise Limit(e.code)
            err=e
        except OSError as e: err=e
        time.sleep(1)
    raise err
def download(pk):
    m=re.search(r"fn_fileDataDown\('(\d+)',\s*'([^']+)',\s*'([^']*)',\s*'([^']*)'",get(f'/data/{pk}/fileData.do').decode('utf-8','replace'))
    if not m: raise OSError('내려받기 단추를 찾지 못함')
    j=json.loads(get('/tcs/dss/selectFileDataDownload.do',publicDataPk=m[1],publicDataDetailPk=m[2],atchFileId=m[3],fileDetailSn=m[4],publicDataTyCode='PR0051'))
    if not j.get('atchFileId'): raise OSError(j.get('error') or '파일 없음')
    f=dict(atchFileId=j['atchFileId'],fileDetailSn=j['fileDetailSn'])
    if json.loads(get('/cmm/cmm/check-limit.json',f)).get('needCaptcha'): raise Limit('보안문자 요구')
    return get('/cmm/cmm/fileDownload.do',**f,dataNm=(j.get('dataSetFileDetailInfo') or {}).get('dataNm') or pk)
def main():
    os.makedirs(OUT,exist_ok=True); pick=set(sys.argv[1:]); W={}; done=bad=0
    for r in csv.DictReader(open(os.path.join(here,'documents.csv'),encoding='utf-8-sig')):
        p=os.path.join(OUT,r['문서']+'.'+r['형식'].lower())
        if (not pick or r['문서'] in pick) and not os.path.exists(p): W.setdefault(r['문서'].split('_')[0],{})[r['sha256']]=p
    for pk,want in W.items():
        try: b=download(pk)
        except Limit as e: print('포털이 내려받기를 제한해 멈춥니다:',e); break
        except Exception as e: print(pk,'받지 못함:',e); bad+=len(want); continue
        files=[b]
        if b[:2]==b'PK' and hashlib.sha256(b).hexdigest() not in want:
            z=zipfile.ZipFile(io.BytesIO(b)); files=(z.read(e) for e in z.infolist() if e.filename.lower().endswith(('.hwp','.hwpx')))
        for c in files:
            p=want.pop(hashlib.sha256(c).hexdigest(),None)
            if p: open(p,'wb').write(c); done+=1
        if want: bad+=len(want); print(pk,f'측정한 파일과 다름 {len(want)}건 (포털에서 파일이 바뀌었을 수 있음)')
    print(f'받음 {done}건, 받지 못했거나 다름 {bad}건')
if __name__=='__main__': main()
