Object.assign(GEM,{
'Controlled Destruction':['int','Intelligence','30% more spell hit damage, but no critical hits.'],
'Rapid Casting II':['int','Intelligence','20% increased cast speed.'],
'Cold Attunement':['int','Intelligence','Adds 25% of damage as extra cold, but halves fire and lightning.'],
'Meat Shield II':['str','Strength','The minion takes 40% less damage, but also deals 40% less.'],
'Last Gasp':['int','Intelligence','The minion fights on for 4 seconds after it should die.'],
'Minion Mastery':['int','Intelligence','+1 to the level of the minion skill.'],
'Elemental Army':['int','Intelligence','+30% to all elemental resistances of the minion.'],
'Sacrificial Lamb II':['int','Intelligence','Your skills that target minions pick this one first, and it can always be detonated.'],
'Essence Harvest':['int','Intelligence','You get back 8% of your maximum mana when this minion dies.'],
'Deathmarch':['int','Intelligence','When it dies, it heals your minions nearby and removes their ailments.'],
'Shock':['dex','Dexterity','100% more chance to shock.'],
'Overamplification':['dex','Dexterity','Its shocks are 50% stronger, but they also hit you.'],
"Uruk's Smelting":['str','Strength','Rare gem. Breaks 70% more armour, and broken enemies take up to 20% more physical damage.'],
'Corrosion':['dex','Dexterity','Its poison also breaks armour.'],
"Master's Will":['int','Intelligence','Its command skill comes back 80% faster.'],
"Romira's Requital":['int','Intelligence','Rare Lineage gem. The beast takes 10% of the damage from hits meant for you, and you get life back. It has 30% less life.'],
'Hulking Minions':['int','Intelligence','The minion becomes gigantic, with more life and damage, but it costs 30% more Spirit.'],
'Culling Strike II':['dex','Dexterity','Its hits kill rare and unique enemies that are almost dead.']});
// which monsters fire several projectiles (p) or hit an area (z), from Path of Building
const PJ=new Set(@@PJ@@),AZ=new Set(@@AZ@@);
// gems players link most on poe.ninja, December 25, 2026: [players, [gem, %]...]
const PL={'Maraketh Marksman':[81,['Feeding Frenzy II',89],['Muster',73],['Rapid Attacks II',51],['Impale',44]],'Quill Crab':[41,['Multishot II',71],['Rapid Attacks II',63],['Magnified Area II',49],['Elemental Army',46]],'Bannerbearing Zealot':[108,['Last Gasp',49],['Minion Mastery',42],['Meat Shield II',37],['Magnified Area II',27]],'Bloodthief Wasp':[870,['Essence Harvest',59],['Sacrificial Lamb II',56],['Last Gasp',48]]};
const MG={'Skeletal Warrior':[3591,['Meat Shield II',37],['Sacrificial Lamb II',31],['Elemental Army',23],['Deathmarch',21]],'Skeletal Cleric':[3709,['Meat Shield II',67],['Rapid Casting II',64],['Last Gasp',55],['Minion Mastery',33]],'Skeletal Storm Mage':[2499,['Shock',89],['Feeding Frenzy II',71],['Overamplification',66],['Muster',58]],'Skeletal Brute':[1221,['Magnified Area II',61],["Master's Will",60],['Minion Mastery',48],["Tecrod's Revenge",45]],'Skeletal Sniper':[1233,['Muster',52],['Feeding Frenzy II',44],['Rapid Attacks II',38],['Multishot II',21]],'Skeletal Reaver':[919,['Muster',58],['Feeding Frenzy II',50],['Rage III',40],['Brutality II',29]],'Skeletal Frost Mage':[562,['Muster',61],['Feeding Frenzy II',49],['Rapid Casting II',42],['Minion Mastery',29]],'Skeletal Arsonist':[349,['Muster',56],['Feeding Frenzy II',44],['Multishot II',34],['Rapid Attacks II',29]],'Wolf Pack':[2066,['Rage III',62],['Rapid Attacks II',61],['Feeding Frenzy II',55],["Romira's Requital",29]],'Ravenous Swarm':[6602,["Uruk's Smelting",59],['Rapid Attacks II',53],['Rage III',42],['Corrosion',31]],'Raging Spirits':[1209,['Feeding Frenzy II',91],['Muster',64],['Fire Attunement',62],['Rapid Attacks II',51]]};
const played=x=>PL[Object.keys(PL).find(k=>x.n.startsWith(k))]||null;
// moves checked one by one with the game data after patch 1.0.1: sp = its attacks are really spells, nm = its attacks are not melee, dot = its damage is not a hit, cu = it only curses or helps
const OV={'Flame Sentry':'sp','Demon Imp':'sp','Pale Cherubim':'sp','Crawler Sentinel':'sp','Quill Crab Small':'nm','Cannon Transcendent':'nm','Burdened Wretch':'nm','Bearer of Penitence':'nm','Undertaker':'dot','Ribrattle (Freythorn)':'cu','Ribrattle Bone Pits':'cu','Vaal Embalmed Bearer':'cu'},
 NOG={sp:/^(Rage|Rapid Attacks|Heavy Swing|Impale|Minion Splash|Culling Strike)\b/,nm:/^(Rage|Heavy Swing|Minion Splash)\b/,dot:/^(Controlled Destruction|Fire Attunement|Cold Attunement|Lightning Attunement|Chaos Attunement|Heft|Impale)\b/,cu:/^(Brutality|Heft|Rapid|Rage|Heavy|Impale|Controlled|Fire Att|Cold Att|Lightning Att|Chaos Att|Feeding)/},nog=(x,g)=>!!NOG[OV[x.n]]?.test(g);
