import colorsys
from themes import P,lum,cr
HUE={'classic':0,'abyss':82,'frost':166,'void':212,'blood':27,'gold':96,'ember':78}
SH='bg rock field line glow mid mid2 edge haze deep well panel bar foot row tip halo e1 e2 e3 pale dim'.split()
def hsl(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in(0,2,4)];return colorsys.rgb_to_hls(r,g,b)
def hx(h,l,s):return ''.join('%02x'%round(255*max(0,min(1,v))) for v in colorsys.hls_to_rgb(h%1,l,s))
def shift(c,d):
    h,l,s=hsl(c);s=min(s,.72);t=lum(c);lo,hi=0,1
    for _ in range(24):
        m=(lo+hi)/2
        if lum(hx(h+d,m,s))<t:lo=m
        else:hi=m
    return hx(h+d,hi,s)
B={}
for k,p in P.items():
    d=HUE[k]/360-hsl(p['glow'])[0];B[k]={c:shift(p[c],d) for c in SH}
if __name__=='__main__':
    for k,q in B.items():
        p={**P[k],**q};pr=[(a,b) for a in('ink','dim','glow','bone','warn','bad','b2') for b in('bg','rock','field')]+[('deep','glow'),('pale','mid'),('pale','mid2'),('onbone','bone'),('title','haze'),('dim','panel'),('ink','tip'),('glow','tip'),('dim','mid')]
        print(k,q['glow'],q['mid'],q['bg'],[(a,b,round(cr(p[a],p[b]),2)) for a,b in pr if cr(p[a],p[b])<4.5],round(cr(p['edge'],p['rock']),2))
