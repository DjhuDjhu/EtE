// ---- Helper: reads a Path of Building code and says what to fix
let hb=null,hex=false;try{hb=JSON.parse(localStorage.getItem('helper-build'))}catch(e){}
const HA={33570:'Soulless Form',28431:'Eternal Life',26085:'Necromantic Conduit',17788:'Crystalline Phylactery'},
 // 20 ranked spectre Liches read on poe.ninja, 26 December 2026
 HR={n:20,es:7459,life:1620,ehp:37322,sp:418,mv:36,cap:18,plus:14,skills:[['Pain Offering',18],['Skeletal Cleric',17],['Ravenous Swarm',17],['Convalescence',16],['Skeletal Storm Mage',16]]};
const hlv=t=>[...t.matchAll(/(?:\{range:([\d.]+)\})?\+(?:\((\d+)-(\d+)\)|(\d+)) to Level of all Minion Skills/g)].reduce((q,m)=>q+(m[4]?+m[4]:Math.round(+m[2]+(m[1]==null?.5:+m[1])*(m[3]-m[2]))),0);
async function hread(code){
 const by=Uint8Array.from(atob(code.replace(/\s/g,'').replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
 const x=new DOMParser().parseFromString(await new Response(new Blob([by]).stream().pipeThrough(new DecompressionStream('deflate'))).text(),'text/xml');
 const bd=x.querySelector('Build');if(!bd)throw 0;
 const S={};x.querySelectorAll('PlayerStat').forEach(e=>S[e.getAttribute('stat')]=+e.getAttribute('value'));
 const st=k=>k in S?(isFinite(S[k])?Math.round(S[k]):null):null,G={};
 x.querySelectorAll('Slot').forEach(s=>{const id=+s.getAttribute('itemId'),n=s.getAttribute('name');if(id&&!/Swap|Set 3|Flask|Charm/.test(n)){const i=[...x.querySelectorAll('Items > Item')].find(e=>+e.getAttribute('id')===id);if(i)G[n]=i.textContent}});
 const nd=new Set((x.querySelector('Spec')?.getAttribute('nodes')||'').split(',').map(Number));
 return{level:+bd.getAttribute('level')||0,cls:(bd.getAttribute('ascendClassName')||'').replace('None','')||bd.getAttribute('className')||'',life:st('Life'),es:st('EnergyShield'),ehp:st('TotalEHP'),sp:st('Spirit'),mv:S.EffectiveMovementSpeedMod?Math.round(S.EffectiveMovementSpeedMod*100-100):null,
  res:['Fire','Cold','Lightning','Chaos'].map(k=>st(k+'Resist')),over:['Fire','Cold','Lightning'].map(k=>st(k+'ResistOverCap')||0),ci:nd.has(56349),asc:Object.keys(HA).filter(k=>nd.has(+k)).map(k=>HA[k]),
  lv:[['Weapon 1',4],['Helmet',2],['Amulet',3]].map(([k])=>G[k]==null?null:hlv(G[k])),plus:Object.values(G).reduce((q,t)=>q+hlv(t),0),splash:/Strikes have Melee Splash/.test(Object.values(G).join('\n')),
  sk:[...x.querySelectorAll('Skill')].map(q=>[...q.querySelectorAll('Gem')].filter(g=>g.getAttribute('enabled')!=='false').map(g=>g.getAttribute('nameSpec')||'')).filter(g=>g[0]).map(g=>[g[0],g.slice(1).filter(Boolean)]),who:hb&&!hex?hb.who:null}}
const isSp=n=>/^(Summon Spectre|Spectre: )/.test(n),hname=(b,n)=>{const s=n.replace(/^Spectre: /,'');if(n==='Summon Spectre')return ALL.find(x=>x.n===b.who)||ALL.find(x=>x.n==='Subservant');return ALL.find(x=>x.n===s)||ALL.find(x=>x.n.startsWith(s))};
const hbase=g=>g.replace(/ (I|II|III|IV)$/,'');
function hgems(x,h){ // what to change in the gems of one minion
 const B=bestGems(x),top=B.b.map(z=>z[0]),good=new Set([...top,...B.alt.map(z=>z[0]),...(B.rare?[B.rare[0]]:[]),...(x.x?topG(x).g:[]),'Minion Mastery','Muster'].map(hbase)),H=h.map(hbase);
 const cast=x.t==='Caster',only=/^(Melee|Ranged)$/.test(x.t),dead=h.filter(g=>cast?/^(Rage|Rapid Attacks|Heavy Swing|Minion Splash)\b/.test(g):only&&/^(Rapid Casting|Controlled Destruction)\b/.test(g));
 const poor=h.filter(g=>!dead.includes(g)&&GEM[g]&&!good.has(hbase(g))),miss=top.filter(g=>!H.includes(hbase(g))),room=Math.max(0,5-h.length);
 return{dead,poor:poor.slice(0,miss.length),miss:miss.slice(0,Math.max(dead.length+room,Math.min(miss.length,dead.length+room+poor.length))),room}}
function hcheck(b){
 const bad=[],mid=[],ok=[],lich=b.cls==='Lich',hi=b.level>=80,f=v=>v.toLocaleString('en-US'),A=n=>b.asc.includes(n),E=['fire','cold','lightning'];
 const sp=b.sk.filter(z=>isSp(z[0])),mins=[...sp.map(z=>[hname(b,z[0]),z[1]]),...b.sk.filter(z=>/^Companion: /.test(z[0])).map(z=>[bl(z[0].slice(11)),z[1]])].filter(z=>z[0]);
 const any=sp.length||b.sk.some(z=>/^(Skeletal |Companion: |Ravenous Swarm|Wolf Pack|Raging Spirits)/.test(z[0]));
 // defence
 const low=E.map((k,i)=>[k,b.res[i],i]).filter(z=>z[1]!=null&&z[1]<75);
 if(low.length){const o=E.map((k,i)=>[k,b.over[i]]).filter(z=>z[1]>=15).sort((p,q)=>q[1]-p[1])[0];(hi||low.some(z=>z[1]<50)?bad:mid).push([`${low.map(z=>`${z[0]} ${z[1]}%`).join(', ').replace(/^./,c=>c.toUpperCase())}: too low`,`75% is the normal limit for each element. ${HR.cap} of ${HR.n} ranked Liches have all three there.`,o?`You have ${o[1]}% too much ${o[0]}. Change one ${o[0]} line on your gear to ${low.map(z=>z[0]).join(' or ')}.`:`Look for ${low.map(z=>`${75-z[1]}% ${z[0]}`).join(' and ')} on rings, belt, gloves, boots or runes. If an aura gives you this in game, ignore it.`])}
 else if(b.res[0]!=null)ok.push('Fire, cold and lightning at the limit');
 const ch=b.res[3];if(b.ci)ok.push('Immune to chaos damage');else if(ch!=null){if(ch<0||(ch<30&&hi))(ch<0?bad:mid).push([`Chaos resistance is only ${ch}%`,`Chaos damage hurts a lot at this level. Half of the ranked Liches without Chaos Inoculation have 59% or more.`,'Add chaos resistance on rings, amulet or belt, a bit at a time. 50% is a good first goal.']);else if(ch>=50)ok.push(`Chaos resistance ${ch}%`)}
 if(b.level>=88&&b.ehp!=null){if(b.ehp<20000)(b.ehp<12000?bad:mid).push([`You can die fast: ${f(b.ehp)} effective health`,`This number mixes your life, energy shield and resistances. The middle one of the ranked Liches is ${f(HR.ehp)}.`,b.es!=null&&b.es<5000?`Your energy shield (${f(b.es)}) is the weak part. 17 of ${HR.n} have more than 5,000. Look for more on body armour, helmet and shield first.`:'Fix resistances first, then look for more energy shield on body armour, helmet and shield.']);else ok.push(`${f(b.ehp)} effective health`)}
 // minion levels
 if(any){const T=[4,2,3],N=['weapon','helmet','amulet'],w=N.map((n,i)=>[n,b.lv[i]??0,T[i]]).filter(z=>z[1]<z[2]).sort((p,q)=>(q[2]-q[1])-(p[2]-p[1]));
  if(b.plus>=9||!w.length)ok.push(`+${b.plus} levels for minions on your gear`);else(b.plus<6&&hi?bad:mid).push([`Only +${b.plus} levels for your minions`,`This is the best damage line for minions. ${HR.plus} of ${HR.n} ranked Liches have +9 or more.`,`Start with the ${w[0][0]}: you have +${w[0][1]}, they have +${w[0][2]}.${w[1]?` Then the ${w[1][0]}: +${w[1][1]}, they have +${w[1][2]}.`:''} Look for "+ to Level of all Minion Skills". Check that you keep enough Spirit when you change.`])}
 // gems of each minion
 const seen=new Set();mins.forEach(([x,h])=>{const id=x.n+h;if(seen.has(id))return;seen.add(id);const beast=!!bl(x.n)&&!ALL.includes(x);
  if(lich&&h.some(g=>/^(Pure Brutality|Brutality III)$/.test(g)))bad.push([`${x.n}: remove ${h.find(g=>/^(Pure Brutality|Brutality III)$/.test(g))}`,'It stops all elemental and chaos damage. A Lich gives extra chaos damage to minions, so you lose it.','Use this one instead:',['Brutality II']]);
  if(beast){const t=topG(x).g,m=t.filter(g=>!h.map(hbase).includes(hbase(g)));if(m.length>1)mid.push([`${x.n}: other gems can do more damage`,`You use ${h.join(', ')||'no support gem'}.`,'If it is your fighter, try these:',m]);else ok.push(`${x.n} gems`);return}
  const g=hgems(x,h);
  if(g.dead.length)bad.push([`${x.n}: ${g.dead.join(' and ')} ${g.dead.length>1?'do':'does'} nothing`,x.t==='Caster'?'This spectre uses spells, and that gem is only for attacks.':'This spectre attacks, and that gem is only for spells.','Put this instead:',g.miss]);
  else if(g.miss.length&&(g.room||g.poor.length>0))mid.push([g.room&&!g.poor.length?`${x.n}: ${g.room} gem place${g.room>1?'s':''} free`:`${x.n}: better gems to try`,g.poor.length?`${g.poor.join(' and ')} ${g.poor.length>1?'give':'gives'} less damage on this spectre.`:`It has ${h.length} support gem${h.length===1?'':'s'}. It can have 5.`,g.poor.length?'Change one gem at a time and see if monsters die faster:':'Add this:',g.miss]);
  else ok.push(`${x.n} gems`)});
 if(sp.length&&!b.splash&&mins.some(z=>z[0].t==='Melee')&&!mins.some(z=>z[1].some(g=>/^Minion Splash/.test(g))))mid.push(['Your spectres hit one monster at a time',`17 of ${HR.n} ranked Liches have a belt with "Minions' Strikes have Melee Splash".`,'Get that line on your belt. Until then, this gem does the same job for packs:',['Minion Splash II']]);else if(b.splash)ok.push('Minions hit several monsters at once');
 // lich passives and usual skills
 if(lich&&any){const L=[['Necromantic Conduit',20],['Crystalline Phylactery',19],['Soulless Form',17],['Eternal Life',16]].filter(z=>!(b.ci&&z[1]<18)),m=L.filter(z=>!A(z[0]));if(m.length)(m[0][1]===20&&b.level>=60?bad:mid).push([`Lich point${m.length>1?'s':''} to look at: ${m.map(z=>z[0]).join(', ')}`,`${m.map(z=>`${z[1]} of ${HR.n} ranked Liches take ${z[0]}`).join('. ')}.`,b.level<75?'Take them when you get your next ascendancy points.':'Read them in your ascendancy tree. If you change points, do it when you can pay to go back.']);else ok.push('Lich points like the ranked players');if(b.ci)ok.push('Chaos Inoculation, also used by 2 of 20')}
 if(lich&&sp.length){const h=HR.skills.filter(z=>!b.sk.some(s=>s[0]===z[0]));if(h.length)mid.push([`${h.length} usual skill${h.length>1?'s':''} missing`,h.map(z=>`${z[0]} (${z[1]} of ${HR.n})`).join(', ')+'.',`Try ${h[0][0]} first. You do not need all of them, and some cost Spirit.`]);else ok.push('All the usual helper skills')}
 if(b.level>=65&&b.mv!=null)b.mv<20?mid.push([`You run slowly: +${b.mv}% speed`,`The middle one of the ranked Liches has +${HR.mv}%. Running away is a good defence.`,'Look for boots with 30% or 35% movement speed.']):ok.push(`+${b.mv}% movement speed`);
 return{bad,mid,ok,any,sp:sp.length,lich}}
const HEX={level:91,cls:'Lich',life:1540,es:4320,ehp:16800,sp:346,mv:15,res:[75,61,75,12],over:[4,0,31],ci:false,asc:['Necromantic Conduit','Soulless Form','Crystalline Phylactery'],lv:[3,0,2],plus:5,splash:false,sk:[['Summon Spectre',['Feeding Frenzy II','Pure Brutality','Rage III','Muster']],['Skeletal Cleric',[]],['Pain Offering',[]],['Ravenous Swarm',[]]],who:'Subservant'};
function drawHp(){
 const o=$('ho'),b=hb;$('hx').hidden=!!b&&!hex;if(!b){o.innerHTML='';return}
 let R;try{R=hcheck(b)}catch(e){o.innerHTML='';$('hm2').textContent='This build could not be checked.';return}
 const f=v=>v==null?'?':v.toLocaleString('en-US'),row=(k,L)=>`<ul class="fl ${k}">${L.map(z=>`<li><h3>${esc(z[0])}</h3><p>${esc(z[1])}</p><div class="do"><b>Do this:</b> ${esc(z[2])}${z[3]?gl2(z[3].filter(g=>GEM[g]).map(g=>[g,''])):''}</div></li>`).join('')}</ul>`;
 const T=[['Energy shield',b.es,HR.es],['Life',b.life,HR.life,b.ci],['Effective health',b.ehp,HR.ehp],['Spirit',b.sp,HR.sp],['Minion levels',b.plus,9]];
 o.innerHTML=`<div class="bh"><h2>${hex?'Example: ':''}Level ${b.level||'?'} ${esc(b.cls)}</h2>${b.sk.some(z=>z[0]==='Summon Spectre')?`<label>My spectre <select id="hw">${ALL.map(x=>x.n).sort((p,q)=>p.localeCompare(q)).map(n=>`<option${n===(b.who||'Subservant')?' selected':''}>${esc(n)}</option>`).join('')}</select></label>`:''}${hex?'':'<button id="hd">Delete my build</button>'}</div>
<div class="ts">${T.map(z=>`<div${R.any&&R.lich&&!z[3]&&z[1]!=null&&z[1]<z[2]*.6?' class="low"':''}><small>${z[0]}</small><b>${z[0]==='Minion levels'?'+':''}${f(z[1])}</b>${R.lich?`<small>ranked: ${z[0]==='Minion levels'?'+':''}${f(z[2])}</small>`:''}</div>`).join('')}</div>
${R.any?'':'<p>I found no minions in this build, so I only checked your defence.</p>'}${R.any&&!R.lich?'<p>The ranked players I compare with are all Liches. For another class, look first at resistances and gems.</p>':''}${R.lich&&b.level<85?`<p>The ranked players are level 90 to 99 and you are ${b.level}, so see their numbers as a goal for later.</p>`:''}
${R.bad.length?`<h2 class="fh k1">Fix first <span>${R.bad.length}</span></h2>${row('k1',R.bad)}`:'<h2 class="fh k3">Nothing urgent to fix</h2>'}
${R.mid.length?`<h2 class="fh k2">Good to try <span>${R.mid.length}</span></h2>${row('k2',R.mid)}`:''}
${R.ok.length?`<h2 class="fh k3">Already good <span>${R.ok.length}</span></h2><ul class="okl">${R.ok.map(t=>`<li>${esc(t)}</li>`).join('')}</ul>`:''}
<p class="src">Compared with ${HR.n} ranked Liches with spectres on <a href="https://poe.ninja/poe2/builds/conquerorsofwraeclast?class=Lich&amp;spiritgems=Spectre%3A+Plague+Harvester" target="_blank" rel="noopener">poe.ninja</a>, read on 26 December 2026. "Ranked" is their middle number. It is help, not a rule: change one thing at a time and test it.</p>`;
 const w=$('hw');if(w)w.onchange=()=>{b.who=w.value;hsave();drawHp();$('hw').focus()};
 const d=$('hd');if(d)d.onclick=()=>{hb=null;try{localStorage.removeItem('helper-build')}catch(e){}drawHp();$('hm2').textContent='Your build is deleted from this device.';$('hc').focus()}}
const hsave=()=>{if(!hex)try{localStorage.setItem('helper-build',JSON.stringify(hb))}catch(e){}};
async function hgo(){const v=$('hc').value.trim(),m=$('hm2');if(!v){m.textContent='Paste your code in the box first.';return $('hc').focus()}
 if(/^https?:/i.test(v)){m.textContent='That is a link. I need the long code: use the copy button on your poe.ninja page.';return}
 m.textContent='Reading your build.';let b;try{b=await hread(v)}catch(e){m.textContent='I cannot read this code. Copy it again and paste all of it.';return}
 hb=b;hex=false;hsave();$('hc').value='';drawHp();m.textContent='Done. Your build is saved on this device only.';$('ho').scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
$('hg').addEventListener('click',hgo);$('hc').addEventListener('paste',()=>setTimeout(()=>{if($('hc').value.length>500)hgo()},0));
$('hx').addEventListener('click',()=>{hb=JSON.parse(JSON.stringify(HEX));hex=true;drawHp();$('hm2').textContent='This is a made-up build, to show you how it works.'});
if(hb&&(!Array.isArray(hb.sk)||!Array.isArray(hb.res)||!Array.isArray(hb.asc)))hb=null;
