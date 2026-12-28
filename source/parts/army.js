// ==== Army builder ====
// other minions, gem level 20: name, Spirit, damage %, life %, fights as, damage, [speed, reach, attack] out of 10, roles, % of 3,015 spectre builds that use it, what it does
const MIN=[
['Skeletal Warrior',20,80,88,'Melee','physical',[8,1,9],'uf',80.2,'Holds enemies in front and blocks. The first two are free.'],
['Skeletal Cleric',20,0,53,'Utility','',[7,7,5],'uh',84.5,'Heals your minions and revives fallen skeletons.'],
['Skeletal Storm Mage',39,100,53,'Caster','lightning',[7,9,7],'us',78.3,'Shocks enemies, so your whole army hits harder.'],
['Skeletal Brute',48,157,120,'Melee','physical',[8,3,4],'uf',36.9,'Hits very hard and stuns. Its roar uses up freeze to hit an area.'],
['Skeletal Sniper',30,88,55,'Ranged','physical',[7,7,6],'u',30.8,'Shoots from far away. Its gas arrow poisons an area.'],
['Skeletal Reaver',30,63,70,'Melee','physical',[8,2,10],'uf',22.9,'Builds rage and breaks a little armour.'],
['Skeletal Frost Mage',39,100,53,'Caster','cold',[7,8,7],'uc',12.2,'Freezes enemies and can shield your minions with ice.'],
['Skeletal Arsonist',39,80,55,'Ranged','fire',[7,8,9],'u',6.8,'Throws fire bombs that hit an area.'],
['Wolf Pack',60,420,660,'Melee','physical',[8,3,10],'fo',7,'A pack of up to 6 wolves, for one price. It does not count for Muster.'],
['Ravenous Swarm',30,0,0,'Utility','poison',[5,2,10],'wo',87,'Insects around you that poison enemies and break their armour. Enemies cannot target them.'],
['Raging Spirits',30,0,0,'Utility','fire',[8,2,10],'ro',42.4,'Flying skulls that appear when you cast fire spells. Not counted in the damage, because it depends on your casting.']
].map(a=>({n:a[0],c:a[1],d:a[2],l:a[3],t:a[4],dm:a[5],q:[0,0,...a[6]],fl:'',rl:a[7],use:a[8],why:a[9],p:65,mn:1,e:a[0]==='Wolf Pack'?1:0}));
// % of builds with each main spectre that also run these minions (poe.ninja, December 25, 2026)
const PAIR={'Subservant':[120,94,88,77,73,48,47,28,28,15,9,5],'Vaal Guard':[618,80,83,74,73,58,34,32,48,18,14,7],'Plague Harvester':[1541,96,85,91,89,35,43,14,15,6,2,4],'Chaos Zealot':[446,69,81,50,67,43,24,30,50,19,10,16],'Powered Zealot':[112,61,84,61,76,40,27,44,55,32,15,22],'Gargantuan Wasp':[89,90,89,71,75,46,34,24,42,16,10,5],'Maraketh Marksman':[89,91,89,65,65,58,24,44,49,14,8,8]};
const PN=['Ravenous Swarm','Skeletal Cleric','Skeletal Storm Mage','Skeletal Warrior','Raging Spirits','Skeletal Brute','Skeletal Reaver','Skeletal Sniper','Skeletal Frost Mage','Skeletal Arsonist','Wolf Pack'];
const LK=new Map([...ALL,...MIN].map(x=>[x.n,x])),look=n=>LK.get(n);
const has=(x,k)=>!!x.rl&&x.rl.includes(k),cap=x=>has(x,'o')?1:99,num=i=>{const v=parseFloat($(i).value);return isFinite(v)?v:0};
let ren=0,cur={id:0,n:''},army=[],saved=[],setg={s:300,o:0,e:0},goal='all';
try{const o=JSON.parse(localStorage.getItem('spectres1'));if(o?.f)setg={s:+o.f[0]||300,o:+o.f[1]||0,e:+o.f[2]||0};setg=JSON.parse(localStorage.getItem('army-set'))||setg;if(['all','boss','map','safe'].includes(setg.g))goal=setg.g;army=(JSON.parse(localStorage.getItem('army-now'))||[]).filter(z=>look(z[0])&&z[1]>=0);saved=(JSON.parse(localStorage.getItem('army-saved'))||[]).filter(z=>z?.a).map((z,i)=>({id:z.id||Date.now()+i,n:z.n,a:z.a}));cur=JSON.parse(localStorage.getItem('army-cur'))||cur}catch(e){}
$('as').value=setg.s;$('ao').value=setg.o;$('ae').value=setg.e;
const room=()=>Math.max(0,num('as')-num('ao')),each=x=>Math.max(1,Math.ceil(x.c/(1+Math.max(-50,num('ae'))/100)-1e-9)),paidFor=(x,k)=>x.n==='Skeletal Warrior'?Math.max(0,k-2):k,price=L=>L.reduce((q,z)=>{const x=look(z[0]);return q+paidFor(x,z[1])*each(x)},0);
const lim=v=>Math.max(0,Math.min(1,v)),letter=p=>p>=80?['S','Excellent']:p>=72?['A','Very good']:p>=62?['B','Good']:p>=50?['C','Average']:['D','Weak'];
// ---- how much of the damage really arrives. The numbers of the game: Muster 7% for each kind, Shock 20%, broken armour 25%. The others are careful guesses
const GW={all:[.34,.18,.17,.13,.18],boss:[.46,.15,.08,.14,.17],map:[.30,.14,.30,.10,.16],safe:[.20,.42,.13,.13,.12]};
const aFar=x=>x.t==='Ranged'||x.t==='Caster'||(x.t==='Hybrid'&&x.fl.includes('r')),aShk=x=>(x.dm||'').includes('lightning')&&(x.t==='Caster'||x.fl.includes('s')),phy=new Map(),aPhs=x=>{let v=phy.get(x.n);if(v==null){const p=DP.get(x.bk||x.n)?.p||[],a=p.reduce((q,z)=>q+z[2],0);v=a?p.filter(z=>z[1]==='p').reduce((q,z)=>q+z[2],0)/a:0;phy.set(x.n,v)}return v};
const aEst=(M,types,is,g=goal)=>{const sh=is('s')||M.some(z=>z.k&&aShk(z.x)),br=is('w'),hit=M.filter(z=>z.x.d&&!z.x.fl.includes('m')&&z.x.n!=='Raging Spirits');let mel=0,q=0;
 // around one enemy there is place for about 8 melee bodies: after that, only half of the others can hit
 hit.forEach(z=>{if(!aFar(z.x)&&z.x.t!=='Utility')mel+=z.k});const crowd=mel>8?(8+(mel-8)*.5)/mel:1,pull=br||hit.filter(z=>aPhs(z.x)>.5).length>1;
 hit.forEach(({x,k})=>{const f=aFar(x),mv=x.q[2]??5,re=x.q[3]??3,ph=aPhs(x),D=x.d/100,sp=x.n==='Skeletal Warrior'?.7:1;let u=f?(g==='map'?.88+.012*re:.95):(g==='boss'?.82+.018*mv:.6+.04*mv)*crowd;if(g==='map'&&!f&&!x.fl.includes('a'))u*=x.fl.includes('j')?.88:.78;
  // armour takes more from small hits; broken armour takes nothing and adds 25%
  const arm=br?1+.25*.8:D/(D+.35);q+=aTopV(x,types)*k*(x.n==='Wolf Pack'?6:1)*u*sp*(1-ph+ph*arm)*(ph>.5&&pull&&!f?1.08:1)});
 return q*(sh?1+.2*.7:1)};
