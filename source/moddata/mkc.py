import re,json,zlib,base64,glob,collections
from lupa import LuaRuntime
L=LuaRuntime(unpack_returned_tuples=True);T=lambda t:dict(t.items())
mods=T(L.execute(open('ModItem.lua').read()));ess=T(L.execute(open('Essence.lua').read()))
D=json.load(open('mods.json'));exec(open('mk.py').read().split("used={t")[0].split("mods=T(")[0].split('import re')[0])
B={}
for f in sorted(glob.glob('b2/*.lua')):
    t=L.table();L.execute(open(f).read())(t)
    for k,v in t.items(): B[v['name']]=(v['type'],tuple(T(v['tags'])))
WK={k for m in mods.values() for k in T(m['weightKey']).values()}
TS=sorted({tuple(t for t in sorted(c) if t in WK and t!='default')+('default',) for a,c in B.values()})
print('sets',len(TS),max(int(k.split(',')[1]) for k in D['b'])+1,sum(len(x) for x in D['b'].values()),len(B))
def elig(w,ts):
    for k,v in w:
        if k in ts: return v>0
    return False
num=re.compile(r'\((-?[\d.]+)-(-?[\d.]+)\)|(?<![\w.])(\d+(?:\.\d+)?)')
g=lambda x:int(x) if x==int(x) else x
def tpl(s):
    R=[]
    def f(m):
        a,b=(m[1],m[2]) if m[1] else (m[3],m[3]);R.extend((g(float(a)),g(float(b))));return '#'
    return num.sub(f,s),R
masks={};ML=[]
def mk(E):
    if E not in masks: masks[E]=len(ML);ML.append(E)
    return masks[E]
gen=[i for i,m in mods.items() if any(x.startswith('genesis_tree') for x in T(m['weightKey']).values())];print('genesis mods',len(gen),gen[:6])
F=collections.OrderedDict();miss=set();ei=collections.defaultdict(list)
for e in ess.values():
    for c,m in T(e['mods']).items():
        if m not in mods: miss.add(m)
        else: ei[m].append((e['name'],c))
for i,m in mods.items():
    w=[(a,b) for a,b in zip(T(m['weightKey']).values(),T(m['weightVal']).values()) if not a.startswith('genesis_tree')];E=tuple(k for k,t in enumerate(TS) if elig(w,t))
    if not E and i not in ei: continue
    P=[tpl(m[k]) for k in range(1,9) if m[k]]
    F.setdefault((m['type'],m['group'],'\n'.join(p[0] for p in P)),[]).append((m['level'],[z for p in P for z in p[1]],E,i))
print('essence mods not in ModItem',miss)
f=[];loc={}
for (ty,gr,t),V in F.items():
    V.sort(key=lambda v:(v[0],v[1]))
    for j,v in enumerate(V): loc[v[3]]=(len(f),j)
    f.append([1 if ty=='Suffix' else 0,gr,t,[[lv,mk(E),R] for lv,R,E,i in V]])
CN={'Warstaff':'Quarterstaff','TowerShield':'Tower Shield','CrestShield':'Crest Shield'}
exc=open('ModItemExclusive.lua').read();DS={}
for i,a in re.findall(r'\["(EssenceDisplayDefences\w+)"\] = \{ affix = "", "\((\d+)-',exc): DS[i]=int(a)
o={}
for e in ess.values():
    r={}
    for c,m in T(e['mods']).items():
        c=CN.get(c,c)
        if m in loc: r[c]=loc[m]
        elif m in DS and c!='Amulet': r[c]=DS[m]
    if r: o[e['name']]=r
AR=[('str_dex_int_armour','Armour, evasion, energy shield'),('str_int_armour','Armour, energy shield'),('str_dex_armour','Armour, evasion'),('dex_int_armour','Evasion, energy shield'),('str_armour','Armour'),('dex_armour','Evasion'),('int_armour','Energy shield')]
EL={'fire':'Fire','cold':'Cold','lightning':'Lightning','chaos':'Chaos','physical':'Physical'}
rq={};BB={}
for fn in glob.glob('b2/*.lua'):
    t=L.table();L.execute(open(fn).read())(t)
    for k,v in t.items(): BB[v['name']]=v;rq[v['name']]=(T(v['req']).get('level') or 1) if v['req'] else 1
V=collections.OrderedDict()
for n,(c,t) in B.items():
    if c=="Prospero's Coin" or re.match('Golden |Rune|Grasping|Trarthan',n): continue
    k=tuple(x for x in sorted(t) if x in WK and x!='default')+('default',);V.setdefault((c,k),[]).append(n)
