"""HWP·HWPX를 마크다운으로 바꾼 결과를 원본 구조와 맞대어 채점한다. pip install numpy scipy 필요.
쓰는 법: python score.py 결과폴더 [--notes 안내표지목록] [--misses 틀린곳.txt] [--detail 문서별.csv]
정답은 같은 폴더의 truth.json(make_truth.py 로 만듦). 결과폴더에는 hwp/ 의 파일 이름과 같은 이름의 .md 를 둔다. 없는 파일은 빈 결과로 센다."""
import sys,re,json,os,argparse,html,unicodedata,csv
from bisect import bisect_left as bl
from collections import Counter
from html.parser import HTMLParser
OBJ='\ue0fe'; IMG='\ue0fd'; EQ='∎'; NUM='\ue0ff'
# ── 글 다듬기: 띄어쓰기, 마크다운 기호, 모양만 다른 같은 글자는 구분하지 않는다. 정답과 결과에 똑같이 쓴다
MD=set('*_#|\\<>~`')
FOLD={**{ord(c):'·' for c in 'ㆍᆞ‧・･․∙•⋅'},**{ord(c):'-' for c in '－–—―‐‑−─'},**{ord(c):"'" for c in '‘’′＇'},**{ord(c):'"' for c in '“”″＂'},**{0xF02B1+i:str(i+1) for i in range(9)},0x20DE:'',0xAD:'-'}
def N(s):
    s=unicodedata.normalize('NFKC',s.translate(FOLD)).replace(IMG,'')
    return ''.join(c for c in s if not c.isspace() and c not in MD and unicodedata.category(c) not in('Cc','Cf','Cn'))
# ── 수식: 한글 수식 스크립트(정답)와 LaTeX(결과)를 각각 (글자 차례, 분수 수, 첨자 수)로 푼다
GREEK=dict(zip('alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi pi rho sigma tau upsilon phi chi psi omega'.split(),'αβγδεζηθικλμνξπρστυφχψω'))
SYM={'times':'×','cdot':'·','bullet':'·','div':'÷','pm':'±','le':'≤','leq':'≤','leqq':'≤','ge':'≥','geq':'≥','geqq':'≥','ne':'≠','neq':'≠','sum':'∑','Sigma':'∑','smallsum':'∑','sqrt':'√','root':'√','prime':"'",'degree':'°','circ':'°','ast':'*','mid':'|','vert':'|','lvert':'|','rvert':'|','prec':'≺','succ':'≻','int':'∫','approx':'≈','inf':'∞','infty':'∞','partial':'∂','sim':'~','rightarrow':'→','to':'→','cdots':'···','ldots':'...','dots':'...','percent':'%','deg':'°','triangle':'△','leqslant':'≤','lt':'<','gt':'>','forall':'∀','therefore':'∴','in':'∈','ln':'ln','log':'log','exp':'exp','min':'min','max':'max','sin':'sin','cos':'cos','tan':'tan','lim':'lim'}
def name(w,latex):
    if w in SYM: return SYM[w]
    if w in GREEK: return GREEK[w]
    if w.startswith('var') and len(w)>4: return name(w[3:],latex)
    if w.lower() in GREEK and (w[0].isupper()): return GREEK[w.lower()].upper()
    if not latex and w!='PM' and w.lower() in SYM: return SYM[w.lower()]
    return None
CAP=str.maketrans('ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ','ABEZHIKMNOPTYX')   # 로마자와 모양이 같은 그리스 대문자
def flat(s):
    s=unicodedata.normalize('NFKC',s.translate(FOLD)).replace('Σ','∑').replace('ϕ','φ').replace('µ','μ').replace('…','...')
    s=s.translate(CAP)
    return ''.join(c for c in s if not c.isspace() and c not in '{}\\`~#&$_^' and unicodedata.category(c) not in('Cc','Cf','Cn'))
# 줄 맞춤·글꼴·글자 위 장식(막대, 모자 등)은 정답과 결과 양쪽에서 세지 않는다
SKIPH={'pile','lpile','rpile','eqalign','matrix','pmatrix','bmatrix','dmatrix','cases','bar','vec','hat','dot','tilde','under','overline','underline','acute','grave','check','arch','left','right','rm','it','bold','rmbold','big','from','lbrace','rbrace'}
def split_word(w):
    """한글 수식은 띄어쓰기 없이 붙은 명령도 읽는다(예: ERiTIMES, 70over75). 표준 명령 이름만 떼어 낸다."""
    return re.findall(r'TIMES|OVER|over|times|LEFT|RIGHT|SUCC|PREC|DELTA|SIGMA|THETA|IOTA|[A-Za-z]+?(?=TIMES|OVER|over|times|$)|[A-Za-z]+',w)