const tvC=new Map(),aTopV=(x,t)=>{const k=x.n+t;let v=tvC.get(k);if(v==null){v=raw(x)?withG(x,topG(x).g,1+.07*t):0;tvC.set(k,v)}return v};
// the calculator: five parts, each 0 to 1
function rate(L,g=goal){
 const M=L.map(z=>({x:look(z[0]),k:z[1]})).filter(z=>z.x),R=room(),used=price(L),n=M.reduce((q,z)=>q+(has(z.x,'o')?(z.x.n==='Wolf Pack'?6:0):z.k),0);
 const fuel=x=>x.fl.includes('m'),pow=x=>fuel(x)?0:x.d*(x.t==='Caster'||x.fl.includes('s')?.6:1)*(x.k==='b'?.5:1)*(x.n==='Wolf Pack'?.5:1)*(!x.mn&&x.t!=='Caster'&&!x.fl.includes('s')?1+.25*lim((x.d-100)/150):1);
 const types=new Set(M.filter(z=>!z.x.mn||has(z.x,'u')).map(z=>z.x.mn?z.x.n:'spectre')).size,mus=1+.07*types;
 let D=0,DM=0,life=0,mv=0,re=0,qu=0,front=0,far=0;const dm={};
 M.forEach(({x,k})=>{const w=pow(x)*k,u=!x.mn||has(x,'u');D+=x.d*k*(fuel(x)?0:1);DM+=w*(u?mus:1);life+=x.l*k;mv+=(x.q[2]??5)*w;re+=(x.q[3]??3)*w;qu+=x.p*w;if(x.t==='Melee'||(x.t==='Hybrid'&&!x.fl.includes('r')))front+=k*(x.n==='Wolf Pack'?6:1);else if(x.d&&!fuel(x))far+=k;if(w)(x.dm||'').split(', ').filter(Boolean).forEach(t=>dm[t]=(dm[t]||0)+w)});
 const W=M.reduce((q,z)=>q+pow(z.x)*z.k,0)||1,ref=Math.max(R,60)*(1+Math.max(-50,num('ae'))/100); // what this Spirit is worth at full price
 const is=k=>M.some(z=>has(z.x,k)),heal=is('h'),shock=is('s'),swarm=is('w');
 const E=aEst(M,types,is,g),dmg=lim(Math.sqrt(E/(ref*52))),sur=.6*lim(life/(ref*3.6))+.22*heal+.18*lim(front/3),reach=lim((mv/W*.55+Math.max(re/W,mv/W*.6)*.45)/9.4),sup=.3*(shock||M.some(z=>aShk(z.x)))+.25*heal+.3*lim((types-1)/5)+.15*swarm,good=lim((qu/W-40)/55);
 const any=M.length>0&&W>1;const w=GW[g];let s=any?100*(w[0]*dmg+w[1]*sur+w[2]*reach+w[3]*sup+w[4]*good):0;
 const over=used>R;if(over)s*=R/used;return{E,M,R,used,over,n,types,mus,D,DM,life,front,far,heal,shock,swarm,is,dm,parts:any?[dmg,sur,reach,sup,good]:[0,0,0,0,0],s:Math.round(s),raw:s,mv:mv/W}}
const norm1=L=>{const o=[];L.forEach(([n,k])=>{const e=o.find(z=>z[0]===n);e?e[1]+=k:o.push([n,k])});return o.filter(z=>z[1]>0).map(z=>[z[0],Math.min(cap(look(z[0])),z[1])])};
// a row can stay in the army at 0; everything that calculates uses only the rows above 0
const live=()=>army.filter(z=>z[1]>0),norm0=L=>{const o=[];L.forEach(([n,k])=>{const e=o.find(z=>z[0]===n);e?e[1]+=k:o.push([n,k])});return o.map(z=>[z[0],Math.max(0,Math.min(cap(look(z[0])),z[1]))])};
// after a change, rows keep their order and the ones at 0 stay
const linked=()=>saved.find(z=>z.id===cur.id),free1=(n,id)=>{n=n.trim().slice(0,40)||'Army';let t=n,i=2;while(saved.some(z=>z.n.toLowerCase()===t.toLowerCase()&&z.id!==id))t=n+' '+i++;return t};
const keep0=N=>[...army.map(z=>N.find(q=>q[0]===z[0])||(z[1]?0:z)).filter(Boolean),...N.filter(q=>!army.some(z=>z[0]===q[0]))];
const main=L=>L.filter(z=>!look(z[0]).mn&&!look(z[0]).fl.includes('m')).sort((a,b)=>b[1]*look(b[0]).d-a[1]*look(a[0]).d)[0];
// make room by removing copies of the largest group, never the one just added
const squeeze=(L,keep)=>{L=L.map(z=>[...z]);let g=0;while(price(L)>room()&&g++<3000){const c=L.filter(z=>z[0]!==keep&&paidFor(look(z[0]),z[1])>0).sort((a,b)=>b[1]*look(b[0]).c-a[1]*look(a[0]).c)[0];if(!c)break;c[1]--;L=L.filter(z=>z[1]>0)}return L};
// an army can never cost more than your Spirit: spectres leave first, the ones that cost most together
const fit=L=>{if(price(L)<=room())return L;L=L.map(z=>[...z]);let g=0;while(price(L)>room()&&g++<3000){const p=L.filter(z=>paidFor(look(z[0]),z[1])>0),q=p.filter(z=>!look(z[0]).mn),c=(q.length?q:p).sort((a,b)=>b[1]*look(b[0]).c-a[1]*look(a[0]).c)[0];if(!c)break;c[1]--}return L};
const cutTxt=(A,B)=>A.map((z,i)=>z[1]-B[i][1]>0?`${z[1]-B[i][1]}× ${z[0]}`:'').filter(Boolean).join(', ');
const room1=(L,n,k=1)=>price(norm0([...L,[n,k]]))<=room(),noTxt=(L,n)=>`Not enough Spirit for ${n}. One costs ${each(look(n))} and you have ${Math.max(0,room()-price(L))} left.`;
let typing=0,cut='';
const fill=L=>{L=L.map(z=>[...z]);const m=main(L);if(m){const c=each(look(m[0])),f=Math.floor((room()-price(L))/c);if(f>0)m[1]+=f}return L};
let TP=null;const TOPS=()=>TP||(TP=ALL.filter(x=>x.loc&&x.d&&x.k!=='b').sort((a,b)=>b.p-a.p).filter((x,i,A)=>A.findIndex(z=>z.n.split(' - ')[0]===x.n.split(' - ')[0])===i).slice(0,12).map(x=>x.n));
function ideas(L){
 const now=rate(L),m=main(L),out=[],put=(txt,N)=>{N=norm1(N);const r=rate(N);if(!r.over)out.push({txt,N,gain:r.raw-(now.over?0:now.raw),r})};
 if(now.over)put('Remove some copies so it fits your Spirit',squeeze(L));
 if(!L.length||(!m&&!L.some(z=>look(z[0]).d>0))){TOPS().slice(0,3).forEach(n=>put('Start with '+n,fill(norm1([...L,[n,1]]))));return out}
 [['Skeletal Cleric',1],['Skeletal Storm Mage',1],['Skeletal Warrior',2],['Ravenous Swarm',1],['Skeletal Brute',1],['Skeletal Reaver',1],['Skeletal Sniper',1]].forEach(([n,k])=>{const h=L.find(z=>z[0]===n);if(h&&(h[1]>=k||cap(look(n))===1))return;const N=squeeze(norm1([...L,[n,k-(h?h[1]:0)]]),n),a=m&&m[1]-(N.find(z=>z[0]===m[0])?.[1]||0);put(`Add ${k} ${n}${k>1?'s':''}${a>0?`, with ${a} fewer ${m[0]}`:''}`,fill(N))});
 if(m){const f=fill(L);if(price(f)>price(L))put(`Add ${f.find(z=>z[0]===m[0])[1]-m[1]} more ${m[0]}`,f);TOPS().filter(n=>n!==m[0]).forEach(n=>put(`Change ${m[0]} to ${n}${look(n).u?'':', which nobody plays yet'}`,fill(squeeze(norm1([...L.filter(z=>z[0]!==m[0]),[n,1]])))))}
 return out.filter(z=>z.gain>.8).sort((a,b)=>b.gain-a.gain)}
