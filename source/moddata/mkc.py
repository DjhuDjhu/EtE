import re,json,zlib,base64,glob,collections
from lupa import LuaRuntime
L=LuaRuntime(unpack_returned_tuples=True);T=lambda t:dict(t.items())
mods=T(L.execute(open('ModItem.lua').read()));ess=T(L.execute(open('Essence.lua').read()))
D=json.load(open('mods.json'));exec(open('mk.py').read().split("used={t")[0].split("mods=T(")[0].split('import re')[0])
PD='pob/src/Data/';LD=lambda f:T(L.execute(open(PD+f+'.lua').read()))
VE={i:m for i,m in LD('ModVeiled').items() if m['type'] and m['affix']};BM=LD('ModBloodmarked');MJ=T(L.execute(open('ModJewel.lua').read()));MF=LD('ModFlask');MC=LD('ModCharm');EM=LD('LiquidEmotions')
wkv=lambda m:list(zip(T(m['weightKey']).values(),T(m['weightVal']).values()))
def cls(v):
    if v['type']=='Jewel': return v['name']
    if v['type']=='Flask': return 'Life Flask' if 'life_flask' in T(v['tags']) else 'Mana Flask'
    return v['type']
B={}
for f in sorted(glob.glob('b2/*.lua')):
    t=L.table();L.execute(open(f).read())(t)
    for k,v in t.items():
        if v['name']=='Timeless Jewel' or v['type']=='Jewel' and 'ewel' in v['name'] and 'Time-Lost' not in v['name'] or 'ltimate' in v['name']: continue
        B[v['name']]=(cls(v),tuple(T(v['tags'])))
WK={k for M_ in(mods,VE,BM,MJ,MF,MC) for m in M_.values() for k in T(m['weightKey']).values()}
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
print('essence mods not in ModItem',len(miss))
# ---- the other sources. Every line keeps where it comes from:
# d bone (da dk du = Amanamu Kurgal Ulaman), w otherworldly, m c Genesis Tree minion or caster, bNAME Bloodvial, iNAME influence rune
cn=lambda k:None
CS={}
for c,a in B.values(): CS.setdefault(tuple(t for t in sorted(a) if t in WK and t!='default')+('default',),c)
JEWELS={'Ruby','Emerald','Sapphire','Diamond'};isjw=lambda c:c.replace('Time-Lost ','') in JEWELS;isfl=lambda c:c in('Life Flask','Mana Flask','Charm')
F0=F
def add(M_,src,okc,extra=(),pre=''):
    n=0
    for i,m in M_.items():
        w=wkv(m);E=tuple(k for k,t in enumerate(TS) if okc(CS[t]) and elig(w,t+tuple(extra)) and not(extra and elig(w,t)))
        if not E: continue
        P=[tpl(m[k]) for k in range(1,9) if m[k]]
        if not P: continue
        if P[0][0].startswith('Legacy of'): P=[('1 of the 14 Legacies of Mageblood'.replace('1 of the 14','One of 14').replace('14','fourteen'),[])]
        q=src(i,m) if callable(src) else src
        F.setdefault((m['type'],m['group'],'\n'.join(p[0] for p in P))+((q,) if q else ()),[]).append((m['level'],[z for p in P for z in p[1]],E,pre+i));n+=1
    return n
gear=lambda c:not isjw(c) and not isfl(c)
lord=lambda i,m:'d'+{'Ama':'a','Kur':'k','Ula':'u'}.get(re.sub('^of ','',m['affix'])[:3],'')
DE={i:m for i,m in VE.items() if i.startswith('AbyssMod')};OW={i:m for i,m in VE.items() if any(a=='breach_desecration' and b>0 for a,b in wkv(m))}
print('hidden',len(DE),'otherworldly',len(OW),'other',[i for i in VE if i not in DE and i not in OW][:14])
print('bone lines',add(DE,lord,lambda c:not isfl(c)))
print('otherworldly',add(OW,'w',lambda c:c in('Ring','Belt','Amulet'),('breach_desecration',)))
for t_,q in(('genesis_tree_minion','m'),('genesis_tree_caster','c')):
    n=0
    for i,m in mods.items():
        w=wkv(m)
        if not any(a==t_ and b>0 for a,b in w): continue
        ns=[(a,b) for a,b in w if not a.startswith('genesis_tree')];E=tuple(k for k,t in enumerate(TS) if CS[t] in('Ring','Belt') and elig([(a,b) for a,b in w if a==t_ or not a.startswith('genesis_tree')],t) and not elig(ns,t))
        if not E: continue
        P=[tpl(m[k]) for k in range(1,9) if m[k]];F.setdefault((m['type'],m['group'],'\n'.join(p[0] for p in P),q),[]).append((m['level'],[z for p in P for z in p[1]],E,'g'+i));n+=1
    print(t_,n)