def parse_hwp(s):
    fr=sp=0; o=''; T=re.findall(r'"[^"]*"|[A-Za-z]+|\s+|.',s,re.S); i=0
    while i<len(T):
        t=T[i]; i+=1
        if re.fullmatch('RM[A-Z][A-Za-z]*',t): t=t[2:]   # 글자에 붙여 쓴 글꼴 명령(RMP → P). adm_2683245 의 공식 PDF에서 확인
        if t[0]=='"': o+=t[1:-1]
        elif t[0].isascii() and t[0].isalpha():
            for w in ([t] if name(t,False) or t.lower() in SKIPH or t.lower() in('over','sup','sub') else split_word(t)):
                l=w.lower()
                if l=='over': fr+=1
                elif l in('sup','sub') and w in('sup','sub','SUP','SUB'): sp+=1
                elif l in SKIPH and w!='IT': pass
                else: o+=name(w,False) or w
        elif t in '_^':
            r=''.join(T[i:]).lstrip(); 
            if r and not re.match(r'\{[\s`~]*\}',r): sp+=1
        else: o+=t
    return flat(o),fr,sp
SKIPH.update({'underbrace','overbrace','widehat','widetilde','dyad'}); SYM.update({'vdots':'⋮','ddots':'⋱','exist':'∃','exists':'∃','divide':'÷','image':'≒','fallingdotseq':'≒','propto':'∝','cup':'∪','cap':'∩','smallinter':'∩','smallunion':'∪','subset':'⊂','notin':'∉','nabla':'∇','emptyset':'∅','leftrightarrow':'↔','equiv':'≡','cong':'≅','perp':'⊥','angle':'∠','bot':'⊥','larrow':'←','leftarrow':'←','rarrow':'→'})
DROP=set('left right big Big bigg Bigg bigl bigr Bigl Bigr displaystyle textstyle scriptstyle limits nolimits mathrm mathit mathbf text textrm mathsf rm it bf operatorname quad qquad boldsymbol textbf textit hspace nonumber bar overline underline hat vec dot tilde widehat widetilde underbrace overbrace overrightarrow overleftarrow mathbb mathcal substack'.split())
def parse_tex(s):
    s=re.sub(r'\^\s*(?:\{\s*\\circ\s*\}|\\circ\b)','°',s); s=re.sub(r'\\(left|right)\s*\.','',s); s=re.sub(r'\\[kv]ern-?[\d.]+\s*[a-z]{2}|\\[hv]space\*?\{[^}]*\}','',s)
    fr=sp=0; o=''; T=re.findall(r'\\[A-Za-z]+|\\.|\s+|.',s,re.S); i=0
    while i<len(T):
        t=T[i]; i+=1
        if t[0]=='\\':
            w=t[1:]
            if w in('frac','dfrac','tfrac','cfrac','over'): fr+=1
            elif w in DROP or w in('begin','end'): 
                if w in('begin','end'):
                    while i<len(T) and T[i]!='}': i+=1
            elif not w: pass
            elif w[0].isalpha(): o+=name(w,True) or w
            elif w in '%#$_&|{}': o+=w
        elif t in '_^':
            if not re.match(r'\{\s*\}',''.join(T[i:]).lstrip()): sp+=1
        elif t=="'": o+="'"
        else: o+=t
    return flat(o),fr,sp
