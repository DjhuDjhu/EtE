// potential DPS on one target, gem level 20, no gear: damage per second by kind (a attack, s spell, b and r the same but waiting for a cooldown) and type (p f c l, h chaos)
const DP=new Map(@@DP@@.split('\n').map(l=>{const [n,q,p]=l.split('|');return[n,{q:+q,p:(p||'').split(' ').filter(Boolean).map(z=>[z[0],z[1],+z.slice(2)])}]}));
const raw=x=>x.fl.includes('m')?0:(DP.get(x.bk||x.n)?.p||[]).reduce((q,z)=>q+z[2],0);
// damage after a set of gems; the gem numbers are the ones written on the gems
const withG=(x,G,mus)=>{const h=g=>G.includes(g),me=x.t==='Melee'?1:x.t==='Hybrid'?.5:0,ex=.3*h('Brutality II')+.2*h('Chaos Attunement')+.25*(h('Fire Attunement')+h('Cold Attunement')+h('Lightning Attunement'));let q=0;
 (DP.get(x.bk||x.n)?.p||[]).forEach(([k,t,v])=>{let m=(h('Feeding Frenzy II')?1.35:1)*(h('Muster')?mus:1)*(h('Minion Mastery')?1.15:1);
  if(k==='a'||k==='b')m*=(k==='a'&&h('Rapid Attacks II')?1.2:1)*(h('Rage III')?1+.25*me:1)*(h('Heavy Swing')?(1+(t==='p'?.35*me:0))*(k==='a'?1-.1*me:1):1);else m*=(h('Controlled Destruction')?1.3:1)*(k==='s'&&h('Rapid Casting II')?1.2:1);
  if(t==='p'&&h('Heft'))m*=1.17;let o=1;if('fcl'.includes(t)){if(h('Brutality II'))o*=.5;[['Fire Attunement','f'],['Cold Attunement','c'],['Lightning Attunement','l']].forEach(([g,e])=>{if(h(g)&&t!==e)o*=.5})}
  q+=v*m*(o+ex)});return q};
const dpsC=new Map();
const topG=x=>{let r=dpsC.get(x.bk||x.n);if(r)return r;const p=DP.get(x.bk||x.n)?.p||[],a=p.some(z=>'ab'.includes(z[0])),s=p.some(z=>'sr'.includes(z[0])),T=new Set(p.map(z=>z[1])),C=['Feeding Frenzy II','Brutality II','Chaos Attunement'];
 if(x.be)C.push('Minion Mastery');else if(!x.mn||x.rl.includes('u'))C.push('Muster');if(T.has('p'))C.push('Heft');if(T.has('f'))C.push('Fire Attunement');if(T.has('c'))C.push('Cold Attunement');if(T.has('l'))C.push('Lightning Attunement');
 if(a){C.push('Rapid Attacks II');if(x.t==='Melee'||x.t==='Hybrid')C.push('Rage III','Heavy Swing')}if(s)C.push('Controlled Destruction','Rapid Casting II');
 if(OV[x.n]){for(let i=C.length;i--;)if(nog(x,C[i]))C.splice(i,1);if(OV[x.n]==='sp'&&!s)C.push('Controlled Destruction','Rapid Casting II');for(const g of['Minion Mastery','Heft'])if(C.length<5&&!C.includes(g)&&!nog(x,g))C.push(g)}
 let b=-1,B=[];const go=(i,G)=>{if(G.length===5||i===C.length){const v=withG(x,G,1.28);if(v>b+1e-6){b=v;B=G}return}if(G.length+C.length-i>5||G.length+C.length-i<=C.length)go(i+1,G);go(i+1,[...G,C[i]])};go(0,[]);
 // strongest gem first: the one you lose most without
 B=B.map(g=>[g,b-withG(x,B.filter(z=>z!==g),1.28)]).sort((m,n)=>n[1]-m[1]).map(z=>z[0]);r={g:B,v:raw(x)?b:0,q:DP.get(x.bk||x.n)?.q??0};dpsC.set(x.bk||x.n,r);return r};
const rd=v=>v>=1000?Math.round(v/10)*10:v>=100?Math.round(v/5)*5:Math.round(v),nf=v=>rd(v).toLocaleString('en-US');
const nq=x=>(topG(x).q?'':'~')+nf(topG(x).v);
const armyDps=L=>{const T=new Set(L.map(z=>look(z[0])).filter(x=>!x.mn||has(x,'u')).map(x=>x.mn?x.n:'spectre')).size;return L.reduce((q,[n,k])=>{const x=look(n);return n==='Raging Spirits'||!raw(x)?q:q+withG(x,topG(x).g,1+.07*T)*k*(n==='Wolf Pack'?6:1)},0)};
const dpsHow=x=>topG(x).q===2?"Worked out from this monster's own skills in the game files.":topG(x).q===1?'Worked out from its normal attack. Its special moves are not counted, so it can do more.':'The ~ means rough: this monster has no attack data, so a normal attack speed is used.';
// a cheap death for some players, but still a monster that can fight
ALL.forEach(x=>{x.fl=x.fl.replace('m','M')});
ALL.forEach(x=>{const t=topG(x);x.x=t.v;x.y=t.v/x.c});
// the grade: only the numbers of the game, never how many people play it
{const cl=v=>Math.max(0,Math.min(1,v));ALL.forEach(x=>{const [,l,sp,re]=x.q,D=x.d/100,hit=x.t==='Caster'||x.fl.includes('s')?1:.5+.5*(D/(D+.35))/.85,W=[[cl(Math.log(Math.max(x.y*hit,1)/5.5)/Math.log(38/5.5)),46],[cl((l??5)/10),12],[sp==null?null:cl(sp/10),18],[cl((re??3)/8),16],[cl((x.d-60)/140),8]].filter(z=>z[0]!=null);
 let s=9+93*W.reduce((q,z)=>q+z[0]*z[1],0)/W.reduce((q,z)=>q+z[1],0);if(!topG(x).q)s=50+(s-50)*.85;if(x.fl.includes('w'))s-=12;if(x.k==='b')s-=20;if(x.fl.includes('x'))s-=12;if(!x.loc)s=Math.min(s,25);x.p=Math.max(3,Math.min(98,Math.round(s)))})}
const sure=x=>['Its damage is a rough guess, so it can be better or worse.','Only its normal attack is counted, so it can be better than this.',''][topG(x).q];
