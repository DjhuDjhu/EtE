import cv2,numpy as np
from PIL import Image
exec(open('/home/claude/eggzy/nav.py').read().split("out={}")[0].split("with P() as p:")[0]);a1=cv2.imread('/home/claude/eggzy/n1.png',0).astype('float32')/235
h=np.array(Image.open('/home/claude/intro.webp').convert('L')).astype('float32')[:904]/235;c=np.array(Image.open('/home/claude/eggzy/pskull.webp'))[...,3].astype('float32')/255
def sq(a,th,gain,lo,n=96):
    a=np.clip((np.clip(a,0,1)-lo)/(1-lo),0,1);ys,xs=np.where(a>.35);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];s=max(a.shape);q=np.zeros((s,s),'float32');y,x=(s-a.shape[0])//2,(s-a.shape[1])//2;q[y:y+a.shape[0],x:x+a.shape[1]]=a
    q=cv2.resize(q,(480,480),interpolation=cv2.INTER_AREA)
    if th>1:q=cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(th,th)))
    return np.clip(cv2.resize(q,(n,n),interpolation=cv2.INTER_AREA)*gain,0,1)
if __name__=='__main__':
    rows=[]
    for a in(a1,h,c):
        r=[]
        for th,g,lo in((1,1.3,.1),(1,1.8,.35),(7,1.2,.35),(11,1.1,.5),(15,1.1,.6)):
            q=sq(a,th,g,lo,32);r.append(cv2.resize(q,(192,192),interpolation=cv2.INTER_NEAREST))
        r.append(cv2.resize(np.clip(a,0,1),(192,192),interpolation=cv2.INTER_AREA));rows.append(np.hstack(r))
    cv2.imwrite('/home/claude/eggzy/nt.png',(np.vstack(rows)*220+15).astype('uint8'))
    for n,a,g,lo in(('l',a1,1.9,.3),('h',h,1.25,.22),('p',c,1.8,.3)):
        q=sq(a,1,g,lo);r=np.zeros((96,96,4),'uint8')+255;r[...,3]=q*255;Image.fromarray(r).save(f'/home/claude/eggzy/nav_{n}.webp',quality=60,alpha_quality=85,method=6)
