"""채점기 점검. 결과를 일부러 망가뜨려 그 항목의 점수만 내려가는지 본다.
쓰는 법: python selftest.py [결과폴더] [--notes 목록]   (처음 값: results/reada, notes_reada.txt)"""
import sys,re,os,json,tempfile,shutil
import score as s
here=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(here+'/truth.json',encoding='utf-8'))
F=sys.argv[1] if len(sys.argv)>1 and sys.argv[1][0]!='-' else here+'/results/reada'
strip=[l for l in open(here+'/notes_reada.txt',encoding='utf-8').read().split('\n') if l and l[0]!='#']
def run(f):
    with tempfile.TemporaryDirectory() as d:
        for k in T:
            p=os.path.join(F,k+'.md'); md=open(p,encoding='utf-8').read() if os.path.exists(p) else ''
            for r in strip: md=re.sub(r,'',md,flags=re.M)
            open(os.path.join(d,k+'.md'),'w',encoding='utf-8').write(f(md))
        S,_,_=s.total(d,T); return {h:S[h] for _,h,_ in s.ROW}
base=run(lambda m:m); ok=True
def check(name,f,down,same=()):
    global ok
    r=run(f); a=all(r[h]<base[h] for h in down); b=all(r[h]==base[h] for h in same); ok&=a and b
    print('통과' if a and b else '실패',name,{h:f'{base[h]}→{r[h]}' for h in list(down)+list(same)})
M=lambda f:(lambda m:s.MATH.sub(lambda x:f(x[0]),m))
check('합친 칸 표시(colspan)를 지움',lambda m:re.sub(r' colspan="?\d+"?','',m),['merge_h','cell_h','tbl_h'],['note_h','eq_h'])
check('안쪽 표를 글로 풂',lambda m:re.sub(r'(<td[^>]*>(?:(?!</?t[dr]|</?table).)*)<table>(.*?)</table>',lambda x:x[1]+re.sub('<[^>]*>',' ',x[2]),m,flags=re.S),['nest_h','cell_h'],['note_h'])
check('표마다 마지막 줄을 버림',lambda m:re.sub(r'<tr>(?:(?!<tr>).)*</tr></table>','</table>',m,flags=re.S),['cell_h','tbl_h'],['eq_h'][:0])
check('셀 글에서 숫자 하나를 바꿈',lambda m:re.sub(r'(<td[^>]*>[^<]*?)1',r'\g<1>7',m),['cell_h'],['tbl_h','nest_h','merge_h'])
check('본문의 각주 표시를 지움',lambda m:re.sub(r'\[\^[^\]]+\](?!:)','',m),['note_h'],['cell_h','eq_h'])
check('수식의 달러 표시를 지움',M(lambda x:x.strip('$')),['eq_h'],['note_h'])
check('분수를 나눗셈 글로 풂',M(lambda x:x.replace('\\frac','')),['eq_h'],['cell_h','note_h'])
check('첨자를 보통 글자로 풂',M(lambda x:re.sub(r'[_^]','',x)),['eq_h'],['cell_h','note_h'])
check('빈 결과',lambda m:'',[h for _,h,_ in s.ROW])
print('모두 통과' if ok else '실패한 점검이 있음'); sys.exit(not ok)