MATH=re.compile(r'\$\$(.+?)\$\$|(?<!\\)\$(?![\s$])((?:(?!</?(?:t[drh]|table|strong|span)\b)[^$\n])+?)(?<![\\\s])\$(?!\d)|```(?:math|latex)\n(.+?)```',re.S)
def tex_in(md): return [html.unescape(re.sub(r'<br\s*/?>',' ',next(g for g in m.groups() if g is not None))) for m in MATH.finditer(md)]
# ── 결과에서 표를 꺼내기: HTML 표와 마크다운 표를 모두 읽는다
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=True); s.T=[]; s.st=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='table': x=dict(r=-1,occ=set(),L=[],cur=None,c=0,depth=len(s.st)+1,hb='hb' in a); s.T.append(x); s.st.append(x)
        elif not s.st: return
        elif t=='tr': s.st[-1]['r']+=1; s.st[-1]['c']=0
        elif t in('td','th'):
            x=s.st[-1]; r=x['r'];c=x['c']; I=lambda v:max(1,int(v)) if str(v or '').isdigit() else 1
            rs=I(a.get('rowspan'));cs=I(a.get('colspan'))
            while (r,c) in x['occ']: c+=1
            x['occ']|={(r+i,c+j) for i in range(min(rs,70000)) for j in range(min(cs,500))}; x['c']=c+cs; x['cur']=[r,c,rs,cs,'']; x['L'].append(x['cur'])
        elif t=='br' and s.st[-1]['cur']: s.st[-1]['cur'][4]+='\n'
    def handle_endtag(s,t):
        if t=='table' and s.st: s.st.pop()
        elif t in('td','th') and s.st: s.st[-1]['cur']=None
    def handle_data(s,d):
        if s.st and s.st[-1]['cur']: s.st[-1]['cur'][4]+=d
SEP=re.compile(r'^\s*\|?[ :|-]*-{3,}[ :|-]*\|?\s*$')
def tables(md):
    md=re.sub(r'<!--.*?-->','',md,flags=re.S); md='\n'.join(l if '</' in l else re.sub(r'(?<!\\)`(?:(?!<br)[^`])+`',lambda m:m[0].replace('<','&lt;'),l) for l in md.split('\n')); md=MATH.sub(EQ,md)
    md=re.sub(r'!\[[^\]\n]*\]\([^)\n]*\)|<img[^>]*>',IMG,md); md=re.sub(r'\[\^[^\]]+\]','',md)
    md=re.sub(r'(?<!\\)\[((?:[^\]\n\\]|\\.|\[[^\]\n]*\])*)\]\((?:<[^>\n]*>|(?:https?:|#|mailto:)[^)\n]*)\)',r'\1',md)
    L=md.split('\n'); O=[]; i=0
    while i<len(L):
        if L[i].lstrip().startswith('|') and i+1<len(L) and SEP.match(L[i+1]) and '|' in L[i+1]:
            O.append('<table hb=1>' if not re.sub(r'[|\s]','',L[i]) and i+2<len(L) and L[i+2].lstrip().startswith('|') else '<table>'); j=i
            while j<len(L) and L[j].lstrip().startswith('|'):
                if j!=i+1:   # 빈 머리줄은 형식 때문에 넣은 것으로 본다
                    q=L[j].strip()[1:]; q=q[:-1] if q.endswith('|') and not q.endswith('\\|') else q
                    O.append('<tr>'+''.join('<td>'+re.sub(r'<(?!/?(br|b|strong|u|s|sub|sup|del|em|i|span|font|img|p|div|mark|small|code)\b)','&lt;',c)+'</td>' for c in re.split(r'(?<!\\)\|',q))+'</tr>')
                j+=1
            O.append('</table>'); i=j
        else: O.append(L[i]); i+=1
    p=P(); p.feed('\n'.join(O)); return [y for x in p.T for y in([x,dict(x,L=[[c[0]-1]+c[1:] for c in x['L'] if c[0]])] if x['hb'] else [x])]
def key(R,C,c): r,k,rs,cs=c[:4]; return bl(R,r),bl(C,k),bl(R,r+rs)-bl(R,r),bl(C,k+cs)-bl(C,k)
def merged(L):
    R=sorted({c[0] for c in L}); C=sorted({c[1] for c in L}); return {key(R,C,c) for c in L if c[2]>1 or c[3]>1}
def grid(L):
    # 어떤 셀도 시작하지 않는 줄·열은 눈에 보이지 않으므로 정답과 결과에서 똑같이 당긴다
    R=sorted({c[0] for c in L}); C=sorted({c[1] for c in L})
    return {key(R,C,c):N(c[4]) for c in L}
