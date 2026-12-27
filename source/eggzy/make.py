import cv2,numpy as np,sys
sys.path.insert(0,'/home/claude');from themes import P
rng=np.random.default_rng(7);S=3
im=cv2.imread('src.png',0);H,W=im.shape
n,l,st,c=cv2.connectedComponentsWithStats((im>=130).astype('uint8'),connectivity=4)
LT=[7,9,10,13,20,35,43];pts=np.array([c[i] for i in LT])
A=np.c_[2*pts,np.ones(len(pts))];x=np.linalg.lstsq(A,(pts**2).sum(1),rcond=None)[0];cx,cy=x[:2];R=np.sqrt(x[2]+cx*cx+cy*cy)
print('circle',cx,cy,R)
m=np.zeros((H,W),'uint8')
for i in LT: m[l==i]=255
m=cv2.dilate(m,np.ones((5,5),'uint8'));clean=im.copy();clean[m>0]=22
up=cv2.resize(clean,(W*S,H*S),interpolation=cv2.INTER_CUBIC);up=cv2.GaussianBlur(up,(0,0),1.6)
white=np.clip((up.astype('float32')-95)/80,0,1) # 1 paper or bone, 0 ink
n,l,st,c=cv2.connectedComponentsWithStats((up>=135).astype('uint8'),connectivity=4)
big=[i for i in range(1,n) if st[i,4]>9000 and (st[i,0]==0 or st[i,1]==0)]
pm=np.isin(l,big).astype('uint8')
wood=np.zeros((H*S,W*S),'uint8');cv2.fillPoly(wood,[np.array([(172,424),(215,424),(207,470),(200,515),(193,556),(150,556),(153,520),(163,475)])*S],1);pm=pm*(1-wood)
paper=cv2.GaussianBlur(cv2.dilate(pm,np.ones((3,3),'uint8')).astype('float32'),(0,0),1.1)*white
bone=np.clip(white-paper,0,1);ink=np.clip(1-white,0,1)
# scribbles outside the drawing are removed: keep ink pieces that are big, plus the drops
k,kl,ks,kc=cv2.connectedComponentsWithStats((up<135).astype('uint8'),connectivity=8)
fig=np.zeros((H*S,W*S),'float32');drops=np.zeros_like(fig)
main=1+np.argmax(ks[1:,4])
for i in range(1,k):
    a=ks[i,4]
    x0,y0=kc[i]/S;inn=(268<x0<375 and 168<y0<340) or wood[int(kc[i][1]),int(kc[i][0])]
    if a>20000 or (inn and a>60): fig[kl==i]=1
    elif not inn and a>350 and ks[i,3]>18*S*.6 and ks[i,3]>ks[i,2]*1.2 and pm[max(0,ks[i,1]-6),min(W*S-1,int(kc[i][0]))]: drops[kl==i]=1
drops=cv2.GaussianBlur(drops,(0,0),1.2)
body=cv2.morphologyEx(fig.astype('uint8'),cv2.MORPH_CLOSE,np.ones((3,3),'uint8'))
sil=((fig>0)|((bone>.4))).astype('uint8');sil=cv2.morphologyEx(sil,cv2.MORPH_CLOSE,np.ones((9,9),'uint8'))
q,ql,qs,_=cv2.connectedComponentsWithStats(sil);sil=(ql==1+np.argmax(qs[1:,4])).astype('uint8')
bone*=cv2.dilate(sil,np.ones((3,3),'uint8'))
# hand made letters, drawn on the blade
G={'E':[[(.92,.02),(.1,.0),(.06,.5),(.1,1.),(.95,.97)],[(.08,.49),(.74,.47)]],
'G':[[(.92,.2),(.7,.03),(.36,.02),(.08,.3),(.06,.68),(.32,.98),(.7,.97),(.94,.76),(.94,.54)],[(.58,.55),(1.02,.53)]],
'Z':[[(.06,.04),(.95,.0),(.5,.5),(.04,.98),(.98,.96)]],'Y':[[(.02,.0),(.5,.5)],[(.98,.02),(.5,.5),(.46,1.02)]]}
smooth=cv2.morphologyEx(cv2.medianBlur(clean,9),cv2.MORPH_OPEN,np.ones((9,9),'uint8'))
def band(a):
    f=lambda r:(smooth[int(np.clip(cy+r*np.sin(a),0,H-1)),int(np.clip(cx+r*np.cos(a),0,W-1))]<120) if (0<=cx+r*np.cos(a)<W and 0<=cy+r*np.sin(a)<H) else False
    r=R
    lo=R;hi=R
    while f(lo-1) and lo>R-90: lo-=1
    while f(hi+1) and hi<R+90: hi+=1
    return lo,hi
