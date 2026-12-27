import json,collections
r=json.load(open('raw/ninja.txt'));t=r[0]['text']
t=t[:t.rfind('"\n')+1] if t.rstrip()[-1]!='"' else t
d=json.JSONDecoder().raw_decode(t)[0]
if isinstance(d,str): d=json.loads(d)
json.dump(d,open('ninja.json','w'))
print(d['at'],d['rates'],d['keys'],{k:len(v) for k,v in d['o'].items()})
for k,v in d['o'].items(): print(k,v[:3], 'noname',sum(1 for x in v if not x[1]))
en=[json.loads(x) for x in open('raw/en_items.ndjson')];fr=[json.loads(x) for x in open('raw/fr_items.ndjson')]
print('fr noname',[i for i in fr if 'name' not in i][:2],sum('name' not in i for i in fr))
print(sum(i.get('name')!=i.get('refName') for i in fr))
W=('Divine Orb',"Kaom's Heart",'Silk Robe','Uncut Spirit Gem','Abyss Tablet',"Ahn's Citadel")
print([(i.get('name'),i.get('refName'),i['namespace']) for i in fr if i.get('refName') in W])
R={i.get('refName') for i in en}
miss=collections.defaultdict(list)
for k,v in d['o'].items():
    for x in v:
        n=x[0] if k.startswith(('Unique','Prec')) else x[1]
        if n not in R: miss[k].append(n)
print({k:(len(v),v[:6]) for k,v in miss.items()})
print(collections.Counter((i.get('craftable')or{}).get('category') for i in en).most_common(90))
s=[json.loads(x) for x in open('raw/fr_stats.ndjson')]
print(len(s));[print(x) for x in s if x['ref'] in('# to maximum Energy Shield','#% increased Energy Shield','# to Level of all Minion Skills','#% to Fire Resistance','#% increased maximum Energy Shield')]
print(collections.Counter(k for x in s for k in (x.get('trade')or{}).get('ids',{})))
print(collections.Counter(k for x in s for m in x['matchers'] for k in m), collections.Counter(k for x in s for k in x))
