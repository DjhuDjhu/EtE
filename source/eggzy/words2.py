import json,re
src=open('word.py').read();exec(src[:src.index("SEQ=[")])
R=glyph(13);M_=glyph(7)
def curve(g,pts,w,seed):
    for k,(a,b) in enumerate(zip(pts[:-1],pts[1:])): g=rough(g,a,b,w-1.5*(k%2),seed+k)
    return g
S_=curve(Z0(),[(272,112),(222,90),(156,98),(126,136),(150,178),(212,204),(262,232),(268,276),(226,308),(164,310),(122,288)],16,40)
P_=curve(rough(Z0(),(134,96),(142,312),18,60),[(130,100),(206,92),(262,116),(266,160),(222,196),(142,206)],15,61)
A_=lambda g,k:aff(g,*[(1,1,0,0),(.94,.98,.05,-3),(1.04,.94,-.04,4),(.92,1.03,.03,2)][k%4])
GL={'E':E,'G':G1,'Z':Z,'Y':aff(Y,1.2,1.2),'T':T,'H':H,'X':X,'I':I,'L':L,'D':D,'R':R,'S':S_,'P':P_,'C':aff(glyph(35),1.12,1.12),'O':O,'B':curve(P_,[(142,204),(220,204),(272,232),(272,280),(226,310),(140,314)],15,80),'A':rough(rough(rough(Z0(),(196,92),(120,312),17,90),(200,92),(284,308),16,91),(148,232),(258,226),13,92)}
GL['F']=rough(rough(rough(Z0(),(134,96),(142,312),18,95),(128,100),(268,92),16,96),(140,204),(238,197),14,97)
def svg(txt,seed=4,cap=False):
    r=np.random.default_rng(seed);out=[];x=0;cnt={}
    for ch in txt:
        if ch==' ': x+=100;continue
        g=A_(GL[ch],cnt.get(ch,0));first=cap and not out
        if first: g=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
        cnt[ch]=cnt.get(ch,0)+1
        cs,_=cv2.findContours((g>.5).astype('uint8'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cs=[c for c in cs if cv2.contourArea(c)>250];a=np.vstack(cs)[:,0];x0,x1=a[:,0].min(),a[:,0].max();my=(a[:,1].min()+a[:,1].max())/2;dy=r.uniform(-10,10);d='';f=.58 if first else .5;yc=247-(a[:,1].max()-my)*f if first else 132+dy*.5
        for c in cs:
            q=cv2.approxPolyDP(c,1.9,True)[:,0].astype(float)
            if len(q)>3: q=(q-[x0,my])*f+[x,yc];d+='M'+'L'.join(f'{u:.0f} {v:.0f}' for u,v in q)+'Z'
        out.append(d);x+=(x1-x0)*f+36
    return f'<svg class="hw" preserveAspectRatio="xMinYMid meet" viewBox="-6 {-32 if cap else 0} {int(x)-14} {296 if cap else 264}" role="img" aria-label="{txt.title()}" fill="currentColor" fill-rule="evenodd">'+''.join(f'<path d="{d}"/>' for d in out)+'</svg>'
if __name__=='__main__':
    json.dump({w:svg(w,cap=w in('LISTS','HELPER','PRICES','CRAFT')) for w in('EGGZY THE EXILED','EGGZY','THE EXILED','LISTS','HELPER','PRICES','CRAFT','SPECTRES','BEASTS')},open('words.json','w'))