def letters(w=6.4,a0=-133.,a1=-33.):
    L=np.zeros((H*S,W*S),'float32');r=np.random.default_rng(3);T='EGGZY';AN=np.radians(np.linspace(a0,a1,5))
    for i,ch in enumerate(T):
        a=AN[i];B=[band(a+d) for d in(-.07,-.035,0,.035,.07)];lo=max(b[0] for b in B);hi=min(b[1] for b in B);th=hi-lo;rr=(lo+hi)/2;h=min(th*.72,49);wd=h*.8
        ox,oy=cx+rr*np.cos(a),cy+rr*np.sin(a);t=a+np.pi/2+r.uniform(-.05,.05)
        for s_ in G[ch]:
            P_=np.array(s_,'float32');P_=P_+r.normal(0,.014,P_.shape)
            q=[]
            for u,v in zip(P_[:-1],P_[1:]): q+=[u+(v-u)*f for f in np.linspace(0,1,7)[:-1]]
            q=np.array(q+[P_[-1]])
            if ch=='G' and len(s_)>3: q=np.array([np.average(q[max(0,j-3):j+4],axis=0) for j in range(len(q))])
            q=(q-.5)*[wd,h];X=ox+q[:,0]*np.cos(t)-q[:,1]*np.sin(t);Y=oy+q[:,0]*np.sin(t)+q[:,1]*np.cos(t)
            for j in range(len(X)-1):
                ww=(w*h/50+r.uniform(-1,1))*S;cv2.line(L,(int(X[j]*S*16),int(Y[j]*S*16)),(int(X[j+1]*S*16),int(Y[j+1]*S*16)),1.,int(ww),cv2.LINE_AA,4)
        print(ch,round(th),round(rr))
    g=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,L.shape).astype('float32'),(0,0),2.2);g/=g.std()
    return cv2.GaussianBlur(L,(0,0),1.)*np.clip(1.35-.625*(g>1.7),0,1)
import gl
def letters(A=(-131,-107,-84,-61,-34),K=(1.12,1.16,1.03,1.03,1.3),T=(-7,4,-4,-13,-9),O=(1,-3,3,0,0)):
    L=np.zeros((H*S,W*S),'float32')
    for g,a,k,t,o in zip(gl.word(),A,K,T,O):
        a=np.radians(a);B=[band(a+d) for d in(-.05,0,.05)];rr=(max(b[0] for b in B)+min(b[1] for b in B))/2+o;f=k*S/gl.K
        M=cv2.getRotationMatrix2D((400,400),-(np.degrees(a)+90+t),f);M[:,2]+=[(cx+rr*np.cos(a))*S-400,(cy+rr*np.sin(a))*S-400]
        L=np.maximum(L,cv2.warpAffine(g,M,(W*S,H*S),flags=cv2.INTER_AREA))
    return np.clip(L*1.05,0,1)
let=letters()
EY=[(290,231),(346,234)]
def eye(r1):
    o=np.zeros((H*S,W*S),'float32')
    for ex,ey in EY: o=np.maximum(o,np.exp(-((X-ex*S)**2+(Y-ey*S)**2)/(2*(r1*S)**2)))
    return o
