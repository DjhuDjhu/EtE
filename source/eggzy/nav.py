import cv2,numpy as np,base64,json
from PIL import Image
from playwright.sync_api import sync_playwright as P
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1600,'height':1200});g.goto('http://localhost:8765/index.html#lists');g.wait_for_timeout(500)
    g.evaluate("()=>{const s=arts.querySelector('svg').cloneNode(true);document.body.innerHTML='';document.body.style.cssText='background:#000;margin:0';s.style.cssText='position:fixed;left:250px;top:100px;height:900px;width:auto;rotate:22deg';s.querySelectorAll('circle,ellipse,rect').forEach(e=>{if(/url/.test(e.getAttribute('fill')||e.getAttribute('style')||''))e.remove()});document.body.append(s)}");g.wait_for_timeout(200);g.screenshot(path='/home/claude/eggzy/n1.png')
a1=cv2.imread('/home/claude/eggzy/n1.png',0).astype('float32')/235
h=np.array(Image.open('/home/claude/intro.webp').convert('L')).astype('float32')[:904]/235
c=np.array(Image.open('/home/claude/eggzy/pskull.webp'))[...,3].astype('float32')/255
out={}
for n,a,th in(('l',a1,5),('h',h,1),('p',c,3)):
    a=np.clip(a,0,1);ys,xs=np.where(a>.3);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
    s=max(a.shape);q=np.zeros((s,s),'float32');q[(s-a.shape[0])//2:(s-a.shape[0])//2+a.shape[0],(s-a.shape[1])//2:(s-a.shape[1])//2+a.shape[1]]=a
    q=cv2.resize(q,(360,360),interpolation=cv2.INTER_AREA);q=cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(th*2+1,)*2)) if th>1 else q
    q=cv2.resize(q,(96,96),interpolation=cv2.INTER_AREA);q=np.clip(q*1.35,0,1)
    r=np.zeros((96,96,4),'uint8')+255;r[...,3]=q*255;f=f'/home/claude/eggzy/nav_{n}.webp';Image.fromarray(r).save(f,quality=60,alpha_quality=85,method=6);out[n]=base64.b64encode(open(f,'rb').read()).decode();print(n,len(out[n]))