VI={'conquerors_vampire_mod':'Sevira','conquerors_ezomyte_mod':'Eldra','conquerors_maraketh_mod':'Rithva','conquerors_karui_mod':'Komaki'}
print('blood',len(BM),add(BM,lambda i,m:'b'+next(VI[x] for x in T(m['modTags']).values() if x in VI),gear))
wp=lambda c:gear(c) and not re.search('Sceptre|Armour|Helmet|Gloves|Boots|Shield|Buckler|Targe|Focus|Ring|Amulet|Belt|Quiver',c)
for t_,q,o_ in(('soul',"Medved's Tending",lambda c:c=='Body Armour'),('destruction',"Thrud's Might",wp),('berserking',"Vorana's Carnage",lambda c:c=='Helmet'),('decay',"Katla's Gloom",lambda c:c=='Gloves'),('marksman',"Kolr's Hunt",lambda c:c=='Gloves'),('chronomancy',"Uhtred's Sidereus",lambda c:c=='Boots')): print(t_,add(mods,'i'+q,o_,(t_,)))
print('jewels',add(MJ,'',isjw),'flasks',add(MF,'',lambda c:c in('Life Flask','Mana Flask')),'charms',add(MC,'',lambda c:c=='Charm'))
# the 13 Alloys and the Liquid Emotions work like a Perfect Essence
SH=['Tower Shield','Crest Shield','Buckler','Targe'];MW=['Bow','Claw','Crossbow','Dagger','Flail','One Hand Axe','One Hand Mace','One Hand Sword','Quarterstaff','Spear','Talisman','Trap','Two Hand Axe','Two Hand Mace','Two Hand Sword'];AW=MW+['Wand','Staff','Sceptre'];AG=['Body Armour','Helmet','Gloves','Boots','Focus']+SH;JB=['Ring','Amulet','Belt']
PUP=('Suffix','MinionGainPuppetMasterOnCommand','#% Surpassing Chance to gain a Puppet Master stack whenever you use a Command Skill')
AL={'Runic Alloy':{'Ring':'MaximumRunicWard1','Amulet':'MaximumRunicWardPercent1','Belt':'RunicWardRechargeRate1'},
'Adaptive Alloy':{'Staff':'DamageAsExtraFireTwoHandWhileMissingRunicWard1','Wand':'DamageAsExtraFireWhileMissingRunicWard1','Gloves':'AttackSpeedIfMissingWardRecently1','Sceptre':'*'},
'Protective Alloy':{'Belt':'RecoverRunicWardOnCharmUse1',**{c:'MaximumRunicWardWeapon1' for c in AW},**{c:'RunicWardOnBlock1' for c in SH}},
'Expansive Alloy':{'Gloves':'RemnantPickupRange1','Body Armour':'PresenceAreaOfEffect1','Helmet':'ManaCostEfficiency1','Boots':'TemporaryMinionSkillLimit1'},
'Swift Alloy':{'Gloves':'CastSpeedGloves1','Ring':'AttackSpeedRing1',**{c:'TotemPlacementSpeed1' for c in SH+['Focus']}},
'Cyclonic Alloy':{'Body Armour':'ReducedSlowPotency1','Boots':'SkillEffectDuration1','Gloves':'DamagingAilmentDuration1','Helmet':'ArchonDuration1'},
'Prismatic Alloy':{'Gloves':'ElementalPenetration1','Sceptre':'MinionDamagingAilmentMagnitude1',**{c:'AilmentMagnitude1' for c in MW},**{c:'ExposureEffect1' for c in('Focus','Staff','Wand')}},
'Mystic Alloy':{'Helmet':'SpellAreaOfEffect1','Gloves':'AttackAreaOfEffect1','Boots':'SpiritOnBoots1','Quiver':'ChanceToChain1','Wand':'MaximumElementalInfusions1','Staff':'MaximumElementalInfusions1'},
'Sovereign Alloy':{**{c:'EffectOfSocketedAugments1' for c in AW},**{c:'LocalWardIncreasePercent1' for c in AG},**{c:'EffectOfResistanceMods1' for c in JB}},
'Celestial Alloy':{'Staff':'SpellLevelManaHybrid1','Wand':'SpellLevelManaHybrid1',**{c:'AccuracyCritChanceHybrid1' for c in MW}},
'Transcendent Alloy':{'Staff':'CastSpeedDamageAsExtraColdHybrid1','Wand':'CastSpeedDamageAsExtraColdHybridOneHand1','Focus':'CastSpeedDamageAsExtraColdHybridOneHand1',**{c:'AttributeIncreasedLocalPhysicalDamageHybrid1' for c in MW}},
"The Runebinder's Alloy":{'Staff':'NaturesArchon1','Wand':'ElementalSkillLimit1','Sceptre':'PuppeteerStacks1','Crossbow':'BallistaLimit1','Bow':'MarkEffect'},
"The Runefather's Alloy":{'One Hand Mace':'RetainGlory1','Two Hand Mace':'RetainGlory1','Quarterstaff':'BellLimit1','Spear':'MeleeStrikeRange1','Talisman':'LightningDamageIgnites1'}}
usedA=set()
for n_,X in AL.items():
    for c,k in X.items():
        if k=='*': F.setdefault(PUP,[(1,[30,50],(),'AlloyPuppet')]);continue
        m=mods['Alloy'+k];P=[tpl(m[q]) for q in range(1,9) if m[q]];usedA.add('Alloy'+k);K_=(m['type'],m['group'],'\n'.join(p[0] for p in P))
        if not any(z[3]=='Alloy'+k for z in F.get(K_,[])) and not any(z[3]=='Alloy'+k for V_ in F.values() for z in V_): F.setdefault(K_,[]).append((m['level'],[z for p in P for z in p[1]],(),'Alloy'+k))