def sketch(mask,passes=4,amp=2.0,w=2.,seed=1,al=.5):
    r=np.random.default_rng(seed);o=np.zeros((H*S,W*S),'float32')
    cs,_=cv2.findContours(mask.astype('uint8'),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
    for ct in cs:
        ct=ct[:,0].astype('float32');N=len(ct)
        if N<140: continue
        for p in range(passes):
            i=0
            while i<N:
                ln=int(r.integers(90,420));seg=ct[np.arange(i,i+ln)%N]
                seg=cv2.GaussianBlur(seg.reshape(-1,1,2),(1,31),7).reshape(-1,2) if ln>40 else seg
                off=r.normal(0,amp*S*.5,2);dr=r.normal(0,amp*S*.4,2);tt=np.linspace(0,1,ln)[:,None];seg=seg+off+dr*tt
                t=np.zeros_like(o);cv2.polylines(t[...],[np.round(seg*16).astype('int32')],False,float(al*r.uniform(.5,1.2)),int(max(1,w*S*r.uniform(.25,.75))),cv2.LINE_AA,4)
                o=1-(1-o)*(1-np.clip(t,0,1));i+=int(ln*r.uniform(.75,1.2))
    return o
def hatch(mask,ang,gap,al,seed,ln=(60,190),w=1.):
    r=np.random.default_rng(seed);t=np.zeros((H*S,W*S),'float32');d=np.array([np.cos(ang),np.sin(ang)]);nrm=np.array([-d[1],d[0]]);C=np.array([W*S/2,H*S/2]);D=H*S
    for k in np.arange(-D,D,gap*S):
        u=-D
        while u<D:
            L_=r.uniform(*ln)*S*.5;p=C+nrm*(k+r.normal(0,gap*S*.3))+d*u;q=p+d*L_+nrm*r.normal(0,5)
            cv2.line(t,tuple(int(z) for z in p),tuple(int(z) for z in q),float(al*r.uniform(.25,1)),int(max(1,w*S*r.uniform(.3,.9))),cv2.LINE_AA);u+=L_+r.uniform(10,120)*S*.5
    return t*mask
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(4,2,0)],'float32')
def over(b,a,col): a=np.clip(a,0,1)[...,None];return b*(1-a)+col*a
def add(b,a,col): return np.clip(b+np.clip(a,0,1.5)[...,None]*col,0,255)
sil_f=cv2.GaussianBlur(sil.astype('float32'),(0,0),1.3)
inside=cv2.erode(sil,np.ones((7,7),'uint8'))
dist=cv2.distanceTransform(sil,cv2.DIST_L2,5)
edge=sketch(sil,4,1.9,2.1,1,.62)
Y,X=np.mgrid[0:H*S,0:W*S].astype('float32')
blade=(np.hypot(X/S-cx,Y/S-cy)>R-46)&(Y<X*0-0+H*S*.8)&(inside>0)&~((X/S<128)&(Y/S>95))
blade=blade&(np.hypot(X/S-cx,Y/S-cy)<R+70)&((Y/S<215)|(X/S>470))
cloak=(inside>0)&~blade&(Y/S>150)
inkf=np.clip(ink,0,1)
PD=34
pd=lambda a:np.pad(a,PD*S)
sil,sil_f,bone,drops,let,edge,inkf,dist,blade,cloak=map(pd,(sil,sil_f,bone,drops,let,edge,inkf,dist,blade,cloak));H+=2*PD;W+=2*PD
Y,X=np.mgrid[0:H*S,0:W*S].astype('float32');X-=PD*S;Y-=PD*S
def base(p,fld='rock'): return np.ones((H*S,W*S,3),'float32')*hexc(p[fld])
def V1(p,fill=.0):  # chalk sketch
    b=base(p);B=hexc(p['title']);g=hexc(p['e2']);g1=hexc(p['e1'])
    b=over(b,sil_f*inkf*.75,hexc(p['well']))
    b=over(b,hatch(cloak*inkf,1.05,7,.34,4)+hatch(cloak*inkf*(dist<34*S),-.5,8,.3,5),B)
    b=over(b,hatch(blade*inkf*(1-np.clip(cv2.dilate(let,np.ones((13,13)))*1.2,0,1)),-.75,5,.42,6),B)
    b=over(b,edge*(1-bone),B);b=over(b,bone*.93,B)
    b=over(b,drops*.95,hexc(p['glow']))
    b=add(b,cv2.GaussianBlur(let,(0,0),16)*.8,g*.55);b=over(b,let,g1)
    b=add(b,eye(15)*.75,g*.8);b=over(b,eye(4.2)*1.3,g1);return b
