import sys,re,json,zlib,base64;sys.path.insert(0,'/home/claude/tree')
from gemrules import F,blocks,types
F['spectre']=open('/home/claude/tree/spectre.lua').read()
EF={}
for f,s in F.items():
    for i,t in blocks(s):
        g=lambda k:re.findall(r'\[SkillType\.(\w+)\] = true',(re.search(r'(?m)^\t'+k+r' = \{(.*?)\},?\n',t,re.S) or [0,''])[1])
        c=re.search(r'\n?\tcolor = (\d)',t)
        EF[i]=dict(f=f,ty=g('skillTypes'),mty=g('minionSkillTypes'),req=types(t,'requireSkillTypes'),exc=types(t,'excludeSkillTypes'),add=types(t,'addSkillTypes'),ign='ignoreMinionTypes = true' in t,d=(re.search(r'description = "((?:[^"\\]|\\.)*)"',t) or [0,''])[1],c=int(c[1]) if c else 0,cbs='cannotBeSupported = true' in t)
G=open('/home/claude/tree/Gems.lua').read();T=[];ti={}
def tx(k): 
    if k in('OR','AND','NOT'): return {'OR':-1,'AND':-2,'NOT':-3}[k]
    if k not in ti: ti[k]=len(T);T.append(k)
    return ti[k]
cl=lambda s:re.sub(r'\[([^\]|]*\|)?([^\]]*)\]',r'\2',s.replace('\\n',' ').replace('\\"','"')).strip()
def short(s,n):
    s=cl(s)
    if len(s)<=n: return s
    p=[m.end() for m in re.finditer(r'[.!] ',s) if m.end()<=n+1]
    return s[:p[-1]].strip() if p else s[:s.rfind(' ',0,n-1)]+'…'
SU={};AC={};miss=0
for m in re.finditer(r'(?m)^\t\["[^"]+"\] = \{\n(.*?)^\t\}',G,re.S):
    t=m[1];n=re.search(r'\tname = "((?:[^"\\]|\\.)*)"',t);ids=re.findall(r'(?:grantedEffectId|additionalGrantedEffectId\d*) = "([^"]+)"',t)
    if not n or not ids: continue
    n=n[1].replace('\\"','"');E=[EF[i] for i in ids if i in EF]
    if not E: miss+=1;continue
    if ids[0].startswith('Support') or E[0]['f'].startswith('sup'):
        if not n: continue
        e=E[0];SU[n]=[e['c'],short(e['d'],190),[tx(k) for k in e['req']],[tx(k) for k in e['exc']],[tx(k) for k in e['add']],1 if e['ign'] else 0]
    else:
        ty=[sorted({tx(k) for k in e['ty']}) for e in E if e['ty']];mt=sorted({tx(k) for e in E for k in e['mty']})
        if n in AC: AC[n][0]+=[z for z in ty if z not in AC[n][0]]
        else: AC[n]=[ty,mt,short(E[0]['d'],150),E[0]['c']]
D=dict(t=T,s=SU,a=AC);j=json.dumps(D,ensure_ascii=False,separators=(',',':')).encode();z=base64.b64encode(zlib.compress(j,9)).decode()
open('gem.b64','w').write(z);json.dump(D,open('gem.json','w'),ensure_ascii=False);print(len(SU),len(AC),miss,len(j),len(z),len(T))
for n in('Rage III','Heft','Brutality II'): print(n,SU.get(n))
for n in('Sunder','Boneshatter','Spark','Summon Spectre','Convalescence'): print(n,AC.get(n))
