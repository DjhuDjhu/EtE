import json,zlib,base64,re,collections
d=json.load(open('/home/claude/price/ninja.json'));o=d['o']
R='/home/claude/price/raw/'
L=lambda f:[json.loads(x) for x in open(R+f)]
c=[];u=[];t=[]
KEEP='Currency Fragments Abyss UncutGems LineageSupportGems Essences SoulCores Idols Runes Ritual Expedition Delirium Breach Verisium Forgemarks'.split()
TN=dict(UncutGems='Uncut gem',LineageSupportGems='Lineage support gem',Ritual='Omen',Fragments='Fragment',Abyss='Abyssal bone',Essences='Essence',SoulCores='Soul core',Idols='Idol',Runes='Rune',Delirium='Liquid emotion',Breach='Catalyst or breach item')
for k in KEEP:
    for i,n,v,vol,tr,sp in o[k]: c.append([n,v,tr,TN.get(k,k),vol,sp])
if not any(x[0]=='Divine Orb' for x in c): c.append(['Divine Orb',1,0,'Currency',0,[]])
for k,v in o.items():
    if k in KEEP: continue
    for n,b,var,p,ls,tr,cor,cat,sp in v:
        if k=='PrecursorTablets': t.append([n,var,p,ls,tr,sp])
        else: u.append([n,b,p,ls,tr,cor,k[6:],sp])
en,fr=L('en_items.ndjson'),L('fr_items.ndjson')
TG={i['refName']:i['tradeTag'] for i in en if i.get('tradeTag') and i.get('refName')}
for x in c: x.append(TG.get(x[0],0))
gear='Body Armour|Helmet|Gloves|Boots|Shield|Focus|Buckler|Targe|CrestShield|One Hand Mace|Two Hand Mace|Warstaff|Bow|Spear|Crossbow|Two Hand Sword|Talisman|Ring|Amulet|Dagger|One Hand Sword|TrapTool|Belt|Flask|Staff|Map|Wand|Flail|Two Hand Axe|One Hand Axe|Charm|Quiver|Sceptre|Jewel|TowerAugment|Relic'.split('|')
T={'Body Armour':'armour.chest','Helmet':'armour.helmet','Gloves':'armour.gloves','Boots':'armour.boots','Shield':'armour.shield','Focus':'armour.focus','Buckler':'armour.buckler','Targe':'armour.shield','CrestShield':'armour.shield','One Hand Mace':'weapon.onemace','Two Hand Mace':'weapon.twomace','Warstaff':'weapon.warstaff','Bow':'weapon.bow','Spear':'weapon.spear','Crossbow':'weapon.crossbow','Two Hand Sword':'weapon.twosword','Talisman':'weapon.talisman','Ring':'accessory.ring','Amulet':'accessory.amulet','Dagger':'weapon.dagger','One Hand Sword':'weapon.onesword','TrapTool':'weapon.trap','Belt':'accessory.belt','Flask':'flask','Staff':'weapon.staff','Map':'map.waystone','Wand':'weapon.wand','Flail':'weapon.flail','Two Hand Axe':'weapon.twoaxe','One Hand Axe':'weapon.oneaxe','Charm':'flask.charm','Quiver':'armour.quiver','Sceptre':'weapon.sceptre','Jewel':'jewel','TowerAugment':'map.tablet','Relic':'sanctum.relic'}
T.update(Shield='armour.towershield',Targe='armour.targe',CrestShield='armour.crestshield')
b=collections.defaultdict(list);bs=set()
for i in en:
    k=(i.get('craftable')or{}).get('category')
    if i['namespace']=='ITEM' and k in T and i.get('refName') and i['refName'] not in bs: b[T[k]].append(i['refName']);bs.add(i['refName'])
want={x[0] for x in c+u+t}|bs|{i['refName'] for i in en if i['namespace']=='UNIQUE' and i.get('refName')}
F={}
for i in fr:
    if i.get('refName') in want and i.get('name') and i['name']!=i['refName']: F.setdefault(i['name'],i['refName'])
def fl(l):
    r=[]
    for x in L(l+'_stats.ndjson'): r+=[x] if 'ref' in x else x.get('stats',[])
    return r
E_,F_=fl('en'),fl('fr');assert len(E_)==len(F_) 
print('same order',sum(a['ref']==b_['ref'] for a,b_ in zip(E_,F_)),len(E_))
def m(x):
    r=[]
    for y in x.get('matchers',[]):
        s=y['string'].strip()
        if y.get('negate'): s='!'+s
        elif 'value' in y: s='='+str(y['value'])+'|'+s
        r.append(s)
    return r
C=dict(explicit='e',implicit='i',fractured='f',enchant='n',rune='r',desecrated='d',crafted='c')
S=[];odd=0;frm=collections.defaultdict(list)
for x in F_: frm[(x['ref'],x.get('id'))].append(x)
for x in E_:
    I=((x.get('trade')or{}).get('ids'))or{};g=collections.OrderedDict()
    for k,v in I.items():
        if k in C:
            for z in v:
                assert z.startswith(k+'.stat_'),z
                g.setdefault(z.split('.stat_')[1],'');g[z.split('.stat_')[1]]+=C[k]
    if not g: continue
    f=frm[(x['ref'],x.get('id'))].pop(0) if frm[(x['ref'],x.get('id'))] else {}
    fl_=('L' if (x.get('id')or'').startswith('local_') else '')+('M' if (x.get('id')or'').startswith('map_') else '')+('-' if x.get('better')==-1 else '')+('O' if (x.get('trade')or{}).get('option') else '')
    a,bb=m(x),m(f);S.append([';'.join(k+v for k,v in g.items()),fl_,a,[] if a==bb else bb])
D=dict(at=d['at'],ex=d['rates']['exalted'],ch=d['rates']['chaos'],lg='Conquerors of Wraeclast',c=c,u=u,t=t,b=b,f=F,s=S)
j=json.dumps(D,ensure_ascii=False,separators=(',',':')).encode();z=base64.b64encode(zlib.compress(j,9)).decode()
open('/home/claude/price/price.b64','w').write(z);json.dump(D,open('/home/claude/price/price.json','w'),ensure_ascii=False)
print(len(c),len(u),len(t),len(bs),len(F),len(S),len(j),len(z),[k for k in gear if k not in T])
for w in('Divine Orb','Headhunter',"Kaom's Heart"): print([k for k,v in F.items() if v==w])