def V2(p):  # moon
    b=base(p);g=hexc(p['e2']);rr=np.hypot(X/S-278,Y/S-292)
    disc=np.clip((283-rr)*1.2,0,1);b=add(b,np.exp(-np.clip(rr-270,0,None)**2/2/26**2)*.5,hexc(p['halo'])*.8)
    lum=np.clip(1.05-np.hypot(X/S-330,Y/S-210)/430,0,1)[...,None]
    mo=hexc(p['mid2'])*(1-lum)+hexc(p['e2'])*.92*lum
    nz=cv2.GaussianBlur(np.random.default_rng(5).normal(0,1,(H*S,W*S)).astype('float32'),(0,0),22);nz/=nz.std();mo=mo*(1+.035*nz[...,None])
    a=disc[...,None];b=b*(1-a)+mo*a
    b=over(b,sil_f*np.clip(inkf+0,0,1),hexc(p['deep'])*.55);b=over(b,drops,hexc(p['deep'])*.6)
    b=over(b,bone*.97,hexc(p['title']));b=over(b,let,hexc(p['title']))
    b=add(b,eye(12)*.6,g);b=over(b,eye(3.6)*1.2,hexc(p['e1']));return b
def V3(p):  # ghost: soft light around, solid cloak
    b=base(p);g=hexc(p['e2']);out=1-sil_f
    b=add(b,cv2.GaussianBlur(sil_f,(0,0),30)*out*.75,hexc(p['halo'])*.75)
    b=over(b,sil_f*inkf,hexc(p['bg'])*.9);rim=np.clip(cv2.GaussianBlur(1-sil_f,(0,0),7)*1.5,0,1)*sil_f*inkf
    b=over(b,rim*.6,hexc(p['e3']));b=over(b,sketch(sil,2,.8,1.7,3,.8)*(1-bone),hexc(p['glow']))
    b=over(b,bone*.96,hexc(p['title']));b=over(b,drops,hexc(p['glow']))
    b=add(b,cv2.GaussianBlur(let,(0,0),14)*.95,g*.75);b=over(b,let,hexc(p['e1']))
    b=add(b,eye(17)*.95,g);b=over(b,eye(5)*1.3,hexc(p['e1']));return b
def V4(p):  # bone patch, closest to the drawing
    b=base(p);rr=np.hypot(X/S-278,Y/S-292)+cv2.GaussianBlur(np.random.default_rng(9).normal(0,1,(H*S,W*S)).astype('float32'),(0,0),10)*30
    a=np.clip((286-rr)*.9,0,1);col=hexc(p['bone']);nz=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H*S,W*S)).astype('float32'),(0,0),3);nz/=nz.std()
    pap=col*(1+.03*nz[...,None]);b=b*(1-a[...,None])+pap*a[...,None]
    dk=hexc(p['deep'])*.7;b=over(b,np.maximum(sil_f*inkf,drops),dk);b=over(b,bone,hexc(p['title']));b=over(b,let,hexc(p['title']))
    return b
def V5(p): # only the head, for small places
    b=V3(p);return b[int(30*S):int(345*S),int(175*S):int(490*S)]
def layers():
    rr=np.hypot(X/S-278,Y/S-292)+cv2.GaussianBlur(np.random.default_rng(9).normal(0,1,(H*S,W*S)).astype('float32'),(0,0),10)*30
    a=np.clip((286-rr)*.9,0,1);nz=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H*S,W*S)).astype('float32'),(0,0),3);nz/=nz.std()
    return a*np.clip(.965+.035*nz,0,1),np.clip(np.maximum(sil_f*inkf,drops),0,1),np.clip(np.maximum(bone,let),0,1)
if __name__=='__main__':
    from PIL import Image
    cv2.imwrite('eggzy-picture.png',cv2.resize(V4(P['abyss']),None,fx=1/1.7,fy=1/1.7,interpolation=cv2.INTER_AREA).astype('uint8'))
    pad=(H-W)*S//2;import os
    for n_,m_ in zip('123',layers()):
        m_=np.pad(m_,((0,0),(pad,pad)));m_=cv2.resize(m_,(860,860),interpolation=cv2.INTER_AREA);r_=np.zeros((860,860,4),'uint8')+255;r_[...,3]=np.clip(m_*255,0,255)
        Image.fromarray(r_).save(f'eg{n_}.webp',quality=70,alpha_quality=62 if n_=='1' else 78,method=6);print(n_,os.path.getsize(f'eg{n_}.webp'))
