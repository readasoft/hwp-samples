"""한글 원본(HWP·HWPX)과 그 문서의 마크다운을 맞대어, 글과 표 구조가 얼마나 남았는지 잰다.
쓰는 법: python compare.py 폴더 [--detail 문서별.csv]      (pip install olefile numpy scipy 필요)
폴더에는 이름이 같은 원본과 마크다운을 함께 둔다. 예: a.hwpx 와 a.md"""
import argparse,csv,glob,html,os,re,sys
from collections import Counter
from multiprocessing import Pool
import olefile
import make_truth as mt, score as S
MASK=re.compile(r'[OＯ○◯0]{2,4}\s*[-)]\s*[OＯ○◯0]{3,4}\s*-\s*[OＯ○◯0]{4}(?:\s*[/~,]\s*[OＯ○◯0]{4})*|[OＯ○◯]{2,}(?![A-Za-z])')
def truth(p):
    R=(mt.hwp5 if olefile.isOleFile(p) else mt.hwpx)(p)
    for t in R['tables']: t['cells']=[c[:4]+['\n'.join(c[4])] for c in t['cells']]
    R['tables']=[t for t in R['tables'] if not t.get('hf')]    # 쪽 머리말·꼬리말 속 표는 재지 않는다
    R['notes']=['\n'.join(n) for n in R['notes']]; return R
def unmask(md,T):
    """기관이 개인정보를 가리려고 OOO·000-0000-0000 으로 바꾼 자리는 원본 글로 되돌려 틀린 것으로 세지 않는다"""
    LN=[S.N(l) for l in [x for c in T['tables'] for d in c['cells'] for x in d[4].translate({0xe0ff:None,0xe0fe:None}).split('\n')+[d[4].translate({0xe0ff:None,0xe0fe:None})]]+[x.translate({0xe0ff:None,0xe0fe:None}) for x in T['body']] if l.strip()]; U=set(); n=0; out=[]
    for seg in re.split(r'(<[^>]*>|\n|(?<!\\)\|)',md):
        if seg and seg[0] not in '<\n|' and MASK.search(seg):
            q=MASK.sub('\ue100',html.unescape(seg)); q=S.N(q); parts=q.split('\ue100'); o=parts[0]
            fm=re.compile('.{0,40}?'.join(re.escape(x) for x in parts),re.S); hit=next((s for s in LN if s not in U and fm.fullmatch(s)),None) or next((s for s in LN if fm.fullmatch(s)),None); U.add(hit)
            if hit: n+=len(parts)-1; out.append(html.escape(hit,quote=False)); continue
            for i,b in enumerate(parts[1:]):
                m=None
                for l,r in((6,6),(6,2),(2,6),(3,1),(1,3)):
                    if len(o)<l and l>2 and len(o)<3 and len(b)<3: pass
                    rx=re.compile(('^' if not o else '')+re.escape(o[-l:])+r'(.{1,40}?)'+(re.escape(b[:r]) if b else '$'))
                    m=next((m for s in LN for m in [rx.search(s)] if m),None)
                    if m: break
                if m: o+=m[1]; n+=1
                else: o+='OOO'
                o+=b
            out.append(html.escape(o,quote=False))
        else: out.append(seg)
    return ''.join(out),n
def expand(T,drop):
    """합친 칸을 펼친다: 글은 왼쪽 위 칸에, 나머지는 빈칸. drop이면 어떤 칸도 시작하지 않는 줄·열은 당긴다"""
    O=[]
    for t in T['tables']:
        L=t['cells']; R=sorted({c[0] for c in L}); C=sorted({c[1] for c in L}); o=[]
        for c in L:
            if drop: r,k,a,b=S.key(R,C,c)
            else: r,k,a,b=c[:4]
            a=max(1,min(a,3000)); b=max(1,min(b,200))
            o+=[[r+i,k+j,1,1,c[4] if i==j==0 else ''] for i in range(a) for j in range(b)]
        O.append(dict(t,cells=o))
    return dict(T,tables=O,body=[],notes=[],eq=[])
def exp1(L): return [[c[0]+i,c[1]+j,1,1,c[4] if i==j==0 else ''] for c in L for i in range(max(1,min(c[2],3000))) for j in range(max(1,min(c[3],200)))]
def sq(L):
    f=lambda c:S.N(c[4]).replace(S.NUM,''); R=sorted({c[0] for c in L if f(c)}); C=sorted({c[1] for c in L if f(c)}); r={v:i for i,v in enumerate(R)}; k={v:i for i,v in enumerate(C)}
    return [[r[c[0]],k[c[1]],1,1,c[4]] for c in L if c[0] in r and c[1] in k]
def rows(o):
    D={(c[0],c[1]):c[4] for c in o}; return [[D.get((i,j),'') for j in range(max(c[1] for c in o)+1)] for i in range(max(c[0] for c in o)+1)]
BUL=re.compile(r'^[-*•∙·▪■□○●◦ㅇ◇◆▶▷※\ue000-\uf8ff]+')
def frag(v):   # 칸의 글을 줄마다 나누고, 줄 앞 글머리표는 마크다운 목록 표시로 바뀌므로 뺀다
    return [z for l in v.split('\n') for y in re.split('['+S.NUM+S.OBJ+S.EQ+'\ue000-\uf8ff]',S.N(l)) for z in [BUL.sub('',y)] if z]
