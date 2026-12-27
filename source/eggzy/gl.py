import cv2,numpy as np
im=cv2.imread('src.png',0);n,l,st,c=cv2.connectedComponentsWithStats((im>=130).astype('uint8'),connectivity=4)
cx,cy=297.1,256.3;K=8
def glyph(i,extra=0):
    m=cv2.dilate((l==i).astype('uint8'),np.ones((5,5),'uint8'));g=np.where(m>0,np.clip((im.astype('float32')-60)/130,0,1),0).astype('float32')
    x,y=st[i][0]+st[i][2]/2,st[i][1]+st[i][3]/2;t=np.degrees(np.arctan2(y-cy,x-cx))+90+extra
    M=cv2.getRotationMatrix2D((x,y),t,K);M[:,2]+=[400-x,400-y];return cv2.warpAffine(g,M,(800,800),flags=cv2.INTER_CUBIC)
if __name__=='__main__':
    o=np.hstack([glyph(9),glyph(35),glyph(10),glyph(20,90),glyph(43)]);o=cv2.resize(o,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    for k in range(0,2000,50): cv2.line(o,(k,0),(k,400),.25 if k%400 else .8,1)
    for k in range(0,400,50): cv2.line(o,(0,k),(2000,k),.25,1)
    cv2.imwrite('gl.png',np.clip(o*255,0,255))
def rough(g,p,q,w,seed):
    r=np.random.default_rng(seed);p,q=np.array(p,float)*2,np.array(q,float)*2;d=q-p;L=np.hypot(*d);d/=L;nn=np.array([-d[1],d[0]]);N=14;a=[];b=[]
    for i in range(N+1):
        c0=p+d*L*i/N+nn*r.normal(0,1.6);a.append(c0+nn*(w+r.normal(0,2.)));b.append(c0-nn*(w+r.normal(0,2.)))
    t=np.zeros_like(g);cv2.fillPoly(t,[np.round(np.array(a+b[::-1])).astype(int)],1.);return np.maximum(g,cv2.GaussianBlur(t,(0,0),4))
def word():
    E=glyph(9);Y=glyph(43);Z=glyph(20,97);Z=cv2.warpAffine(Z,np.array([[.74,0,104],[0,1.08,-32]],'float32'),(800,800),flags=cv2.INTER_AREA)
    G1=rough(rough(glyph(35),(236,288),(231,214),13,1),(243,214),(170,221),11,2)
    G2=glyph(10);cut=np.zeros_like(G2);cv2.fillPoly(cut,[np.array([(262,96),(330,96),(330,205),(262,205)])*2],1.);G2=G2*(1-cv2.GaussianBlur(cut,(0,0),2))
    G2=rough(G2,(302,203),(196,214),12,5)
    return E,G1,G2,Z,Y
