import cv2,numpy as np,json
from gl import glyph,rough,word
Z0=lambda:np.zeros((800,800),'float32')
def aff(g,sx=1,sy=1,sh=0,rot=0):
    M=cv2.getRotationMatrix2D((400,400),rot,1);A=np.array([[sx,sh,400-sx*400-sh*400],[0,sy,400-sy*400],[0,0,1]]);M=(np.vstack([M,[0,0,1]])@A)[:2];return cv2.warpAffine(g,M.astype('float32'),(800,800),flags=cv2.INTER_CUBIC)
def wipe(g,poly):
    c=Z0();cv2.fillPoly(c,[np.array(poly)*2],1.);return g*(1-cv2.GaussianBlur(c,(0,0),2))
E,G1,G2,Z,Y=word();O=glyph(10)
L=wipe(E,[(108,60),(320,60),(320,285),(135,285),(118,200)]) # E without its upper bars
L=wipe(L,[(60,60),(320,60),(320,92),(60,92)])
T=rough(rough(Z0(),(106,106),(290,98),17,11),(204,104),(196,310),18,12)
H=rough(rough(rough(Z0(),(120,94),(130,312),18,13),(266,100),(260,308),16,14),(124,212),(268,199),14,15)
X=rough(rough(Z0(),(120,98),(278,308),17,16),(272,94),(114,304),15,17)
I=rough(Z0(),(204,96),(197,310),19,18)
D=wipe(O,[(60,60),(196,60),(186,205),(196,330),(60,330)]);D=rough(rough(rough(D,(130,94),(138,312),18,19),(128,100),(212,92),15,20),(134,306),(214,300),15,21)
E2=aff(E,.94,.98,.05,-3);E3=aff(E,1.04,.93,-.04,4);E4=aff(E,.9,1.04,.02,-1)
SEQ=[('E',E),('G',G1),('G',aff(G2,.95,.95)),('Z',Z),('Y',aff(Y,1.2,1.2)),None,('T',T),('H',H),('E',E2),None,('E',E3),('X',X),('I',I),('L',L),('E',E4),('D',D)]
r=np.random.default_rng(4);out=[];x=0
for s in SEQ:
    if s is None: x+=95;continue
    n,g=s;cs,_=cv2.findContours((g>.5).astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cs=[c for c in cs if cv2.contourArea(c)>250];a=np.vstack(cs)[:,0];x0,x1=a[:,0].min(),a[:,0].max();my=(a[:,1].min()+a[:,1].max())/2;dy=r.uniform(-13,13);d=''
    for c in cs:
        q=cv2.approxPolyDP(c,1.7,True)[:,0].astype(float)
        if len(q)<4: continue
        q=(q-[x0,my])*.5+[x,140+dy*.5];d+='M'+'L'.join(f'{u:.0f} {v:.0f}' for u,v in q)+'Z'
    out.append(d);x+=(x1-x0)*.5+34+r.uniform(-4,5)
W=int(x)
svg=f'<svg viewBox="-6 0 {W-20} 280" role="img" aria-label="Eggzy the Exiled" fill="currentColor" fill-rule="evenodd">'+''.join(f'<path style="--i:{i}" d="{d}"/>' for i,d in enumerate(out))+'</svg>'
open('word.svg','w').write(svg);print(W,len(svg),len(out))
open('word.html','w').write(f'<body style="background:#0d1917;color:#f4f1de;margin:30px;width:1500px">{svg}')
