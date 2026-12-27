import json,sys,zlib,base64,glob,os
f=sys.argv[1] if len(sys.argv)>1 else max(glob.glob('/tmp/claude-tool-results/*/*javascript_tool*'),key=os.path.getmtime)
t=open(f).read();a=json.loads(t);t=a[0]['text'] if isinstance(a,list) else a;t=t[t.index('{'):t.rindex('}')+1]
try: d=json.loads(t)
except ValueError: d=json.loads(json.loads('"'+t+'"'))
n={k:len(v) for k,v in d['o'].items()};s=sum(n.values())
assert s>1200 and not d['bad'] and d['rates']['exalted']>0 and d['rates']['chaos']>0,(s,d['bad'],d['rates'])
z=base64.b64encode(zlib.compress(json.dumps(d,ensure_ascii=False,separators=(',',':')).encode(),9)).decode()
json.dump({'at':d['at'],'n':s,'z':z},open('prices.json','w'));print(s,d['at'],d['rates'],len(z))