v=[]
for (c,k),N in V.items():
    lab=''
    if c in('Body Armour','Helmet','Gloves','Boots'): lab=next((b for a,b in AR if a in k),'')
    elif c in('Wand','Staff'):
        no=[x for x in EL if f'no_{x}_spell_mods' in k];lab=EL[[x for x in EL if x not in no][0]]+' skill' if no else 'Any element'
    elif c=='Sceptre': lab='Rattling Sceptre' if 'physical_implicit_skill' in k else 'Other sceptres'
    R=[]
    for n in N:
        b=BB[n];im=(b['implicit'] or '').replace('\n',' / ');tg=T(b['tags'])
        if 'not_for_sale' in tg or 'demigods' in tg or re.search('Modifiers? allowed',im): continue
        A=T(b['armour']) if b['armour'] else {};w=T(b['weapon']) if b['weapon'] else {}
        im=re.sub(r'Grants Skill: Level \(1-20\) ','Skill: ',im);im=re.sub(r'Grants Skill: ','Skill: ',im)
        st='';sc=rq[n]
        if A:
            P=[(A.get('Armour'),'armour'),(A.get('Evasion'),'evasion'),(A.get('EnergyShield'),'energy shield')];st=', '.join(f'{x} {y}' for x,y in P if x);sc=sum(x*(2.5 if y=='energy shield' else 1) for x,y in P if x)
        elif w and c not in('Wand','Staff','Sceptre'):
            d=sum((w.get(k+'Min',0)+w.get(k+'Max',0))/2 for k in('Physical',))*w['AttackRateBase'];st=f'{d:.0f} physical damage per second' if d else '';sc=d
        if c in('Wand','Staff','Sceptre') and not im: sc-=100
        R.append((-sc,-rq[n],[n,rq[n],st,im]))
    R.sort(key=lambda r:r[:2])
    if isinstance(R[0][0],float) or len(R)>1:
        if R[1:] and c in('Body Armour','Helmet','Gloves','Boots') and R[0][0]<1.6*R[1][0]: R.pop(0)
    v.append([c,lab,TS.index(k),[r[2] for r in R][:(40 if c in('Ring','Amulet','Belt') else 14)]])
v.sort(key=lambda x:(x[0],[b for a,b in AR].index(x[1]) if x[1] in [b for a,b in AR] else 0,x[1]))
vi={(x[0],x[2]):i for i,x in enumerate(v)};bm=[[] for _ in v]
for n,(c,t) in B.items():
    k=tuple(x for x in sorted(t) if x in WK and x!='default')+('default',);i=vi.get((c,TS.index(k)))
    if i is not None: bm[i].append(n)
print('bases',sum(map(len,bm)),'of',len(B))
js=json.dumps(dict(m=[list(x) for x in ML],f=f,e=o,v=v,b=bm),ensure_ascii=False,separators=(',',':')).encode()
z=base64.b64encode(zlib.compress(js,9)).decode();open('craft.b64','w').write(z);json.dump(json.loads(js),open('craft.json','w'));print(len(f),len(js),len(z),len(o),len(v))
for x in v: print(x,sum(1 for y in f if any(x[2] in ML[q[1]] for q in y[3])))
# ---- lines that are not prefix or suffix: runes and corruption
RU=T(L.execute(open('ModRunes.lua').read()));sl=collections.Counter();ru={}
for n,x in RU.items():
    for k,m in T(x).items():
        if k in('type','limit') or not hasattr(m,'items'): continue
        sl[k]+=1;tx=[m[i] for i in range(1,9) if m[i]]
        if tx: ru.setdefault(n,{})[k]='\n'.join(tx)
print(sl)
CO=T(L.execute(open('ModCorrupted.lua').read()));co=[]
for i,m in CO.items():
    w=list(zip(T(m['weightKey']).values(),T(m['weightVal']).values()));E=[k for k,x in enumerate(v) if elig(w,TS[x[2]])]
    tx=[m[j] for j in range(1,9) if m[j]]
    if E and tx: co.append(['\n'.join(tx),E])
print('corr',len(CO),len(co),collections.Counter(len(T(m['weightKey'])) for m in CO.values()).most_common(3))
D2=json.loads(js);D2['r']=ru;D2['k']=co
js=json.dumps(D2,ensure_ascii=False,separators=(',',':')).encode();z=base64.b64encode(zlib.compress(js,9)).decode();open('craft.b64','w').write(z);print(len(z))
for nm in('Helmet','Ring','Staff','Bow'):
    i=[k for k,x in enumerate(v) if x[0]==nm][0];print(nm,[c[0].replace('\n',' / ') for c in co if i in c[1]][:12])
