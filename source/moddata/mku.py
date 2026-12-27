import re,glob,json,zlib,base64
num=re.compile(r'\((-?[\d.]+)-(-?[\d.]+)\)|(?<![\w.])(\d+(?:\.\d+)?)')
HD=re.compile(r"^(Version|Variant|Selected Variant|Has Alt|Source|League|Implicits|LevelReq|Requires|Limited to|Radius|Upgrade|Item Level|Sockets|Rune|Quality|Crafted|Unique ID|Selected Alt|Has |Talisman|Note|Charm Slots)\b.*:?")
O={};fix=0
for f in glob.glob('pob/src/Data/Uniques/**/*.lua',recursive=True):
    s=open(f).read()
    for b in re.findall(r'\[\[(.*?)\]\]',s,re.S):
        L=[x.strip() for x in b.strip().split('\n') if x.strip()]
        if len(L)<3: continue
        o=O.setdefault(L[0],{})
        for x in L[2:]:
            if HD.match(x): continue
            x=re.sub(r'\{[^}]*\}','',x).strip()
            R=[]
            def g(m):
                a,c=(m[1],m[2]) if m[1] else (m[3],m[3]);R.append([float(a),float(c)]);return '#'
            t=num.sub(g,x).replace('+-','-')
            t=t.replace('\\n','\n')
            if not t: continue
            if any(a!=c for a,c in R): o[t]=[ [int(v) if v==int(v) else v for v in r] for r in R]
            else: o.setdefault(t,0)
print(len(O),sum(1 for o in O.values() for v in o.values() if v),sum(1 for o in O.values() for v in o.values() if not v))
for n in("The Master's Reach",'Headhunter','Temporalis',"Kalandra's Touch",'Morior Invictus','Prism Guardian'): print(n,O.get(n))
P=json.load(open('../price/price.json'))['u'];names={x[0] for x in P};print('missing',sorted(names-set(O))[:40],len(names-set(O)))
j=json.dumps(O,ensure_ascii=False,separators=(',',':')).encode();z=base64.b64encode(zlib.compress(j,9)).decode();open('uniq.b64','w').write(z);print(len(j),len(z))