// ---- the best army for this Spirit: tries every spectre with every group of helpers
const HLP=['Skeletal Cleric','Skeletal Storm Mage','Ravenous Swarm','Skeletal Brute','Skeletal Reaver','Skeletal Sniper','Skeletal Frost Mage','Skeletal Arsonist'],W2=['Skeletal Warrior',2];
const aMel=x=>!aFar(x)&&x.t!=='Utility',aSty=(L,k)=>{const S=L.filter(z=>!look(z[0]).mn);if(!S.length)return false;if(k==='any')return true;const m=S.filter(z=>aMel(look(z[0]))),f=S.filter(z=>aFar(look(z[0])));if(k==='mel')return m.length===S.length;if(k==='far')return f.length===S.length;const c=A=>A.reduce((q,z)=>q+z[1]*look(z[0]).c,0);return m.length>0&&f.length>0&&Math.min(c(m),c(f))>=.2*(c(m)+c(f))};
const aBest=(k,o={})=>{const R=room(),ok=ALL.filter(x=>x.d&&x.loc&&!x.fl.includes('m')&&x.k!=='b'&&raw(x)&&(!o.have||have.includes(x.n))&&(!o.used||(o.used==='new'?x.u<20:x.u>=20))&&each(x)<=R);
 const put=(m,H,n2,k2)=>{const L=[W2,...H.map(h=>[h,1]),...(n2?[[n2,k2]]:[])],p=price(L),f=Math.floor((R-p)/each(m));if(f<1)return null;return[[m.n,f],...(n2?[[n2,k2]]:[]),...L.slice(0,1+H.length)]};
 const base=['Skeletal Cleric','Skeletal Storm Mage','Ravenous Swarm'],one=m=>[base,base.slice(0,2),[]].map(H=>put(m,H)).filter(Boolean)[0],sc=L=>rate(L).raw;
 const M=ok.map(m=>{const L=one(m);return L&&[m,sc(L)]}).filter(Boolean).sort((a,b)=>b[1]-a[1]);
 const fam=n=>n.split(/ - | (?=Melee|Spark|Spear|Bow|Daggers|Quarterstaff|\()/)[0],T=[],seen={};for(const z of M){const f=fam(z[0].n);if(k==='mel'&&!aMel(z[0])||k==='far'&&!aFar(z[0])||(seen[f]||0)>1)continue;seen[f]=(seen[f]||0)+1;T.push(z);if(T.length>=(k==='mix'?26:16))break}
 const SUB=[];for(let i=0;i<256;i++)SUB.push(HLP.filter((_,j)=>i>>j&1));
 const out=T.map(([m])=>{let b=null;SUB.forEach(H=>{const L=put(m,H);if(!L)return;const s=sc(L);if(!b||s>b.s)b={s,L,H,m}});return b}).filter(Boolean).sort((a,b)=>b.s-a.s);
 const pure=k==='any'?out.map(z=>({...z})):[];
 // a second spectre, only when it gives more
 if(k==='any'||k==='mix'){const A=out.slice(0,k==='mix'?12:8),B=T.map(z=>z[0]);A.forEach(a=>{let w=k==='mix'?null:a;B.forEach(b=>{if(b===a.m)return;const H=a.H,mx=Math.floor((R-price([W2,...H.map(h=>[h,1])]))/each(b));[...new Set([1,2,3,Math.round(mx*.25),Math.round(mx*.5)])].forEach(n=>{if(n<1||n>=mx)return;const L=put(a.m,H,b.n,n);if(!L||!aSty(L,k==='mix'?'mix':'any'))return;const s=sc(L);if(!w||s>w.s+(k==='mix'?0:.3))w={s,L,H,m:a.m,b}})});a.r=w});const Z=A.map(a=>a.r).filter(Boolean);out.splice(0,out.length,...Z.concat(k==='mix'?[]:out.slice(8)));out.sort((a,b)=>b.s-a.s)}
 out.push(...pure);out.sort((a,b)=>b.s-a.s);const F=new Set(),res=[];for(const z of out){const f=fam(z.m.n);if(F.has(f)||z.b&&k==='any'&&F.has(fam(z.b.n)))continue;F.add(f);res.push({...z,r:rate(z.L)});if(res.length===(o.n||3))break}return res};
const pick3=I=>{const c=I.filter(z=>z.txt.startsWith('Change')).slice(0,1);return[...I.filter(z=>!z.txt.startsWith('Change')).slice(0,c.length?2:3),...c].sort((a,b)=>b.gain-a.gain)};
function combos(r){
 const y=[],n=[],x=r.is;
 if(!r.M.length)return{y,n};
 if(r.shock)y.push('Shock from the Storm Mage: enemies take 20% more damage from everyone.');else if(r.M.some(z=>aShk(z.x)))y.push('Your lightning spectres can shock: enemies take 20% more damage from everyone.');else n.push('No shock. A Skeletal Storm Mage adds it, and 78% of spectre builds use one.');
 if(r.heal)y.push('The Cleric heals the army and brings skeletons back.');else n.push('No healing. 84% of spectre builds run a Skeletal Cleric.');
 if(r.types>1)y.push(`Muster: ${r.types} types of undead give ${Math.round((r.mus-1)*100)}% more damage, if you link Muster.`);else n.push('Only one type of undead, so Muster gives little. All spectres count as one type, so add one of each skeleton type.');
 {const m=r.M.filter(z=>z.x.d&&!aFar(z.x)&&z.x.t!=='Utility').reduce((q,z)=>q+z.k,0);if(m>8)n.push(`${m} melee minions: around one boss there is place for about 8. The others wait. A few ranged ones, or bigger spectres, use your Spirit better.`);else if(r.front>=2&&r.far>=2)y.push('Your melee holds enemies while the others hit from range.')}
 if(!r.front)n.push('No front line, so enemies walk straight to your ranged minions. The two free Skeletal Warriors help.');
 const ph=r.M.filter(z=>z.x.d&&/physical/.test(z.x.dm)&&z.x.t!=='Caster');if(ph.length>1)y.push(`Impale combo: link Impale on ${ph[0].x.n}, and hits from ${ph[1].x.n} cash it in.`);
 if(r.swarm)y.push('Ravenous Swarm breaks armour: enemies take 25% more physical damage.'+(ph.length?'':' Your army has little physical damage, though.'));
 if(x('c')&&r.M.some(z=>z.x.n==='Skeletal Brute'))y.push("Freeze combo: the Frost Mage freezes, and the Brute's roar turns that into an area hit.");
 if(r.M.some(z=>z.x.n==='Skeletal Sniper')&&r.M.some(z=>z.x.n==='Skeletal Arsonist'))y.push("Gas combo: the Sniper's gas cloud explodes when the Arsonist sets it off.");
 if(r.over)n.push(`It costs ${r.used-r.R} Spirit too much, so you cannot summon it yet.`);else if(r.R-r.used>=25)n.push(`${r.R-r.used} Spirit is not used.`);
 if(r.D&&r.mv<4.5)n.push('Slow army. It can fall behind when you move fast.');
 if(r.n>25)n.push(`${r.n} bodies on screen can slow down weaker PCs.`);
 r.M.forEach(({x})=>{if(x.k==='b')n.push(`${x.n}: the wiki says it is bugged.`);if(x.fl.includes('m'))n.push(`${x.n} is a cheap death, so it adds no damage here.`);if(!x.mn&&!x.loc)n.push(`${x.n} has no known place, so it may be impossible to get.`)});
 return{y,n}}
const PART=[['Damage','kd','The damage that really arrives for your Spirit: with the best gems, Muster, shock, broken armour, speed, and the place around the enemy.'],['Survival','kl','Total life, healing and a front line.'],['Speed and reach','kr','How fast your main damage dealers run, and how easily they hit.'],['Teamwork','ka','Shock, healing, different undead types for Muster, and Ravenous Swarm.'],['Spectre quality','kq','The average grade of the monsters that do your damage.']];
const nmS=(n,t)=>`<span class="nm" data-s="${esc(n)}" tabindex="0">${t||esc(n)}</span>`;
const listHtm=L=>L.map(z=>(z[1]>1?z[1]+'× ':'')+nmS(z[0],esc(z[0].replace(' - grenade',' (grenade)')))).join(', ');
const NR=new RegExp('\\b('+[...MIN,...ALL].map(x=>x.n).sort((a,b)=>b.length-a.length).map(n=>n.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![a-z])','g');
const tagN=t=>t.split(NR).map((p,i)=>i%2?nmS(p):esc(p)).join('');
const listTxt=L=>L.map(z=>`${z[1]>1?z[1]+'× ':''}${z[0].replace(' - grenade',' (grenade)')}`).join(', ');
// every change to the army is one step, so "Go back" can undo it
const cp=v=>JSON.parse(JSON.stringify(v)),snap=()=>cp({a:army,c:cur,s:saved});
let was=null,past=[],next=[];
const track=()=>{const n=snap();if(was){
  // saved armies that were deleted or overwritten in this step: [id, place, before, after]
  const ch=was.s.map((o,i)=>[o.id,i,o,n.s.find(z=>z.id===o.id)||null]).filter(z=>!z[3]||JSON.stringify(z[2].a)!==JSON.stringify(z[3].a));
  if(ch.length||JSON.stringify(was.a)!==JSON.stringify(n.a)){past.push({b:was,n,ch});if(past.length>100)past.shift();next=[]}}
 was=n;$('ub').disabled=!past.length;$('uf').disabled=!next.length};
const step=(from,to,back)=>{const p=from.pop();if(!p)return;to.push(p);const t=cp(back?p.b:p.n);
 p.ch.forEach(([id,i,b,n])=>{const v=back?b:n,k=saved.findIndex(z=>z.id===id);if(k<0){if(v)saved.splice(i,0,cp(v))}else if(v)saved[k].a=cp(v.a);else saved.splice(k,1)});
 army=t.a;cur=t.c;const z=saved.find(q=>q.id===cur.id);cur=z?{id:z.id,n:z.n}:{id:0,n:cur.n};
 was=null;drawArmy();const g=rate(live());say(`${back?'You are back to what you had before':'Done again'}${live().length?`: ${letter(g.s)[0]}, ${g.s}/100`:''}.`)};
function drawArmy(){
 army=norm0(army);if(!typing){const f=fit(army);if(f!==army){cut=`Taken out to fit your Spirit: ${cutTxt(army,f)}.`;track();army=f;$('am').textContent=cut;setTimeout(()=>{cut=''},0)}}track();const A=live(),r=rate(A),g=letter(r.s),I=pick3(ideas(A)),c=combos(r),e=A.length>0;
 $('mem').innerHTML=army.map(([n,k],i)=>{const x=look(n),p=each(x),fr=n==='Skeletal Warrior',gl=x.mn?'':grade(x)[0];return `<li${k?'':' class="off"'}><span class="g g${gl}">${gl||'<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="none" stroke="#a3bab0" stroke-width="2"><path d="M5 11a7 7 0 0 1 14 0v4l-3 1v4H8v-4l-3-1z"/><circle cx="9.5" cy="11.5" r="1"/><circle cx="14.5" cy="11.5" r="1"/></svg>'}</span><div><b><span class="nm" data-s="${esc(n)}" tabindex="0">${esc(n)}</span></b><small>${x.mn?x.why:`${x.t||'Type not known'}, ${x.d}% damage, ${x.l}% life`}</small></div><div class="stp"><button data-a="${i}" data-k="-1" aria-label="One ${esc(n)} less"${k?'':' disabled'}>−</button><output>${k}</output><button data-a="${i}" data-k="1" aria-label="One ${esc(n)} more"${k>=cap(x)||!room1(army,n)?' disabled title="No more room"':''}>+</button>${cap(x)>1?`<button class="mx" data-a="${i}" data-k="m" aria-label="As many ${esc(n)} as fit">Max</button>`:''}</div><span class="cs">${paidFor(x,k)*p}<small>${fr&&k<=2?'free':`${x.e?'about ':''}${p} each`}</small></span><button class="rm" data-rm="${i}" aria-label="Remove ${esc(n)} from the army" title="Remove">×</button></li>`}).join('')||'<li style="display:block">Your army is empty. Slide or click a spectre or minion from the list, or start from a combo below.</li>';
 freshPick();
 const mm=main(A),pk=mm&&Object.keys(PAIR).find(k=>mm[0].startsWith(k)),pr=pk&&PN.map((n,i)=>[n,PAIR[pk][i+1]]).filter(z=>!A.some(a=>a[0]===z[0])&&z[1]>=25).sort((a,b)=>b[1]-a[1]).slice(0,4);
 const tt=Object.entries(r.dm).sort((a,b)=>b[1]-a[1]).slice(0,4);
 $('mini').innerHTML=e?`<span class="g g${g[0]}" role="img" aria-label="Grade: ${g[1]}">${g[0]}</span><b>${r.s}/100</b><span${r.over?' class="warn"':''}>${r.used} of ${r.R} Spirit</span>`:'';
 $('res').className=r.over?'over':'';
 $('res').innerHTML=`<div class="hd"><span class="big g${e?g[0]:''}" role="img" aria-label="${e?'Grade: '+g[1]:'No grade yet'}">${e?g[0]:'?'}</span><div><b>${e?`Potential ${r.s}/100`:'Potential'}</b><span>${e?g[1]+(goal==='all'?'':` for ${GN[goal].toLowerCase().replace('stay alive','staying alive')}`)+(r.over?', but it does not fit':''):'Add something to see the grade'}</span></div></div>
<div class="mt" style="margin-top:16px"><i style="width:${Math.min(100,r.R?r.used/r.R*100:r.used?100:0)}%"></i></div><p class="sp">${r.used} of ${r.R} Spirit${r.over?`, ${r.used-r.R} too much`:''}</p>
<div class="t2"><div class="kd"><b>${Math.round(r.D).toLocaleString('en-US')}%</b>total damage</div><div class="kl"><b>${Math.round(r.life).toLocaleString('en-US')}%</b>total life</div><div class="kx"><b>${nf(armyDps(A))}</b>DPS with gems</div><div><b>${r.n}</b>minions</div></div>
<div class="pb">${PART.map((p,i)=>`<span class="${p[1]}" tabindex="0" data-t="part" data-p="${i}">${p[0]}</span><i class="${p[1]}"><u style="width:${r.parts[i]*100}%"></u></i><b class="${p[1]}">${Math.round(r.parts[i]*100)}</b>`).join('')}</div>
${tt.length?`<div class="ch">${tt.map(t=>`<b class="${t[0]}">${t[0][0].toUpperCase()+t[0].slice(1)}</b>`).join('')}</div>`:''}
${e?`<ul class="pr">${c.y.map(t=>`<li class="y">${esc(t)}</li>`).join('')}${c.n.map(t=>`<li class="x">${esc(t)}</li>`).join('')}</ul>`:''}
${I.length?`<h3 style="margin-top:14px">How to improve it</h3><ul class="sug">${I.map((z,i)=>`<li><span>${tagN(z.txt)}. <b>${now(z)}</b></span><button data-i="${i}">Do it</button></li>`).join('')}</ul>`:e&&!r.over?'<p style="margin-top:12px"><b>There is no easy improvement for this Spirit.</b></p>':''}
${pr?.length?`<h3 style="margin-top:16px">What ${esc(pk)} players add</h3><div class="quick">${pr.map(z=>`<button data-q="${z[0]}" data-s="${z[0]}"${room1(A,z[0])?'':' disabled'}>+ ${z[0]} <b class="ku" style="color:var(--bone)">${z[1]}%</b></button>`).join('')}</div>`:''}`;
 function now(z){return r.over||!e?`Potential ${z.r.s}`:`+${Math.max(1,Math.round(z.gain))} potential`}
 $('res')._i=I;$('ax').disabled=!ideas(A).length;$('av').disabled=!e;$('av').textContent=linked()?'Save changes':'Save this army';$('aw').hidden=!linked();$('aw').disabled=!e;if(document.activeElement!==$('nm'))$('nm').value=cur.n;$('ac').disabled=!army.length;$('az').disabled=!e;
 const card=(t,L0,why,b,id)=>{const L=fit(L0),lost=L!==L0?cutTxt(L0,L):'',q=rate(L),h=letter(q.s);return `<article>${id&&id===ren?`<div class="rn"><input id="rni" aria-label="New name" maxlength="40" value="${esc(t)}"><button class="go" data-rs="${id}">OK</button></div>`:''}<h3${id&&id===ren?' hidden':''}>${esc(t)}</h3><p class="x">${listHtm(L.filter(z=>z[1]>0))}</p><p>${why?esc(why)+' ':''}${q.used} Spirit${q.over?`, <span class="warn">${q.used-q.R} too much</span>`:''}.${lost?` <span class="warn">Without ${esc(lost)}, to fit your Spirit.</span>`:''}</p><div class="ft">${b}<div class="po" role="img" aria-label="Potential ${q.s} out of 100, ${h[1]}"><span class="g${h[0]}">${h[0]}</span><div><small>Potential</small><b>${q.s}</b>/100</div></div></div></article>`};
 const mini=(p,i)=>{const q=rate(p[1]),h=letter(q.s),nj=PRES[i][4],sh=n=>n.replace(/^Skeletal /,'').replace(' - grenade',' (grenade)').replace(/ Spark$/,''),it=z=>(z[1]>1?z[1]+'× ':'')+nmS(z[0],esc(sh(z[0]))),mn=z=>look(z[0]).mn;
  return `<article><h3>${esc(p[0])}</h3>${nj?`<a class="pl" href="https://poe.ninja/poe2/builds/conquerorsofwraeclast?spiritgems=${nj[1]}" target="_blank" rel="noopener" aria-label="${nj[0]} players, see them on poe.ninja">${nj[0]} players</a>`:''}<p class="mm1">${p[1].filter(z=>!mn(z)).map(it).join(', ')||'Not enough Spirit for a spectre'}</p><p class="x">${p[1].filter(mn).map(it).join(', ')}</p><div class="ft"><button class="go" data-pr="${i}" aria-label="Use ${esc(p[0])}">Use</button><div class="po" role="img" aria-label="Potential ${q.s} out of 100, ${h[1]}"><span class="g${h[0]}">${h[0]}</span><div><b>${q.s}</b>/100</div></div></div></article>`};
 PRE=PRES.map(p=>{let L=squeeze(norm1(p[2].concat(p[3].map(n=>[n,1]))));if(p[3].length>1){let g=0,ok=1;while(ok&&g++<99){ok=0;for(const n of p[3]){const o=L.find(z=>z[0]===n);if(!o)continue;o[1]++;if(price(L)>room())o[1]--;else ok=1}}}else L=fill(L);return[p[0],L,p[1]]});
 $('ps').innerHTML=PRE.slice(0,6).map((p,i)=>mini(p,i)).join('');$('pn').innerHTML=PRE.slice(6).map((p,i)=>mini(p,i+6)).join('');
 $('svs').hidden=!saved.length;$('sv').innerHTML=saved.map((z,i)=>card(z.n,z.a,'',`<div class="quick"><button class="go" data-ld="${i}">Open</button><button data-rn="${z.id}" aria-label="Rename ${esc(z.n)}">Rename</button><button data-dl="${i}" aria-label="Delete ${esc(z.n)}">Delete</button></div>`,z.id)).join('');
 try{localStorage.setItem('army-now',JSON.stringify(army));localStorage.setItem('army-set',JSON.stringify({s:num('as'),o:num('ao'),e:num('ae'),g:goal}));localStorage.setItem('army-saved',JSON.stringify(saved));localStorage.setItem('army-cur',JSON.stringify(cur))}catch(_){}
}
const CORE=[['Skeletal Warrior',2],['Skeletal Cleric',1],['Skeletal Storm Mage',1]],SW=['Ravenous Swarm',1];
const PRES=[['Subservant pack','Fast leapers with full support.',[...CORE,SW],['Subservant']],['Grenade line','Vaal Guards bomb from behind your front line.',[...CORE,SW],['Vaal Guard - grenade']],['Harvester army','The most played spectre army.',[...CORE,SW],['Plague Harvester']],['Leap and bomb','Subservants hold enemies while grenades burn the ground.',[...CORE],['Subservant','Vaal Guard - grenade']],['Spark storm','Lightning from range, with a Sniper for Muster.',[...CORE,['Skeletal Sniper',1]],['Powered Zealot Spark']],['Hidden gem','Fast ranged throwers that no ranked player uses yet.',[...CORE,SW],['Azak Spearthrower']],
// mixes counted on poe.ninja, December 25, 2026: [players who run all of these, filter for the link]
...[['Harvester and Brute',['Skeletal Brute'],['Plague Harvester'],541],['Guards and spirits',['Raging Spirits'],['Vaal Guard - grenade'],165],['Zealot casters',[],['Chaos Zealot Spark'],120],['Guards and Zealots',null,['Vaal Guard - grenade','Chaos Zealot Spark'],60],['Marksman line',null,['Maraketh Marksman'],50],['Harvester and Guards',[],['Plague Harvester','Vaal Guard - grenade'],46],['Subservant and Brute',['Skeletal Brute'],['Subservant'],41],['Wasp and Brute',['Skeletal Brute'],['Gargantuan Wasp'],24]].map(([n,x,m,k])=>{const sup=[...(x?CORE:CORE.slice(0,2)),SW,...(x||[]).map(z=>[z,1])];return[n,'',sup,m,[k,[...m.map(z=>'Spectre: '+z.replace(' - grenade','').replace(/ Spark$/,'')),...sup.map(z=>z[0])].map(z=>encodeURIComponent(z).replace(/%20/g,'+')).join(',')]]})];
let PRE=[];
const say=t=>{$('am').textContent=t+(cut?' '+cut:'')},addArmy=(n,k=1)=>{army=norm0([...army,[n,k]]);drawArmy();return army.find(z=>z[0]===n)[1]};
// the picker: every minion and spectre in one scroll list, best grades first
const PICK=[['Skeletons and other minions',MIN],['Spectres, best grade first',ALL.filter(x=>x.loc).sort((a,b)=>b.p-a.p||a.n.localeCompare(b.n))],['Spectres with no known place',ALL.filter(x=>!x.loc).sort((a,b)=>a.n.localeCompare(b.n))]];
let on=-1;
const opts=()=>[...$('al').querySelectorAll('.op')],inArmy=n=>army.find(z=>z[0]===n)?.[1]||0;
const mark=(i,sc=1)=>{const O=opts();O[on]?.classList.remove('on');on=i;const o=O[i];if(o){o.classList.add('on');if(sc){const a=$('al'),r=o.getBoundingClientRect(),q=a.getBoundingClientRect();if(r.top<q.top+36)a.scrollTop+=r.top-q.top-36;else if(r.bottom>q.bottom)a.scrollTop+=r.bottom-q.bottom}}};
const side=x=>{const k=inArmy(x.n);return `<b>${each(x)}</b>${k?`<span class="in">${k} in army</span>`:'Spirit'}`};
function drawPick(){
 const v=$('an').value.trim().toLowerCase();let n=0;
 $('al').innerHTML=PICK.map(([h,L])=>{const M=L.filter(x=>!v||(x.n+' '+(x.loc||'')+' '+x.dm+' '+x.t+' '+(x.f||'')).toLowerCase().includes(v));if(v)M.sort((a,b)=>b.n.toLowerCase().includes(v)-a.n.toLowerCase().includes(v));n+=M.length;return M.length?`<div role="group" aria-label="${h}"><div class="gh" aria-hidden="true">${h} (${M.length})</div>${M.map(x=>{const g=x.mn?'':grade(x)[0];return `<div class="op" role="option" tabindex="-1" aria-selected="${!!inArmy(x.n)}" data-n="${esc(x.n)}"><span class="g g${g}">${g}</span><span data-s="${esc(x.n)}"><b>${esc(x.n)}</b><small>${x.mn?x.why:`${x.t||'Type not known'}, ${x.loc||'no known place'}`}</small></span><span class="cs">${side(x)}</span></div>`}).join('')}</div>`:''}).join('');
 $('aq').textContent=n?`${v?n+' found':'All '+n}. Click one, or slide it onto your army.`:'Nothing found. Try another name, area or damage type.';
 $('al').scrollTop=0;on=-1;if(v&&n)mark(0,0)}
// only costs and counts change while you build, so the list keeps its place
function freshPick(){if(!$('al').firstChild)return drawPick();opts().forEach(o=>{const x=look(o.dataset.n);o.querySelector('.cs').innerHTML=side(x);o.setAttribute('aria-selected',!!inArmy(x.n))});nofit()}
const nofit=()=>opts().forEach(o=>{const n=o.dataset.n;o.classList.toggle('nf',inArmy(n)<cap(look(n))&&!room1(army,n))});
const take=o=>{const n=o.dataset.n,x=look(n),h=inArmy(n);mark(opts().indexOf(o),0);if(h>=cap(x))return say(`${n}: one is the maximum.`);if(!room1(army,n))return say(noTxt(army,n));say(`${n}: ${addArmy(n,n==='Skeletal Warrior'&&!h?2:1)} in your army.`)};
$('an').addEventListener('input',drawPick);
$('an').addEventListener('keydown',e=>{const n=opts().length;if(!n)return;if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();mark(e.key==='ArrowDown'?(on+1)%n:(on<1?n:on)-1)}else if(e.key==='Enter'){e.preventDefault();const o=opts()[on];if(o)take(o)}});
// slide a row from the list onto the army. With a finger, slide sideways: up and down still scrolls the list
let dr=null,skip=0;
const dropAt=(x,y)=>{if(!one())return x>document.querySelector('.pk').getBoundingClientRect().right+4;const r=$('drop').getBoundingClientRect(),q=$('res').getBoundingClientRect();return y>=r.top-10&&y<=q.bottom};
const dragEnd=()=>{if(!dr)return;dr.o.classList.remove('up');document.body.classList.remove('dg');$('drop').classList.remove('ov');$('gho').hidden=true;dr=null};
$('al').addEventListener('pointerdown',e=>{const o=e.target.closest('.op');if(!o||e.button||dr)return;dr={o,id:e.pointerId,x:e.clientX,y:e.clientY,t:e.pointerType!=='mouse',go:0}});
addEventListener('pointermove',e=>{if(!dr||e.pointerId!==dr.id)return;const dx=e.clientX-dr.x,dy=e.clientY-dr.y;
 if(!dr.go){if(dr.t?!(Math.abs(dx)>12&&Math.abs(dx)>Math.abs(dy)):Math.hypot(dx,dy)<7)return;dr.go=1;const x=look(dr.o.dataset.n),g=x.mn?'':grade(x)[0];dr.o.classList.add('up');document.body.classList.add('dg');$('gho').innerHTML=`${g?`<span class="g g${g}">${g}</span>`:''}<span>${esc(x.n)}</span><small>${each(x)} Spirit</small>`;$('gho').hidden=false}
 e.preventDefault();$('gho').style.transform=`translate(${Math.min(innerWidth-$('gho').offsetWidth-6,e.clientX+12)}px,${e.clientY+10}px)`;$('drop').classList.toggle('ov',dropAt(e.clientX,e.clientY)||(dr.t&&one()&&dx>90))},{passive:false});
const one=()=>matchMedia('(max-width:760px)').matches;
addEventListener('pointerup',e=>{if(!dr||e.pointerId!==dr.id)return;const d=dr,ok=d.go&&(dropAt(e.clientX,e.clientY)||(d.t&&one()&&e.clientX-d.x>90));if(d.go){skip=1;setTimeout(()=>{skip=0},60)}dragEnd();if(ok){take(d.o);const i=army.findIndex(z=>z[0]===d.o.dataset.n);$('mem').children[i]?.classList.add('new')}});
addEventListener('pointercancel',dragEnd);addEventListener('blur',dragEnd);addEventListener('keydown',e=>{if(e.key==='Escape'&&dr){skip=1;setTimeout(()=>{skip=0},400);dragEnd()}});
$('al').addEventListener('dragstart',e=>e.preventDefault());
$('al').addEventListener('click',e=>{if(skip)return;const o=e.target.closest('.op');if(o)take(o)});
['as','ao','ae'].forEach(i=>$(i).addEventListener('input',()=>{typing=1;drawArmy();typing=0}));
['as','ao','ae'].forEach(i=>$(i).addEventListener('change',()=>{if(price(army)>room())setTimeout(()=>{if(price(army)<=room())return;drawArmy();const t=cut;cut='';say(t+' Was the number a mistake? Correct it and press Go back.')},260)}));
$('army').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.q&&!room1(army,d.q))say(noTxt(army,d.q));
 else if(d.q){say(`${d.q}: ${addArmy(d.q,d.q==='Skeletal Warrior'&&!inArmy(d.q)?2:1)} in your army.`)}
 else if(d.a){const i=+d.a,x=look(army[i][0]);if(d.k==='m'){const o=price(army.filter((_,k)=>k!==i)),f=Math.floor((room()-o)/each(x))+(x.n==='Skeletal Warrior'?2:0);army[i][1]=Math.max(0,f)}else army[i][1]+=+d.k;drawArmy();(document.querySelector(`#mem [data-a="${i}"][data-k="${d.k}"]:not(:disabled)`)||document.querySelector(`#mem [data-a="${i}"]:not(:disabled)`))?.focus()}
 else if(d.rm){const n=army[d.rm][0];army.splice(d.rm,1);drawArmy();say(n+' is removed from your army.');document.querySelector(`#mem [data-rm="${Math.min(d.rm,army.length-1)}"]`)?.focus()}
 else if(d.i){const z=$('res')._i[d.i];army=keep0(z.N);drawArmy();say(z.txt+'. Done.')}
 else if(d.rn){ren=+d.rn;drawArmy();$('rni').focus();$('rni').select()}
 else if(d.rs)reName(+d.rs,$('rni').value)
 else if(d.pr){cur={id:0,n:''};army=PRE[d.pr][1].map(z=>[...z]);drawArmy();say(PRE[d.pr][0]+' is loaded. Change it as you like.');$('army').scrollIntoView()}
 else if(d.ld){cur={id:saved[d.ld].id,n:saved[d.ld].n};army=saved[d.ld].a.map(z=>[...z]);drawArmy();say(saved[d.ld].n+' is open.');$('army').scrollIntoView()}
 else if(d.dl){const n=saved[d.dl].n;if(cur.id===saved[d.dl].id)cur.id=0;saved.splice(d.dl,1);drawArmy();say(n+' was deleted.')}});
