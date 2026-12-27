import re,json,zlib,base64,collections,glob
from lupa import LuaRuntime
L=LuaRuntime(unpack_returned_tuples=True)
T=lambda t:dict(t.items())
mods=T(L.execute(open('ModItem.lua').read()))
B={}
for f in sorted(glob.glob('b2/*.lua')):
    t=L.table();L.execute(open(f).read())(t)
    for k,v in t.items():
        n=v['name'];B[n]=(v['type'],v['subType'] or '',tuple(sorted(T(v['tags']))))
print(len(mods),len(B),collections.Counter(v[0] for v in B.values()))
num=re.compile(r'\((-?[\d.]+)-(-?[\d.]+)\)|(?<![\w.])(\d+(?:\.\d+)?)')
def tpl(s):
    R=[]
    def f(m):
        a,b=(m[1],m[2]) if m[1] else (m[3],m[3]);R.append((float(a),float(b)));return '#'
    return num.sub(f,s),R
tags=collections.OrderedDict();sets=collections.OrderedDict()
used={t for v in B.values() for t in v[2]}
def elig(w,ts):
    for k,v in w:
        if k in ts: return v>0
    return False
WK={k for m in mods.values() for k in T(m['weightKey']).values()}
B={n:(a,b,tuple(t for t in c if t in WK and t!='default')+('default',)) for n,(a,b,c) in B.items()}
TS=sorted({v[2] for v in B.values()});print('tagsets',len(TS))
F=collections.OrderedDict();drop=0
for id_,m in mods.items():
    w=[(k,v) for k,v in zip(T(m['weightKey']).values(),T(m['weightVal']).values())]
    E=tuple(i for i,t in enumerate(TS) if elig(w,t))
    if not E: drop+=1;continue
    lines=[m[i] for i in range(1,9) if m[i]]
    P=[tpl(x) for x in lines]
    for t,r in P:
        F.setdefault((t,m['type'],m['group'],len(lines)),[]).append((m['level'],r,E))

print('families',len(F),'dropped',drop)
# compact: [template, P/S, lines in the mod, group, [[lo,hi,(lo,hi..),level,mask]...]]
masks={};ML=[];out=[]
def mk(E):
    if E not in masks: masks[E]=len(ML);ML.append(E)
    return masks[E]
g=lambda x:int(x) if x==int(x) else x
for (t,ty,gr,n),V in F.items():
    V=sorted(V,key=lambda v:(v[0],v[1]));out.append([t,1 if ty=='Suffix' else 0,n,gr,[[lv,mk(E)]+[g(z) for r in R for z in r] for lv,R,E in V]])
CL=sorted({v[0] for v in B.values()});ti={t:i for i,t in enumerate(TS)}
bs={}
for n,(c,su,t) in B.items(): bs.setdefault(f'{CL.index(c)},{ti[t]}',[]).append(n)
D=dict(c=CL,b=bs,m=[list(e) for e in ML],f=out)
j=json.dumps(D,ensure_ascii=False,separators=(',',':')).encode();z=base64.b64encode(zlib.compress(j,9)).decode();open('mods.b64','w').write(z);json.dump(D,open('mods.json','w'))
print(len(TS),len(ML),len(out),len(j),len(z),CL)
def best(base,tp):
    c,_,t=B[base];k=ti[t];r=[]
    for f in out:
        if f[0]==tp:
            v=[x for x in f[4] if k in ML[x[1]]]
            if v: r.append((f[1],f[2],f[3],len(v),v[-1]))
    return r
for b,t in(('Rattling Sceptre','+# to Level of all Minion Skills'),('Silk Robe','+# to maximum Life'),('Prismatic Ring','#% to Fire Resistance'),('Prismatic Ring','+#% to Fire Resistance'),('Heavy Belt','+# to maximum Life'),('Silk Robe','#% increased Energy Shield')):
    print(b,t,best(b,t) if b in B else 'no base')