// best five for one monster. Numbers are the rough extra damage of each gem for its mix of damage types
const bestGems=x=>{
 if(x.fl.includes('m'))return{b:[['Sacrificial Lamb II','dies first'],['Essence Harvest','mana'],['Last Gasp','+4 s'],['Deathmarch','heals']],why:'Players use this one as a cheap death, so these gems help you when it dies.',alt:[]};
 if(x.t==='Utility'||x.n.startsWith('Bannerbearing')||(x.t&&!x.d))return{b:[['Last Gasp','+4 s'],['Minion Mastery','+1 level'],['Meat Shield II','safer'],['Elemental Army','safer'],...(AZ.has(x.n)?[['Magnified Area II','+45% area']]:[])],why:'It is there to help, not to kill, so these gems keep it alive and stronger.',alt:[]};
 if(!x.t&&!x.dm)return{b:[['Feeding Frenzy II','+35%'],['Muster','+28%'],['Chaos Attunement','+20%'],['Minion Mastery','+1 level'],['Last Gasp','+4 s']],why:'We do not know how it attacks, so these are gems that help any fighter.',alt:[]};
 const D=x.dm.split(', ').filter(k=>/physical|fire|cold|lightning|chaos/.test(k)),el=D.filter(k=>/fire|cold|lightning/.test(k)),ov=OV[x.n],sp=ov==='sp'||x.t==='Caster'||x.fl.includes('s'),sh={};
 // attacks are mostly physical, spells split evenly
 D.forEach(k=>{sh[k]=D.length<2?1:!sp&&D.includes('physical')?(k==='physical'?.6:.4/(D.length-1)):1/D.length});if(!D.length)sh.physical=1;
 const s=k=>sh[k]||0,ph=s('physical'),E=s('fire')+s('cold')+s('lightning'),me=!sp&&x.t==='Melee'&&ov!=='nm',hy=!sp&&x.t==='Hybrid'&&ov!=='nm',pj=PJ.has(x.n)||/ Spark$/.test(x.n),rg=!sp&&x.t==='Ranged',ar=AZ.has(x.n);
 const C=[['Feeding Frenzy II',35],['Muster',28],['Brutality II',30-50*E],['Chaos Attunement',20],['Heft',17*ph]];
 [['Fire Attunement','fire'],['Cold Attunement','cold'],['Lightning Attunement','lightning']].forEach(([g,k])=>{if(s(k)||(!el.length&&!ph))C.push([g,25-50*(E-s(k))])});
 if(sp)C.push(['Controlled Destruction',30],['Rapid Casting II',20]);else{C.push(['Rapid Attacks II',20]);if(me||hy)C.push(['Rage III',me?25:18],['Heavy Swing',(me?1:.5)*(35*ph-10-3.5*ph)])}
 if(ov==='dot')C.push(['Minion Mastery',10],['Last Gasp',8]);if(ov==='nm')C.push(['Minion Mastery',9]);C.sort((a,b)=>b[1]-a[1]);const L=C.filter(z=>!nog(x,z[0])).filter(z=>z[1]>=8).map(z=>[z[0],'+'+Math.round(z[1])+'%']),ex=[];
 if(pj&&sp)ex.push(['Wildshards II','more shots'],['Pierce III','hits all']);else if(pj&&rg)ex.push(['Multishot II','+2 shots']);
 L.splice(2,0,...ex);const b=L.slice(0,5),alt=L.slice(5,7);
 // gems for packs or for your other minions have no damage number
 if(pj&&hy)alt.push(['Multishot II','+2 shots']);if(ar)alt.push(['Magnified Area II','+45% area']);else if(me)alt.push(['Minion Splash II','for packs']);
 if(!sp&&ph>=.6)alt.push(['Impale','helps others']);for(let i=alt.length;i--;)if(nog(x,alt[i][0]))alt.splice(i,1);
 const rare=ph>=.5?["Uul-Netol's Embrace",`+${Math.round(40*ph)}%`]:s('lightning')>=.5?["Esh's Radiance",`+${Math.round(40*s('lightning'))}%`]:null;
 const wh=ov==='dot'?'Its damage burns over time and does not count as a hit, so gems for hits do nothing.':ov==='nm'?'Its attacks do not count as melee, so Rage and Heavy Swing do nothing.':sp?`It ${pj?'fires projectiles with spells':'uses spells'}, so attack gems like Rage do nothing for it.`:pj&&rg?'It shoots several projectiles, so more shots means more hits.':me?'It hits up close, so Rage and melee gems work.':rg?'It shoots from range, so melee gems do nothing for it.':'It mixes styles, so Rage only helps its melee hits.';
 const el1=el.length&&E>.3?` Its ${el.join(' and ')} damage ${b.some(z=>/Attunement/.test(z[0])&&!/Chaos/.test(z[0]))?'fits the matching Attunement gem':'makes Brutality weaker'}.`:!el.length&&ph===1?' All its damage is physical, so Brutality is great.':'';
 return{b,alt:alt.slice(0,4),rare,why:wh+el1}};