$('ax').addEventListener('click',()=>{let N=live(),g=0;const a=rate(N);while(g++<12){const I=ideas(N).filter(z=>!z.txt.startsWith('Change'));if(!I.length)break;N=I[0].N}army=keep0(N);drawArmy();const b=rate(N);say(b.s>a.s||a.over?`Improved from ${a.over?'an army that did not fit':a.s} to ${b.s}.`:'It is already as good as it gets with these monsters. Try the change below.')});
const reName=(id,v)=>{const z=saved.find(q=>q.id===id);ren=0;if(z&&v.trim()){z.n=free1(v,id);if(cur.id===id)cur.n=z.n;say(`Renamed to ${z.n}.`)}drawArmy();document.querySelector(`[data-rn="${id}"]`)?.focus()};
const store=()=>{const m=main(live()),n=free1(cur.n||(m?m[0].replace(' - grenade',' (grenade)'):'Minion')+' army',0),id=Date.now();saved.push({id,n,a:live().map(z=>[...z])});cur={id,n};drawArmy();say(`${n} is saved on this device.`)};
// ---- the "best army" box
const GN={all:'All-round',boss:'Bosses',map:'Maps',safe:'Stay alive'};
(()=>{let bk='any',bh=false,bu='',BR=null;const KN={any:'Any',mel:'Melee',far:'Ranged',mix:'Mix of both'};
const why=(z,i)=>{const L=[],n=x=>x.n.replace(' - grenade',' (grenade)'),x=z.m,h=k=>z.L.some(q=>q[0]===k);L.push(`${nmS(x.n,esc(n(x)))}: ${aMel(x)?'melee':'ranged'}, ${(topG(x).v/x.c).toFixed(0)} DPS for each Spirit. ${x.u?`${x.u.toLocaleString('en-US')} player${x.u>1?'s use':' uses'} it.`:'<b class="new1">Nobody plays it yet.</b>'}${sure(x)?' '+sure(x):''}`);
 if(z.b)L.push(`${nmS(z.b.n,esc(n(z.b)))}: ${aMel(z.b)&&!aMel(x)?'holds the front for the others.':!aMel(z.b)&&aMel(x)?'hits from range, where there is still place.':'uses the Spirit that is left.'}`);
 if(i)return L;if(h('Ravenous Swarm'))L.push('Ravenous Swarm breaks armour: 25% more physical damage.');if(h('Skeletal Storm Mage'))L.push('Storm Mage shocks: 20% more damage from everyone.');if(h('Skeletal Cleric'))L.push('Cleric heals, and revives skeletons.');const e=z.H.filter(q=>/Brute|Reaver|Sniper|Frost|Arsonist/.test(q)).map(q=>q.replace('Skeletal ',''));if(e.length)L.push(`${e.join(', ').replace(/, ([^,]*)$/,' and $1')}: ${e.length>1?'they hit':'it hits'} too, and ${e.length>1?'each one is':'it is'} one more kind for Muster.`);L.push(`${z.r.types} kinds of undead: Muster gives ${Math.round((z.r.mus-1)*100)}% more damage.`);return L};
const drawBest=()=>{const o=$('bab');o.querySelectorAll('[data-gl]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.gl===goal));o.querySelectorAll('[data-bk]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.bk===bk));$('bhv').parentElement.hidden=!have.length;$('bhv').checked=bh;o.querySelectorAll('[data-bu]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.bu===bu));const q=$('bar');if(!BR){q.innerHTML='';return}
 const mx=Math.max(...BR.c.map(z=>z[1]));q.innerHTML=BR.L.length?`<div class="bac">${BR.L.map((z,i)=>{const h=letter(z.r.s);return`<article${i?'':' class="top"'}><header><span class="g${h[0]}">${h[0]}</span><div><b>${i?`Number ${i+1}`:'The best one'}</b><small>${z.r.s}/100, ${z.r.used} of ${z.r.R} Spirit</small></div></header><p class="bal">${listHtm(z.L)}</p><ul>${why(z,i).map(t=>`<li>${t}</li>`).join('')}</ul><button class="${i?'':'go'}" data-ba="${i}">Use this army</button></article>`}).join('')}</div>${BR.c.length>1?`<div class="bmx"><h3>Melee, ranged or a mix?</h3>${BR.c.map(([k,s])=>`<div><span>${KN[k]}</span><i><u style="width:${s}%"></u></i><b${s===mx?' class="mxb"':''}>${s}</b></div>`).join('')}<p>${mixTxt(BR.c)}</p></div>`:''}`:`<p class="ban">I found nothing with these choices. ${bh?'Untick "Only spectres I have"':'Choose another style'}, or check your Spirit.</p>`};
const mixTxt=C=>{const g=k=>C.find(z=>z[0]===k)?.[1]||0,m=g('mix'),o=Math.max(g('mel'),g('far'));return(m>o?`For you, a mix is ${m-o} point${m-o>1?'s':''} better.`:m===o?'For you, a mix gives the same.':`For you, a mix is ${o-m} point${o-m>1?'s':''} worse, so one good spectre is enough.`)+' The game gives no bonus for mixing spectres: players found that all of them count as one kind for Muster. The helpers are the mix that matters.'};
const runBest=()=>{const q=$('bar');q.innerHTML='<p class="ban" role="status">Trying thousands of armies…</p>';setTimeout(()=>{const o={have:bh,used:bu},L=aBest(bk,o),c=['mel','far','mix'].map(k=>[k,k===bk?L[0]?.r.s:aBest(k,{...o,n:1})[0]?.r.s]).filter(z=>z[1]!=null);BR={L,c,k:sig()};drawBest()},30)},sig=()=>[num('as'),num('ao'),num('ae')].join();
$('bao').addEventListener('click',()=>{const o=$('bab');o.hidden=!o.hidden;$('bao').setAttribute('aria-expanded',!o.hidden);if(!o.hidden){drawBest();runBest()}});
$('bab').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if(d.gl){goal=d.gl;BR=null;drawArmy();drawBest();runBest()}else if(d.bk){bk=d.bk;drawBest();runBest()}else if(d.bu!=null){bu=d.bu;drawBest();runBest()}else if(d.ba){const z=BR.L[+d.ba];if(sig()!==BR.k){runBest();return}cur={id:0,n:''};army=z.L.map(q=>[...q]);drawArmy();say('This army is ready. Change it as you like. "Go back" brings your old one back.');$('mem').scrollIntoView({block:'center'})}});
$('bhv').addEventListener('change',()=>{bh=$('bhv').checked;runBest()});['as','ao','ae'].forEach(i=>$(i).addEventListener('change',()=>{if(!$('bab').hidden)runBest()}));
})();
$('av').addEventListener('click',()=>{const z=linked();if(!z)return store();z.a=live().map(q=>[...q]);drawArmy();say(`${z.n} is updated.`)});
$('aw').addEventListener('click',store);
// the title is the name of the army you are building; if it is a saved one, the saved name changes too
$('nm').addEventListener('input',()=>{cur.n=$('nm').value;try{localStorage.setItem('army-cur',JSON.stringify(cur))}catch(_){}});
$('nm').addEventListener('change',()=>{const z=linked();if(z){z.n=cur.n=$('nm').value.trim()?free1($('nm').value,z.id):z.n;say(`Renamed to ${z.n}.`)}else cur.n=cur.n.trim();$('nm').value=cur.n;drawArmy()});
$('nm').addEventListener('keydown',e=>{if(e.key==='Enter')$('nm').blur()});
$('nb').addEventListener('click',()=>{$('nm').focus();$('nm').select()});
$('sv').addEventListener('keydown',e=>{if(e.target.id!=='rni')return;if(e.key==='Enter'){e.preventDefault();reName(ren,$('rni').value)}else if(e.key==='Escape')reName(ren,'')});
$('ac').addEventListener('click',()=>{cur={id:0,n:''};army=[];drawArmy();say('')});
$('list').addEventListener('click',e=>{const b=e.target.closest('[data-ad]');if(!b)return;const n=b.dataset.ad;if(!room1(army,n)&&inArmy(n)<cap(look(n))){const t=b.textContent;if(t==='No Spirit left')return;b.textContent='No Spirit left';b.title=noTxt(army,n);setTimeout(()=>{b.textContent=t},1800);return}b.textContent=`Army: ${addArmy(n)}`});

