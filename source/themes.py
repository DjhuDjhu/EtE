K="bg rock field line ink dim glow bone warn bad mid mid2 edge haze deep well panel bar foot row tip title pale halo b2 onbone e1 e2 e3".split()
T={
'classic':('Classic','Black, grey and white',"0a0a0a 141414 1e1e1e 383838 ededed b3b3b3 ffffff d6d6d6 f0c58a ff9b90 444444 555555 858585 2a2a2a 111111 070707 111111 0d0d0d 101010 2a2a2a 262626 ffffff ffffff 6e6e6e a8a8a8 161616 ffffff cfcfcf 5c5c5c"),
'abyss':('Abyss','Green fire and old bone',"060d0c 0d1917 12221f 28443e e6efe6 a3bab0 86f2b5 dccfa8 f2b07c ff9d86 1b4a3a 256350 5d8177 12463a 04211a 04110e 0b1715 081210 0a1513 1a2f2a 17302a f4f1de eafff3 2fae7c 8fb8ff 1d1a0c b4ffd4 4fd994 1c7f5c"),
'frost':('Frostbound','Ice blue, silver and warm amber',"060b12 0e1722 14202e 2a3f55 e6eef6 a3b5c8 7fdcff d3e0f0 f5c078 ff9f97 17466a 205a86 5b7c9c 123d60 03202f 040b13 0b1420 08101a 0a131e 1a2a3a 162a3e f2f6fb e8f7ff 2b8fc9 ffb98a 10161f c4f1ff 58c4f0 1d6a94"),
'void':('Void','Violet, dusty rose and teal',"0b0812 171223 1f192e 3d3357 ede8f5 b5aac9 cda6ff f0c6d8 f5c07a ff9b8f 43307a 543d96 7d6ea3 38236b 1d0b36 0a0612 130e1e 0f0b19 120d1c 2a2140 291f42 f8f0fb f6eeff 7d4fd0 7fe0cf 23121b e6d2ff a873f0 5b2f9e"),
'blood':('Blood rite','Crimson, parchment and steel blue',"100708 1e1012 29171a 53303a f3e8e6 c9afad ff93a0 ecd5ae f7c06f ffb14f 7a2433 962e41 a0707a 5c1723 38060e 0f0506 190c0e 140a0b 180c0e 3a2126 3a1c22 faeee2 fff0f0 c9374d 9cc8ff 241a0a ffc4cb f0596e 8f1f31"),
'gold':('Vaal gold','Gold, jade and dark bronze',"0e0b05 1b160c 262012 4b4024 f3ecdb c3b592 f5cb5c 94dbc0 ffb36b ff9c80 5a4310 705416 8f7d4c 4d390c 2b1e02 0c0903 161107 120e07 151007 332a16 33290f fbf2d8 fff6dc c08f1e a3bcff 06231a ffe9a8 e6b437 8f6810"),
'ember':('Ember and ash','Burnt orange, ash grey and sky blue',"0c0b0b 181615 221f1e 443d3a efebe8 c4bab4 ffad70 d9d0c6 ffd27a ff8f8f 6e3a18 88491f 8a7a70 512a12 301402 0a0808 131110 100e0d 13110f 2e2927 332318 f8f3ee fff3ea d0692a 8ecbf0 1c1713 ffd9b8 f58a42 9c4a18"),
}
P={k:dict(zip(K,v[2].split())) for k,v in T.items()}
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];c=[x/12.92 if x<=.03928 else((x+.055)/1.055)**2.4 for x in c];return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b):
    a,b=sorted((lum(a),lum(b)),reverse=True);return(a+.05)/(b+.05)
if __name__=='__main__':
    stats=dict(dmg='ffa35c',life='ff7d86',speed='ffe07a',reach='7cc4ff',att='d3a2ff',phys='e2cda4',fire='ff8a5c',cold='7fd0ff',light='ffe45e',chaos='e08bff',poison='a5e05c',str='ff7a6b',dex='8fe06a',int='86b4ff')
    for k,p in P.items():
        assert len(p)==len(K),(k,len(p))
        pr=[(a,b) for a in('ink','dim','glow','bone','warn','bad','b2') for b in('bg','rock','field','mid' if a=='ink' else 'rock','haze' if a in('ink','title') else 'bg')]+[('deep','glow'),('pale','mid'),('pale','mid2'),('onbone','bone'),('title','haze'),('dim','panel'),('ink','tip'),('glow','tip'),('dim','mid'),('bone','field')]
        bad=[(a,b,round(cr(p[a],p[b]),2)) for a,b in pr if cr(p[a],p[b])<4.5];e=round(cr(p['edge'],p['rock']),2)
        print(k,'low text:',bad,'| control border',e,'| stats min',min((round(cr(c,p['field']),2),n) for n,c in stats.items()))