const gl2=L=>`<ul class="gl">${L.map(z=>{const m=GEM[z[0]];return `<li><button class="lk gc ${m[0]}" data-w="${esc(z[0])}" data-t="gem">${esc(z[0])}${z[1]?` <b>${z[1]}</b>`:''}<small>${m[1]}</small></button></li>`}).join('')}</ul>`;
const allGems=x=>{const g=bestGems(x),p=x.g?null:played(x);return `${x.x&&OV[x.n]!=='cu'?`<div class="gm"><b>Most damage on one target: ${nf(x.x)} DPS</b>${gl2(topG(x).g.map(z=>[z,'']))}<p>${nf(raw(x))} DPS without gems. ${dpsHow(x)}</p></div>`:''}<div class="gm"><b>Best all-round gems, best first</b>${gl2(g.b)}<p>${g.why}</p>${g.alt.length?`<b>Also good</b>${gl2(g.alt)}`:''}${g.rare?`<b>If you find it (rare Lineage gem)</b>${gl2([g.rare])}`:''}<p class="x">The % is a rough extra damage from the gem text. Muster counts 4 kinds of undead. If it dies a lot, use Feeding Frenzy I.</p></div>${p?`<div class="gm"><b>Gems players link most</b>${gl(p.slice(1),1)}</div>`:''}`};