// stats box: put the cursor on the name of a spectre or minion
const infoHtm=x=>{const g=x.mn?null:grade(x),bar=(k,l,v)=>`<span class="${k}">${l}</span><i class="${k}"><u style="width:${(v??0)*10}%"></u></i><b class="${k}">${v??'?'}</b>`,st=(k,l,v)=>`<div class="${k}"><b>${v}%</b>${l}<i><u style="width:${Math.min(100,v/4)}%"></u></i></div>`,e=each(x),none=x.mn&&!x.d&&!x.l;
return `<div class="ih">${g?`<span class="gr g${g[0]}">${g[0]}</span>`:''}<div><b class="in1">${esc(x.n)}</b><span class="loc">${x.mn?'Minion':x.loc||'No known place'}</span></div><div class="c"><b>${e}</b>${x.e?'Spirit (about)':'Spirit'}</div></div>
<p>${g?(x.fl.includes('m')?'Used as a cheap death, so it has no fighter grade.':`<b>${x.p}</b>/100, ${g[1].toLowerCase()}`):esc(x.why)}</p>
${none?'':`<div class="st">${st('kd','damage',x.d)}${st('kl','life',x.l)}${raw(x)?`<div class="kx"><b>${nq(x)}</b>DPS with gems</div><div class="kx"><b>${(topG(x).v/e).toFixed(1)}</b>per Spirit</div>`:''}</div>`}
<div class="ch">${x.dm.split(', ').filter(Boolean).map(t=>`<b class="${t}">${t[0].toUpperCase()+t.slice(1)}</b>`).join('')}${x.f?`<span>${x.f}</span>`:''}${x.t?`<span>${x.t}</span>`:''}</div>
${none?'':`<div class="pb">${bar('ks','Running speed',x.q[2])}${bar('kr','Reach',x.q[3])}${bar('ka','Attack speed',x.q[4])}</div>`}
<p class="x">${x.mn?`Used by <b class="kv">${x.use}%</b> of spectre builds`:`Used by <b class="kv">${x.u?pc(x.u,BUILDS):'0%'}</b> of builds${x.lu?` and <b class="kv">${pc(x.lu,LICHES)}</b> of Liches`:''}`}${e!==x.c?`. Base cost ${x.c} Spirit`:''}</p><div class="ig"><span>${x.mn?'Gems players link most':'Best support gems'}</span>${(x.mn?MG[x.n].slice(1):bestGems(x).b).map(z=>`<b class="${GEM[z[0]][0]}">${esc(z[0])}</b>`).join('')}</div>`};
let infOn=null,infT=0;
const infHide=()=>{clearTimeout(infT);infOn=null;$('inf').hidden=true};
const infShow=el=>{const bb=el.dataset.b,x=bb?bl(bb):look(el.dataset.s);if(!x||!el.isConnected||dr?.go)return;const k=$('inf');infOn=el;k.innerHTML=bb?binfo(x):infoHtm(x);k.hidden=false;
 const op=el.closest('.op'),r=(op||el).getBoundingClientRect(),q=k.getBoundingClientRect(),W=document.documentElement.clientWidth;let L=r.left,T=r.bottom+8;
 if(op&&r.right+q.width+20<W){L=r.right+12;T=r.top-20}else if(T+q.height>innerHeight-8)T=r.top-q.height-8;
 k.style.left=Math.max(8,Math.min(L,W-q.width-8))+'px';k.style.top=Math.max(8,Math.min(T,innerHeight-q.height-8))+'px'};
