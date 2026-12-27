import cv2,numpy as np
from PIL import Image
im=cv2.imread('/mnt/user-data/uploads/ad3bbdcd-image.png',0).astype('float32');im=np.pad(im,24,constant_values=255)
K=8;u=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC);bl=cv2.GaussianBlur(u,(0,0),9);u=np.clip(cv2.GaussianBlur(u,(0,0),2.0)*1.9-bl*.9,0,255)
a=np.clip((205-u)/165,0,1);a=a*a*(3-2*a)
g=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,a.shape).astype('float32'),(0,0),2.4);g/=g.std();a=np.clip(a*(1-.10*np.clip(g,0,2)),0,1)
h,w=a.shape;M=cv2.getRotationMatrix2D((w/2,h/2),29,1);a=cv2.warpAffine(a.astype('float32'),M,(w,h),flags=cv2.INTER_CUBIC);a=np.clip(a,0,1)
ys,xs=np.where(a>.15);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max();a=a[y0-6:y1+6,x0-6:x1+6];H,W=a.shape;f=460/H;a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA);H,W=a.shape
r=np.zeros((H,W,4),'uint8')+255;r[...,3]=np.clip(a*255,0,255);Image.fromarray(r).save('pskull.webp',quality=70,alpha_quality=80,method=6);import os;print(W,H,os.path.getsize('pskull.webp'))