def assign(M):
    """점수 합이 가장 큰 짝(헝가리안). M[행][열], 돌려주는 값은 행 → 열"""
    n=len(M); m=len(M[0]); tr=n>m
    if tr: M=[list(x) for x in zip(*M)]; n,m=m,n
    INF=1e18; u=[0]*(n+1); v=[0]*(m+1); p=[0]*(m+1); way=[0]*(m+1)
    for i in range(1,n+1):
        p[0]=i; j0=0; mv=[INF]*(m+1); used=[False]*(m+1)
        while True:
            used[j0]=True; i0=p[j0]; d=INF; j1=0
            for j in range(1,m+1):
                if not used[j]:
                    c=-M[i0-1][j-1]-u[i0]-v[j]
                    if c<mv[j]: mv[j]=c; way[j]=j0
                    if mv[j]<d: d=mv[j]; j1=j
            for j in range(m+1):
                if used[j]: u[p[j]]+=d; v[j]-=d
                else: mv[j]-=d
            j0=j1
            if p[j0]==0: break
        while j0: j1=way[j0]; p[j0]=p[j1]; j0=j1
    A={p[j]-1:j-1 for j in range(1,m+1) if p[j]}
    return {b:a for a,b in A.items()} if tr else A
def sim(a,b):
    if a==b: return 1.0
    a=a.replace(NUM,''); x=Counter(zip(a,a[1:]));y=Counter(zip(b,b[1:])); n=sum(x.values())+sum(y.values())
    return 2*sum((x&y).values())/n if n else 0.0
def closeness(w,g): return sum((sim(v,g[q])*(1+bool(v)) for q,v in w.items() if q in g),0.0)
def footnotes(md):
    D={}; cur=None
    for l in md.split('\n'):
        m=re.match(r'^\s{0,3}\[\^([^\]]+)\]:(.*)',l)
        if m: cur=m[1]; D[cur]=m[2]
        elif cur and (l.startswith(('    ','\t')) or not l.strip()): D[cur]+='\n'+l
        else: cur=None
    body=re.sub(r'(?m)^\s{0,3}\[\^[^\]]+\]:','',md)
    return {k:v for k,v in D.items() if f'[^{k}]' in body}
LINK=re.compile(r'(?<!\\)\[((?:[^\]\n\\]|\\.|\[[^\]\n]*\])*)\]\((?:<[^>\n]*>|(?:https?:|#|mailto:)[^)\n]*)\)')
def note_key(s): return re.sub(r'^\(?\d+\)','',N(MATH.sub(EQ,re.sub(r'<br\s*/?>','\n',html.unescape(re.sub(r'</?(?:span|strong|u|sub|sup|b|i|em|s)\b[^>]*>','',LINK.sub(r'\1',s.replace(NUM,'').replace(OBJ,'')))) ))))
PUA=re.compile('[-󰀀-􏿿]')   # 한글 글꼴에만 있는 기호 자리: 결과가 어떤 기호로 바꿨는지는 묻지 않는다(따로 셈)
IMGRE=re.compile(r'!\[(?:[^\]\n\\]|\\.|\[[^\]\n]*\])*\]\((?:<[^>\n]*>|[^)\n]*)\)|<img[^>]*>')
def body_of(md):
    md=re.sub(r'<!--.*?-->','',md,flags=re.S); return N(html.unescape(LINK.sub(r'\1',re.sub(r'(?<!\\)</?(?:br|b|strong|u|s|sub|sup|del|em|i|table|tr|td|th|thead|tbody|p|div|span|code|img|a|details|summary|font|mark|small|caption|li|ul|ol)\b[^>]*>','',MATH.sub(EQ,re.sub(r'\[\^[^\]]+\](?!:)','',md))))))