document.addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const el=e.target.closest?.('[data-s],[data-b]');if(el===infOn&&el)return;infHide();if(el&&!e.buttons)infT=setTimeout(infShow,140,el)});
document.documentElement.addEventListener('pointerleave',infHide);
document.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&e.target.closest('.op,button'))infHide()});
document.addEventListener('focusin',e=>{if(e.target.matches('.nm:focus-visible'))infShow(e.target)});document.addEventListener('focusout',e=>{if(e.target===infOn)infHide()});
document.addEventListener('click',e=>{const el=e.target.closest('.nm');if(el){clearTimeout(infT);infShow(el)}else infHide()});
addEventListener('scroll',infHide,{passive:true,capture:true});addEventListener('keydown',e=>{if(e.key==='Escape')infHide()});addEventListener('hashchange',infHide);

$('ub').addEventListener('click',()=>step(past,next,1));$('uf').addEventListener('click',()=>step(next,past,0));
addEventListener('keydown',e=>{if(!(e.ctrlKey||e.metaKey)||e.altKey||$('army').hidden||$('sd').open||e.target.matches('input,textarea,select'))return;const k=e.key.toLowerCase();if(k==='z'&&!e.shiftKey){e.preventDefault();step(past,next,1)}else if(k==='y'||k==='z'){e.preventDefault();step(next,past,0)}});