def old(v): return [y for y in re.split('['+S.NUM+S.OBJ+S.EQ+'\ue000-\uf8ff]',S.N(v)) if y]
def has(v,bd): f=frag(v); return all(y in bd for y in old(v)) or bool(f) and all(len(z)>5 and z in bd for z in f)   # 짧은 줄은 우연히 맞을 수 있어 칸의 글이 통째로 이어져야 함
def dims(L):
    R=sorted({c[0] for c in L}); C=sorted({c[1] for c in L}); return {(max(c[0]+c[2] for c in L),max(c[1]+c[3] for c in L)),(len(R),len(C))}
def shape(T,md):   # 글이 가장 많이 겹치는 표끼리 짝지어 줄 수와 칸 수를 견준다
    G=[(Counter(filter(None,(S.N(c[4]) for c in x['L']))),dims(x['L'])) for x in S.tables(md) if x['L']]; used=set(); t=h=0
    for x in T['tables']:
        g=S.grid(x['cells'])
        if len({q[0] for q in g})<2 or len({q[1] for q in g})<2: continue
        t+=1; w=Counter(filter(None,(S.N(c[4]).replace(S.NUM,'') for c in x['cells']))); b=max(((sum((w&k).values()),-i) for i,(k,_) in enumerate(G) if i not in used),default=(0,0))
        if b[0]: used.add(-b[1]); h+=bool(dims(x['cells'])&G[-b[1]][1])
    return t,h
def one(a):
    name,src,mdp=a; T=truth(src); md,_=unmask(open(mdp,encoding='utf-8-sig',errors='replace').read(),T)
    if not T['eq']: md=md.replace('$','＄')     # 수식이 없는 글의 달러 기호를 수식으로 읽지 않게
    A,_=S.score(md,T)
    X=[dict(t,cells=sq(t['cells'])) for t in expand(T,0)['tables']]; O=[sq(exp1(y['L'])) for y in S.tables(S.IMGRE.sub(S.IMG,md))]
    # 모두 빈 줄·열은 눈에 보이는 내용이 없으므로 정답과 결과에서 똑같이 뺀 뒤 글이 제자리에 있는지 본다
    h='\n\n'.join('<table>'+''.join('<tr>'+''.join('<td>'+html.escape(v)+'</td>' for v in r)+'</tr>' for r in rows(o))+'</table>' for o in O if o)
    _,ms=S.score(h,dict(tables=[t if t['cells'] else dict(t,cells=[[0,0,1,1,'']]) for t in X],notes=[],eq=[],body=[])); c=Counter()
    for m in ms:
        q=re.match(r'셀 \| 표 (\d+) .*?정답: (.*?) \| 결과: ',m,re.S)
        if q and q[2].strip(): c[int(q[1])-1]+=1
    bd=S.body_of(md)
    for n,t in enumerate(X):     # 글이 든 칸이 하나뿐인 상자를 글로 풀어 쓴 것은 글이 다 있으면 맞은 것
        if c[n] and len([1 for q in t['cells'] if S.N(q[4]).replace(S.NUM,'')])==1 and all(has(q[4],bd) for q in T['tables'][n]['cells']): c[n]=0
    C=[c for t in T['tables'] for c in t['cells'] if old(c[4])]; A['txt_t']=len(C); A['txt_h']=sum(has(c[4],bd) for c in C)
    A['shp_t'],A['shp_h']=shape(T,md); A['nest_1']=sum(t['depth']>1 and len(t['cells'])==1 for t in T['tables'])
    for n,t in enumerate(T['tables']):
        k=sum(bool(S.N(q[4]).replace(S.NUM,'')) for q in t['cells']); A['pos_t']+=k; A['pos_h']+=k-min(k,c[n])
    only=sum(bool(S.N(q[4]).replace(S.NUM,'')) and not old(q[4]) for t in T['tables'] for q in t['cells'])   # 한글 글꼴에만 있는 기호뿐인 셀은 「남음」에서 세지 않는다
    A['txt_h']=max(A['txt_h'],A['pos_h']-only)   # 제자리에 있는 글은 남은 글이기도 하다
    A['nest_t']-=A['nest_1']; A['nest_h']-=A['nest_a']   # 칸이 하나뿐인 상자는 표 안의 표로 세지 않는다
    return name,A
ROW=[('본문 글자(표 밖)','ch'),('표 안의 글이 남음','txt'),('표 안의 글이 제자리(줄과 열)','pos'),('표의 줄 수와 칸 수가 같음','shp'),('합친 셀 표시','merge'),('표 안의 표','nest')]
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('folder'); ap.add_argument('--detail'); a=ap.parse_args()
    J=[(os.path.basename(f).rsplit('.',1)[0],f,f.rsplit('.',1)[0]+'.md') for f in sorted(glob.glob(os.path.join(a.folder,'*.hwp*')))]; J=[j for j in J if os.path.exists(j[2])]
    with Pool() as p: R=p.map(one,J,2)
    T=Counter(); [T.update(x) for _,x in R]; print(f'문서 {len(R)}건')
    for n,k in ROW: print(f"{n}: {T[k+'_h']:,} / {T[k+'_t']:,} ({T[k+'_h']/T[k+'_t']*100:.2f}%)" if T[k+'_t'] else f'{n}: 해당 없음')
    if a.detail:
        with open(a.detail,'w',encoding='utf-8-sig',newline='') as o:
            w=csv.writer(o); w.writerow(['문서']+[f'{n} {x}' for n,_ in ROW for x in('원본','맞음')]); [w.writerow([i]+[x[k+q] for _,k in ROW for q in('_t','_h')]) for i,x in R]
