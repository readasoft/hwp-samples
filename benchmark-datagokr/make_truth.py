"""hwp/ 에 받아 둔 원본 HWP·HWPX 파일을 직접 읽어 정답(truth.json)을 만든다. 어떤 변환 프로그램의 결과도 보지 않는다.
쓰는 법: python make_truth.py            (pip install olefile 필요)
정답에 담는 것: 표마다 겹친 단계와 셀(행, 열, 세로로 합친 칸 수, 가로로 합친 칸 수, 글), 각주·미주 글, 수식 스크립트, 표 밖 본문"""
import olefile,zlib,struct,glob,os,json,zipfile,re
import xml.etree.ElementTree as ET
OBJ='\ue0fe'  # 셀이나 문단 안에 놓인 글상자의 글. 놓이는 차례는 정하지 않는다
EQ='∎'  # 셀 글 안에서 수식이 놓인 자리
NUM='\ue0ff'  # 한글이 화면에 자동으로 매기는 문단 번호의 자리. 번호 글자는 파일에 없으므로 자리만 적는다
def recs(b):
    i=0
    while i+4<=len(b):
        h=struct.unpack('<I',b[i:i+4])[0]; i+=4; n=h>>20
        if n==4095: n=struct.unpack('<I',b[i:i+4])[0]; i+=4
        yield h&1023,(h>>10)&1023,b[i:i+n]; i+=n
def ptext(d):
    o='';i=0
    while i+1<len(d):
        c=struct.unpack('<H',d[i:i+2])[0]
        if c in(0,10,13) or 24<=c<=31: o+={24:'-',10:' ',30:' ',31:' '}.get(c,''); i+=2
        elif c<32:
            if c==9: o+=' '
            if c in(18,23): o+=NUM
            if c==11 and d[i+2:i+6][::-1]==b'eqed': o+=EQ
            i+=16
        else: o+=d[i:i+2].decode('utf-16le','surrogatepass'); i+=2
    return o.encode('utf-16le','surrogatepass').decode('utf-16le','replace')
def hwp5(f):
    o=olefile.OleFileIO(f); comp=o.openstream('FileHeader').read()[36]&1; R=dict(tables=[],notes=[],eq=[],body=[]); H=[]; auto=False
    b=o.openstream('DocInfo').read(); H=[struct.unpack('<I',d[:4])[0]>>23&3 for t,l,d in recs(zlib.decompress(b,-15) if comp else b) if t==25]   # 문단 모양마다 번호 종류(0 없음, 1 개요, 2 번호, 3 글머리표)
    for s in sorted((s for s in o.listdir() if s[0]=='BodyText'),key=lambda s:int(re.sub(r'\D','',s[1]))):
        b=o.openstream(s).read(); b=zlib.decompress(b,-15) if comp else b
        st=[]  # (단계, 종류, 담는 곳)
        for t,l,d in recs(b):
            while st and st[-1][0]>=l and not(st[-1][1]=='cell' and t!=72 and l>=st[-1][0]): st.pop()
            if t==66: sid=struct.unpack('<H',d[8:10])[0]; auto=sid<len(H) and H[sid]>0
            if t==71:                                   # 개체 머리
                i=d[:4][::-1].decode('latin1')
                if i=='tbl ':
                    T=dict(depth=sum(x[1]=='tbl' for x in st)+1,cells=[],hf=any(x[1]=='ctl' and x[2] in('head','foot') for x in st)); R['tables'].append(T); st.append((l,'tbl',T))
                elif i in('fn  ','en  '): n=[]; R['notes'].append(n); st.append((l,'note',n))
                else: st.append((l,'ctl',i))
            elif t==72:                                 # 글 묶음 머리. 표 바로 아래면 셀
                while st and st[-1][0]>=l: st.pop()
                if st and st[-1][1]=='tbl' and l==st[-1][0]+1 and len(d)>=34:
                    c,r,cs,rs=struct.unpack('<4H',d[8:16]); p=[]; st[-1][2]['cells'].append([r,c,rs,cs,p]); st.append((l,'cell',p))
            elif t==67:                                 # 문단 글
                for x in reversed(st):
                    if x[1] in('cell','note'): x[2].append(OBJ*any(y[1]=='ctl' for y in st[st.index(x)+1:])+NUM*auto+ptext(d)); auto=False; break
                    if x[1]=='ctl' and x[2] in('head','foot','tcmt'): break
                else: R['body'].append(NUM*auto+ptext(d)); auto=False   # 셀 안에 놓인 표의 제목(캡션)은 바깥 셀의 글로 본다
            elif t==88: n=struct.unpack('<H',d[4:6])[0]; R['eq'].append(d[6:6+2*n].decode('utf-16le'))
    return R