print('alloy lines that no alloy gives any more',sorted(i for i in mods if i.startswith('Alloy') and i not in usedA))
for e in EM.values():
    for c,z in T(e['mods']).items():
        for s_,k in T(z).items():
            m=MJ[k]
            if not any(q[3]==k for V_ in F.values() for q in V_):
                P=[tpl(m[q]) for q in range(1,9) if m[q]];F.setdefault((m['type'],m['group'],'\n'.join(p[0] for p in P)),[]).append((m['level'],[q for p in P for q in p[1]],(),k))
XS={}
for n_,k,R in(('Lesser Essence of the Infinite','A1',[9,12]),('Essence of the Infinite','A2',[17,20]),('Greater Essence of the Infinite','A3',[25,27])):
    F.setdefault(('Suffix','EssenceRandomAttribute','+# to Strength, Dexterity or Intelligence, one of them by luck'),[]).append((1,R,(),k));XS[n_]=k
F.setdefault(('Suffix','EssenceRandomAttributePercent','#% increased Strength, Dexterity or Intelligence, one of them by luck'),[]).append((1,[7,10],(),'A5'));XS['Perfect Essence of the Infinite']='A5'
F.setdefault(('Prefix','EssenceGrantedPassive','Allocates a random Notable Passive Skill'),[]).append((1,[],(),'DEL'))
f=[];loc={}
for kk,V in F.items():
    ty,gr,t=kk[:3];sr=kk[3] if len(kk)>3 else ''
    V.sort(key=lambda v:(v[0],v[1]))
    for j,v in enumerate(V): loc[v[3]]=(len(f),j)
    f.append([1 if ty=='Suffix' else 0,gr,t,[[lv,mk(E),R] for lv,R,E,i in V]]+([sr] if sr else []))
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
ES_=T(L.execute(open('Essence.lua').read()))
FX={'Warstaff':'Quarterstaff','CrestShield':'Crest Shield','TowerShield':'Tower Shield'}
for v in ES_.values():
    if v['name'] in XS: o[v['name']]={FX.get(c,c):loc[XS[v['name']]] for c in T(v['mods'])}
o.setdefault('Essence of Delirium',{})['Body Armour']=loc['DEL']
for n_ in list(o):
    if 'TrapTool' in o[n_]: o[n_]['Trap']=o[n_].pop('TrapTool')
for n_,X in AL.items(): o[n_]={c:loc['AlloyPuppet' if k=='*' else 'Alloy'+k] for c,k in X.items()}
for e in EM.values():
    r={}
    for c,z in T(e['mods']).items():
        q=[loc[k] for k in T(z).values()]
        if q: r[('Time-Lost ' if e['radiusJewel'] else '')+c]=q[0] if len(q)==1 else q
    if r: o[e['name']]=r
AR=[('str_dex_int_armour','Armour, evasion, energy shield'),('str_int_armour','Armour, energy shield'),('str_dex_armour','Armour, evasion'),('dex_int_armour','Evasion, energy shield'),('str_armour','Armour'),('dex_armour','Evasion'),('int_armour','Energy shield')]
EL={'fire':'Fire','cold':'Cold','lightning':'Lightning','chaos':'Chaos','physical':'Physical'}
rq={};BB={}
for fn in glob.glob('b2/*.lua'):
    t=L.table();L.execute(open(fn).read())(t)
    for k,v in t.items(): BB[v['name']]=v;rq[v['name']]=(T(v['req']).get('level') or 1) if v['req'] else 1
V=collections.OrderedDict()
for n,(c,t) in B.items():
    if c=="Prospero's Coin" or re.match('Golden |Rune|Grasping|Trarthan',n) or c in('Fishing Rod','Transcendent Limb'): continue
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
        if isjw(c): R.append((0,0,[n,1,'','']));continue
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
