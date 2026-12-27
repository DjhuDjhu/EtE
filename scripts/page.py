# Makes app/index.html and app/helper.txt from the page built by mklist.py
import base64,glob,json,re,subprocess,sys
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude'
h=open(R+'/spectres/index.html').read()
f=[x for x in glob.glob('node_modules/@fontsource/grenze-gotisch/files/*latin-700-normal.woff2') if 'ext' not in x][0]
F="<style>@font-face{font-family:'Grenze Gotisch';font-weight:700;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}</style>"%base64.b64encode(open(f,'rb').read()).decode()
h,n=re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>',lambda m:F,h);assert n==1
h=re.sub(r'<link rel="preconnect"[^>]*>','',h)
h,n=re.subn(r'<script type="application/json" id="claude-artifacts-manifest">.*?</script>','',h);assert n==1
h=re.sub(r'<meta name="claude:search"[^>]*>','',h)
h=re.sub(r"TASK='trig_\w+'","TASK=''",h)
open('app/index.html','w').write(h)
s=open(R+'/parts/price.js').read();i=s.index('const PS=')+9;j=s.index(".join(';');",i)+10
t=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify('+s[i:j]+'))']).decode());assert 'Path of Exile 2' in t
R_='^(Claude . )?(Path of Spectres|Eggzy the Exiled|EggzyTest)( \\(Artifact\\))?$'.replace('\\\\','\\');assert t.count(R_)==1,t[1500:2200];t=t.replace(R_,'^Eggzy the Exiled$')
open('app/helper.txt','w').write(t);print(len(h),len(t))