def score(md,T,strip=()):
    md=IMGRE.sub(IMG,md); md=re.sub(r'(?:<code>|(?<!\\)`)\[이미지 글자\](?:</code>|`).*?(?=<br|</t[dh]>|\s\|\s*(?:\n|$)|\n|$)','',md); md=re.sub(r'(?:<code>|(?<!\\)`)\[차트[^\]\n]*\](?:</code>|`).*?(?=<br|</t[dh]>|\s\|\s*(?:\n|$)|\n|$)','',md); raw=md
    strip=[r.replace('|`)\\[','|(?<!\\\\)`)\\[').replace('\\[[^\\n]*?\\]','\\[[^\\n`]*?\\]') for r in strip]
    for r in strip: md=re.sub(r,'',md,flags=re.M)
    A=Counter(); miss=[]; out=tables(md); W=[grid(t['cells']) for t in T['tables']]; G=[grid(x['L']) for x in out]; pair={}
    used=set(); H2={}
    for j,g in enumerate(G): H2.setdefault(frozenset(g.items()),[]).append(j)
    for i,w in enumerate(W):   # 완전히 같은 표를 먼저 짝지어 셈을 줄인다
        q=H2.get(frozenset(w.items()))
        if q: pair[i]=q.pop(0); used.add(pair[i])
    WI=[i for i in range(len(W)) if i not in pair]; GI=[j for j in range(len(G)) if j not in used]
    if WI and GI:
        import numpy as np
        from scipy.optimize import linear_sum_assignment as lsa
        M=[[closeness(W[a],G[b])+0.01*(len(G[b])==len(W[a]))-1e-4*abs(a-b) for b in GI] for a in WI]
        r,c=lsa(-np.array(M)); pair.update({WI[a]:GI[b] for a,b in zip(r,c) if M[a][b]>=0.5})
    bt=body_of(md); fr={i for i,w in enumerate(W) if i not in pair and set(w)=={(0,0,1,1),(1,0,1,1)} and '('+w[0,0,1,1]+')/('+w[1,0,1,1]+')' in bt}
    one={i for i,w in enumerate(W) if i not in pair and len(w)==1 and all(x in bt for v in w.values() for x in PUA.split(v))}   # 칸이 하나뿐인 표를 풀어 글로 쓴 것: 글이 다 있으면 맞은 것
    has=bool(T['notes']); X=lambda s:re.sub(r'\d+\)','',s) if has else s   # 각주 있는 문서는 「1)」 번호를 셀 글로 남겼든 아니든 같게 본다
    # 자동 문단 번호·글머리표는 파일에 글로 들어 있지 않으므로, 그 자리에 여섯 글자까지는 있어도 없어도 맞은 것으로 본다
    FR=re.compile(r'\((?:[^()]|\([^()]*\))*\)/\((?:[^()]|\([^()]*\))*\)')
    bag=lambda s:Counter(c for c in PUA.sub('',s))
    E=lambda a,v: E0(a,v) or a is not None and (OBJ in v and bag(a)==bag(v) or FR.search(a) is not None and bool(fr) and E0(FR.sub('',a),v))
    E0=lambda a,v:a is not None and (a==v or X(a)==X(v) or PUA.search(v) is not None and re.fullmatch(''.join('.{0,10}' if c==NUM else '.{0,2}' if PUA.match(c) else re.escape(c) for c in X(v)),X(a),re.S) is not None)
    for i,w in enumerate(W):
        if i in fr:   # 분수처럼 쓴 두 줄짜리 표를 「(위)/(아래)」로 풀어 쓴 것은 뜻이 같으므로 맞은 것으로 본다
            A['frac']+=1; A['cell_t']+=2; A['cell_h']+=2; A['tbl_t']+=1; A['tbl_h']+=1; A['full_h']+=1
            if T['tables'][i]['depth']>1: A['nest_t']+=1; A['nest_h']+=1
            continue
        if i in one: A['one']+=1; A['cell_t']+=1; A['cell_h']+=1; A['tbl_t']+=1; A['tbl_h']+=1; A['full_h']+=1; (A.update(nest_t=1,nest_h=1) if T['tables'][i]['depth']>1 else 0); continue
        j=pair.get(i); g=G[j] if j is not None else {}; ok=0; dp=T['tables'][i]['depth']; mg=merged(T['tables'][i]['cells'])
        for q,v in w.items():
            h=E(g.get(q),v); ok+=h
            A['cell_t']+=1; A['cell_h']+=h
            if q in mg: A['merge_t']+=1; A['merge_h']+=q in g
            if not h: miss.append(f"셀 | 표 {i+1} {q[0]+1}행 {q[1]+1}열 | 정답: {v.replace(NUM,'')[:80]} | 결과: "+('(표 없음)' if not g else '(그 자리에 셀 없음)' if q not in g else g[q][:80]))
        A['tbl_t']+=1; A['tbl_h']+=set(g)==set(w); A['full_h']+=ok==len(w)
        if dp>1: A['nest_t']+=1; A['nest_h']+=set(g)==set(w) and j is not None and out[j]['depth']==dp
    D=Counter(note_key(v) for v in footnotes(md).values()); body=body_of(md)
    for n in T['notes']:
        k=note_key(n); A['note_t']+=1; A['notetext_h']+=k in body
        q=k if D[k]>0 else next((x for x in D if D[x]>0 and (x==re.sub(r'^\d+\)?','',k) or re.sub(r'^\d+\)?','',x)==k or PUA.search(k) and re.fullmatch(''.join('.{0,2}' if PUA.match(c) else re.escape(c) for c in k),x,re.S))),None)
        if q is None:
            z=re.compile(''.join('.{0,10}' if c in(NUM,OBJ) else '.{0,2}' if PUA.match(c) else re.escape(c) for c in N(MATH.sub(EQ,LINK.sub(r'\1',n)))),re.S); q=next((x for x in D if D[x]>0 and z.fullmatch(x)),None)
        if q is not None: D[q]-=1; A['note_h']+=1
        else: miss.append('각주 | 정답: '+n.strip()[:80])
    F=5; b2=body_of(raw); BS={x[i:i+F] for x in(body,b2) for i in range(len(x)-F+1)}
    for p in T.get('body',[]):   # 표 밖 본문: 글자가 결과에 이어진 채로 있는지
        seg=[x for x in PUA.split(N(p)) if x.replace(EQ,'')]; k=''.join(seg)
        if not k: continue
        k=''.join(seg)
        A['par_t']+=1; A['ch_t']+=len(k)
        if all(x in body or x in b2 for x in seg): A['par_h']+=1; A['ch_h']+=len(k); continue
        cov=[]
        for x in seg:
            v=[x in body or x in b2]*len(x)
            for i in range(len(x)-F+1):
                if x[i:i+F] in BS: v[i:i+F]=[True]*F
            cov+=v
        s=sum(cov); A['ch_h']+=s
        if s==len(k): A['par_h']+=1
        else: miss.append('본문 | 정답: '+k[:100]+' | 빠진 글자: '+''.join(c for c,v in zip(k,cov) if not v)[:80])
    H=Counter(parse_tex(s) for s in tex_in(md))
    for s in T['eq']:
        k=parse_hwp(s)
        if not k[0]: continue        # 원본에 빈 채로 들어 있는 수식은 세지 않는다
        A['eq_t']+=1
        if H[k]>0: H[k]-=1; A['eq_h']+=1
        else: miss.append(f"수식 | 원본: {' '.join(s.split())[:120]} | 정답: {k}")
    return A,miss