Q=lambda e:e.tag.split('}')[-1]
def live(r):
    # 변경 내용 추적으로 지운 글·표는 한글에서 지운 것이므로 정답에서 뺀다
    on=[False]; cut=[]
    def go(e,par):
        q=Q(e)
        if q=='deleteBegin': on[0]=True
        if q=='deleteEnd': on[0]=False
        if on[0] and q in('tbl','equation','footNote','endNote','pic','rect','container','ellipse','ctrl'): cut.append((par,e))
        if q=='t' and on[0]: e.text=''
        for c in list(e):
            go(c,e)
            if q=='t' and on[0]: c.tail=''
    go(r,None)
    for p,e in cut: p.remove(e)
    return r
def hwpx(f):
    z=zipfile.ZipFile(f); R=dict(tables=[],notes=[],eq=[],body=[])
    H=set(); HF=[False]
    for n in z.namelist():
        if re.search(r'header\.xml$',n):
            for e in ET.fromstring(z.read(n)).iter():
                if Q(e)=='paraPr' and any(Q(h)=='heading' and h.get('type','NONE')!='NONE' for h in e.iter()): H.add(e.get('id'))
    def ptx(e):
        o=NUM if e.get('paraPrIDRef') in H else ''
        for r in e:
            if Q(r)=='run':
                for t in r:
                    if Q(t)=='equation': o+=EQ
                    if Q(t) in('compose','dutmal'): o+=NUM
                    if Q(t)=='ctrl' and any(Q(x)=='autoNum' for x in t): o+=NUM
                    if Q(t)=='t':
                        o+=t.text or ''
                        for m in t: o+=(' ' if Q(m) in('tab','lineBreak','nbSpace','fwSpace') else '-' if Q(m)=='hyphen' else '')+(m.tail or '')
        return o
    def walk(e,box,dep,obj=False):
        for x in e:
            q=Q(x)
            if q=='tbl':
                T=dict(depth=dep+1,cells=[],hf=HF[0]); R['tables'].append(T)
                for tr in x:
                    if Q(tr)=='tr':
                        for tc in tr:
                            a=next(c for c in tc if Q(c)=='cellAddr').attrib; s=next(c for c in tc if Q(c)=='cellSpan').attrib; p=[]
                            T['cells'].append([int(a['rowAddr']),int(a['colAddr']),int(s['rowSpan']),int(s['colSpan']),p]); walk(tc,p,dep+1)
                    elif Q(tr)=='caption': walk(tr,box,dep,True)
            elif q in('footNote','endNote'): n=[]; R['notes'].append(n); walk(x,n,dep)
            elif q=='equation': R['eq']+=[s.text or '' for s in x if Q(s)=='script']
            elif q in('header','footer','hiddenComment'): o=HF[0]; HF[0]=q!='hiddenComment'; walk(x,None,dep); HF[0]=o
            elif q=='p':
                if box is not None: box.append((OBJ if obj else '')+ptx(x))
                walk(x,box,dep,obj)
            else: walk(x,box,dep,obj or q=='drawText')
    for n in sorted((n for n in z.namelist() if re.search(r'section\d+\.xml$',n)),key=lambda n:int(re.search(r'(\d+)\.xml',n)[1])): walk(live(ET.fromstring(z.read(n))),R['body'],0)
    return R
def dedupe(R):
    # 쪽마다 되풀이되는 머리말·꼬리말의 같은 표는 한 번만 센다
    S=set(); K=[]
    for t in R['tables']:
        k=json.dumps(t['cells'])
        if t.pop('hf') :
            if k in S: continue
            S.add(k)
        K.append(t)
    R['tables']=K; return R
if __name__=='__main__':
    here=os.path.dirname(os.path.abspath(__file__)); T={}
    for f in sorted(glob.glob(here+'/hwp/*')):
        R=hwp5(f) if olefile.isOleFile(f) else hwpx(f)
        for t in R['tables']: t['cells']=[c[:4]+['\n'.join(c[4])] for c in t['cells']]
        R['notes']=['\n'.join(n) for n in R['notes']]; dedupe(R); T[os.path.basename(f).rsplit('.',1)[0]]=R
    T=dict(sorted(T.items()))
    with open(here+'/truth.json','w',encoding='utf-8') as o: json.dump(T,o,ensure_ascii=False,indent=0)
    A=[t for d in T.values() for t in d['tables']]
    print(f"문서 {len(T)} 표 {len(A)} 표 안의 표 {sum(t['depth']>1 for t in A)} 셀 {sum(len(t['cells']) for t in A)} 합친 셀 {sum(c[2]>1 or c[3]>1 for t in A for c in t['cells'])} 각주 {sum(len(d['notes']) for d in T.values())} 수식 {sum(bool(re.sub('[`~#{} ]','',e).strip()) for d in T.values() for e in d['eq'])}")