ROW=[('표(셀 나눔이 원본과 같음)','tbl_h','tbl_t'),('표 안의 표(단계까지 같음)','nest_h','nest_t'),('합친 셀(자리와 크기)','merge_h','merge_t'),('셀(자리와 글)','cell_h','cell_t'),('모든 셀이 맞은 표','full_h','tbl_t'),('각주(본문 표시와 글)','note_h','note_t'),('수식(표준 LaTeX, 글자·분수·첨자)','eq_h','eq_t'),('본문 글자(표 밖)','ch_h','ch_t')]
def total(folder,T,strip=()):
    S=Counter(); miss=[]; per=[]
    for k in sorted(T):
        f=os.path.join(folder,k+'.md'); md=open(f,encoding='utf-8').read() if os.path.exists(f) else ''
        if not md: miss.append(k+' | 결과 파일 없음')
        a,m=score(md,T[k],strip); S.update(a); miss+=[k+' | '+x for x in m]; per.append((k,a))
    return S,miss,per
def show(S): 
    for n,h,t in ROW: print(f'{n}: {S[h]:,} / {S[t]:,} ({S[h]/S[t]*100:.1f}%)' if S[t] else f'{n}: 해당 없음')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('folder'); ap.add_argument('--notes'); ap.add_argument('--misses'); ap.add_argument('--detail'); a=ap.parse_args()
    T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'truth.json'),encoding='utf-8'))
    strip=[l for l in open(a.notes,encoding='utf-8').read().split('\n') if l and l[0]!='#'] if a.notes else []
    S,miss,per=total(a.folder,T,strip); print(f'문서 {len(T)}건'); show(S)
    if a.misses: open(a.misses,'w',encoding='utf-8').write('\n'.join(miss)+'\n')
    if a.detail:
        with open(a.detail,'w',encoding='utf-8-sig',newline='') as o:
            w=csv.writer(o); w.writerow(['문서']+[x for n,_,_ in ROW for x in(n+' 맞음',n+' 전체')]); [w.writerow([k]+[c[x] for _,h,t in ROW for x in(h,t)]) for k,c in per]
