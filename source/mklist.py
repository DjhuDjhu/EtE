import re,json
PZ=json.load(open('/home/claude/pz.json'))
o=open('/home/claude/before7.html').read()
def cut(a,b,inc=False,frm=0):
    i=o.index(a,frm);j=o.index(b,i+len(a));return o[i:j+(len(b) if inc else 0)]
skull=cut('<svg id="skull"','</svg>',True).replace('viewBox="-5 8 355 385"','viewBox="-5 8 355 385"')
skull,_n=re.subn(r'<image [^>]*>',lambda m:open('/home/claude/eggzy/skull_lines.txt').read(),skull);assert _n==1
ALL=cut('const ALL=`','\nconst USE=')
D=cut("const W='https://poe2spectrewiki.com/';",'const $=i=>') 
D=D[:D.index('// name|Spirit|1 if')] if '// name|Spirit|1 if' in D else D
LS=cut("const H='Heft',","// poe.ninja, Conquerors") if "// poe.ninja, Conquerors" in o else cut("const H='Heft',","const N={")
N=cut("const N={","const FUEL=")
why=cut("function why(x){","\n}\n",True)
_o="if(f('m'))n.push('Players use it as a cheap death that triggers spells, not as a fighter');else if(x.u>=20&&!f('o'))y.push('Proven by ranked players');else if(!x.u)n.push('Untested: no ranked player uses it');";assert why.count(_o)==1
why=why.replace(_o,"if(f('M'))y.push('Some players also use it as a cheap death that triggers spells');");_o='if(f(\'t\'))y.push("In the wiki\'s top 10");';assert why.count(_o)==1;why=why.replace(_o,'')
q='`<span>${t}</span><i><u style="width:${(x.q[i]??0)*10}%"></u></i><b>${x.q[i]??\'?\'}</b>`';assert why.count(q)==1
why=why.replace(q,q.replace('<span>','<span tabindex="0" data-t="${"vd vl run reach att".split(" ")[i]}" class="${"kd kl ks kr ka".split(" ")[i]}">').replace('<i>','<i class="${"kd kl ks kr ka".split(" ")[i]}">').replace('<b>','<b class="${"kd kl ks kr ka".split(" ")[i]}">'))
grade=cut("const grade=x=>","const potline=")
icons=cut("// app icon: the header skull","// double-click a name")
wk=cut("const wkAt=","addEventListener('keydown',e=>{if(e.key==='Escape')wkHide()})")
import base64 as _b
fav=['<link rel="icon" type="image/png" href="data:image/png;base64,%s">'%_b.b64encode(open('/home/claude/eggzy/icon.png','rb').read()).decode()]
html='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eggzy the Exiled</title>
<meta name="theme-color" content="#0a0a0a">
<meta name="claude:search" content="Eggzy the Exiled, a helper for Path of Exile 2: price check, build check and one search for everything. Every monster you can bind as a spectre in Path of Exile 2 1.0, 795 entries with a potential grade, good and bad points, Spirit cost, damage, life, location and the share of ranked builds that use it. Search, sort and filter. Includes an army builder that mixes spectres and minions, grades the army and suggests improvements, and a tab that compares two armies. Best support gems for every spectre. Also a Beasts part with all 211 tameable beasts, a team builder and a comparison. Dark abyss look with a hand-drawn skull.">
'''+''.join(fav)+'''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@700&display=swap">
<style>
:root{color-scheme:dark;--bg:#060d0c;--rock:#0d1917;--field:#12221f;--line:#28443e;--ink:#e6efe6;--dim:#a3bab0;--glow:#86f2b5;--bone:#dccfa8;--warn:#f2b07c;--bad:#ff9d86;--t:"Grenze Gotisch",Georgia,serif}
*{box-sizing:border-box;min-width:0}[hidden]{display:none!important}
body{margin:0;background:radial-gradient(circle at 50% 120px,#12463a,#060d0c 620px) no-repeat var(--bg);color:var(--ink);font:17px/1.5 system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:var(--t);font-weight:700;line-height:1.1;margin:0}p{margin:4px 0}ul,ol{margin:6px 0;padding-left:20px}
.w{max-width:1160px;margin:auto;padding:0 max(16px,3vw)}
input,select,button{font:inherit;font-size:16px;color:var(--ink);min-height:44px;border-radius:4px;background:var(--field);border:1px solid var(--line);padding:0 12px}
button{cursor:pointer}button:hover{border-color:var(--glow)}button[aria-pressed=true]{border-color:var(--glow);color:var(--glow);font-weight:700}
:focus-visible{outline:3px solid var(--bone);outline-offset:2px}a{color:var(--glow)}
summary{cursor:pointer;min-height:44px;display:flex;align-items:center;color:var(--glow);font-weight:700}
header.w{display:flex;align-items:center;gap:26px;padding-top:24px;padding-bottom:22px}header svg{width:132px;flex:none}
h1{font-size:clamp(42px,6vw,64px);color:#f4f1de}header p{font-size:19px;max-width:56ch}
.breath{animation:br 5s ease-in-out infinite alternate}@keyframes br{from{opacity:.55}to{opacity:1}}
.bar{position:sticky;top:0;z-index:4;background:#081210;border-block:1px solid var(--line);padding:12px 0}
.bar .w{display:grid;grid-template-columns:minmax(0,1.5fr) repeat(5,minmax(0,1fr));gap:10px}.bar label{display:grid;gap:3px;font-size:15px;color:var(--dim)}.bar input,.bar select{width:100%;border-color:#5d8177}.bar select{cursor:pointer}.bar :is(input,select):hover{border-color:var(--glow)}
#cnt{color:var(--dim);margin:16px 0 10px}
#list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:start}
.s{background:var(--rock);border:1px solid var(--line);border-radius:6px;padding:14px 18px}
.s header{all:unset;display:grid;grid-template-columns:46px minmax(0,1fr) auto;gap:0 14px;align-items:start}
.gr{text-align:center;font:700 52px/46px var(--t);color:var(--ink)}.gS{color:var(--glow);text-shadow:0 0 16px #2fae7c}.gA{color:var(--glow)}.gB{color:var(--bone)}.gD{color:var(--bad)}
h3{font-size:24px}h3 .lk{font:inherit}.loc{color:var(--bone);font-weight:700;margin:0;line-height:1.3}
.c{text-align:right;color:var(--dim);line-height:1.2;font-size:15px}.c b{display:block;font:700 30px/1 var(--t);color:var(--glow)}
.use{display:flex;flex-wrap:wrap;gap:2px 22px;margin:10px 0 2px}.use b{font-size:19px}.x{color:var(--dim);font-size:16px}
.ac{display:flex;flex-wrap:wrap}.ac details[open]{flex-basis:100%}
.ac{gap:10px;margin-top:12px;align-items:flex-start;justify-content:flex-start}.ac details{flex:1 1 230px}.ac summary,.hv{min-height:48px;border-radius:6px;font-weight:700;font-size:17px}
.ac summary{list-style:none;justify-content:space-between;gap:12px;padding:0 16px;background:#1b4a3a;border:1px solid var(--glow);color:#eafff3}.ac summary::-webkit-details-marker{display:none}
.ac summary:hover{background:#256350}.ac summary::after{content:"";width:9px;height:9px;flex:none;border:solid var(--glow);border-width:0 3px 3px 0;transform:translateY(-3px) rotate(45deg)}
.ac details[open] summary{background:var(--glow);color:#04211a;margin-bottom:14px}.ac details[open] summary::after{border-color:#04211a;transform:translateY(3px) rotate(225deg)}
.hv{display:flex;align-items:center;gap:10px;padding:0 16px;border-color:#5d8177}.hv::before{content:"";width:20px;height:20px;flex:none;border:2px solid var(--dim);border-radius:4px;font:700 16px/17px sans-serif;text-align:center}
.hv[aria-pressed=true]{background:var(--bone);border-color:var(--bone);color:#1d1a0c}.hv[aria-pressed=true]::before{content:"\\2713";border-color:#1d1a0c}
.lk{font:inherit;min-height:0;padding:0;border:0;background:none;color:inherit;text-align:left;text-decoration:underline;text-decoration-color:var(--glow);text-decoration-thickness:2px;text-underline-offset:4px}.lk:hover{color:var(--glow)}
.gl{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:8px 0 12px}.gl .lk{min-height:44px;padding:0 12px;border:1px solid var(--line);border-radius:6px;background:var(--field);text-decoration:none;font-size:16px}.gl .lk:hover{border-color:var(--glow)}.gl b{color:var(--glow);margin-left:6px}
.kd{--k:#ffa35c}.kl{--k:#ff7d86}.ks{--k:#ffe07a}.kr{--k:#7cc4ff}.ka{--k:#d3a2ff}.ku{--k:var(--bone)}
.st{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 18px;margin:10px 0 8px}.st>div{color:var(--k);font-weight:700;font-size:16px;line-height:1.2}.st b{font-size:22px;margin-right:4px}.st i{display:block;height:8px;border-radius:4px;background:#04110e;margin-top:5px;overflow:hidden}.st u{display:block;height:100%;background:var(--k)}
.use .ku b{color:var(--k)}
.ch{display:flex;flex-wrap:wrap;gap:3px 14px;font-size:16px;color:var(--dim)}.ch b{color:var(--k)}.ch b::before{content:"";display:inline-block;width:10px;height:10px;border-radius:50%;background:var(--k);margin-right:6px}
.physical{--k:#e2cda4}.fire{--k:#ff8a5c}.cold{--k:#7fd0ff}.lightning{--k:#ffe45e}.chaos{--k:#e08bff}.poison{--k:#a5e05c}.bleed{--k:#ff7a7a}
.pb span,.pb b{color:var(--k)}
.str{--k:#ff7a6b}.dex{--k:#8fe06a}.int{--k:#86b4ff}
.gl .gc{border-color:color-mix(in srgb,var(--k) 55%,#12221f);color:var(--k);font-weight:700;line-height:1.25;padding:5px 12px}.gl .gc:hover{border-color:var(--k);color:var(--k)}.gl .gc b{color:var(--ink)}.gl .gc small{display:block;font-size:14px;font-weight:400;color:var(--dim)}
#wk>div{padding:6px 0;max-width:300px}#wkt{margin:0 0 2px;font-size:15px;line-height:1.35;color:var(--ink)}
[data-t]{cursor:help}#tip{position:fixed;z-index:10;width:max-content;max-width:min(320px,calc(100vw - 16px));background:#17302a;border:1px solid var(--glow);border-radius:6px;padding:10px 14px;font-size:16px;line-height:1.4;pointer-events:none;box-shadow:0 8px 24px #000d}#tip b{display:block;color:var(--glow);font-size:17px}
.pb [data-t]{text-decoration:underline dotted 1px;text-underline-offset:4px}
.pb{display:grid;grid-template-columns:minmax(0,1fr) 110px 28px;gap:2px 10px;align-items:center;font-size:16px;margin:4px 0 8px}.pb i{height:8px;background:#04110e;border-radius:4px;overflow:hidden}.pb i u{display:block;height:100%;background:var(--k)}.pb b{text-align:right}
.pr{list-style:none;padding:0;font-size:16px}.pr li{padding:2px 0 2px 22px;position:relative}.pr li::before{position:absolute;left:0;font-weight:700}.pr .y::before{content:"+";color:var(--glow)}.pr .x::before{content:"−";color:var(--bad)}
.gm{border-top:1px solid var(--line);margin-top:10px;padding-top:10px}.warn{color:var(--warn)}
#more{display:block;margin:20px auto;min-height:52px;padding:0 30px;font-weight:700;background:#1b4a3a;border-color:var(--glow);border-radius:6px}
footer{margin-top:40px;padding:20px 0 40px;background:#0a1513;border-top:1px solid var(--line);color:var(--dim)}footer h2{font-size:26px;color:var(--bone);margin-bottom:6px}footer .w{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 44px}
#wk{position:fixed;z-index:9;display:flex;gap:6px;align-items:center;max-width:calc(100vw - 16px);background:var(--rock);border:1px solid var(--glow);border-radius:6px;padding:4px 4px 4px 14px;box-shadow:0 6px 20px #000c}#wk a{font-weight:700}#wk button{min-width:40px;padding:0;border-color:transparent;background:none}
@media(max-width:960px){.bar .w{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:760px){.bar{position:static}#list,footer .w{grid-template-columns:minmax(0,1fr)}}
@media(max-width:520px){.bar .w{grid-template-columns:repeat(2,minmax(0,1fr))}header.w{gap:14px}header svg{width:88px}header p{font-size:17px}.s{padding:14px}}
@@ARMYCSS@@@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style></head><body>
'''+open('/home/claude/parts/intro.html').read()+'''<header class="w"><a href="#home" class="egh" aria-hidden="true" tabindex="-1"><span class="eg"><i></i><i></i><i></i></span></a><div class="olds" aria-hidden="true">'''+skull+''''''+open('/home/claude/parts/beast.svg').read().strip().replace('id="by"','id="bh"').replace('#by','#bh')+'''</div><div><h1><a href="#home">Eggzy the Exiled</a></h1><p id="sub">Every monster you can bind in Path of Exile 2, with a grade, its good and bad points, and how many builds use it. Then mix them into an army and see how strong it is.</p></div><nav class="mode" aria-label="Main parts"><a href="#home" id="hm" aria-label="Home" title="Home"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M4 11l8-7 8 7M6 10v10h4v-6h4v6h4V10"/></svg></a><a href="#lists" id="mol"><i class="ni nil"></i>Lists</a><a href="#helper" id="moh"><i class="ni nih"></i>Helper</a></nav></header>
<div class="w kind" id="kd"><nav id="nvk" aria-label="Lists"><a href="#list-all" id="mos"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 11a7 7 0 0 1 14 0v4l-3 1v4H8v-4l-3-1z"/><circle cx="9.5" cy="11.5" r="1"/><circle cx="14.5" cy="11.5" r="1"/></svg>Spectres</a><a href="#beasts" id="mob"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="currentColor"><ellipse cx="6" cy="11" rx="2" ry="2.7"/><ellipse cx="10" cy="6.5" rx="2" ry="2.8"/><ellipse cx="14.4" cy="6.5" rx="2" ry="2.8"/><ellipse cx="18.3" cy="11" rx="2" ry="2.7"/><path d="M12.2 11.5c-3 0-5.4 3.200-5.400 5.600 0 1.700 1.300 2.600 2.700 2.600 1 0 1.700-.5 2.700-.5s1.700.5 2.700.5c1.400 0 2.700-.9 2.700-2.600 0-2.400-2.400-5.600-5.400-5.600z"/></svg>Beasts</a></nav><nav class="tabs" id="nvs" aria-label="Spectre pages"><a href="#list-all">Spectre list</a><a href="#army">Army builder</a><a href="#compare">Compare</a></nav><nav class="tabs" id="nvb" aria-label="Beast pages" hidden><a href="#beasts">Beast list</a><a href="#team">Team builder</a><a href="#beast-compare">Compare</a></nav></div>
<div class="bar" id="lbar"><div class="w">
<label for="q">Search<input id="q" type="search" placeholder="Name, area or damage"></label>
<label for="so">Sort by<select id="so"><option value="p">Potential</option><option value="u">Most used</option><option value="x">DPS with gems</option><option value="y">DPS per Spirit</option><option value="d">Damage each</option><option value="l">Life each</option><option value="c">Cheapest</option><option value="n">Name</option></select></label>
<label for="ap">Found in<select id="ap"><option value="">Anywhere</option><option value="1">Act 1</option><option value="2">Act 2</option><option value="3">Act 3</option><option value="4">Act 4</option><option value="5">Act 5</option><option value="6">Act 6</option><option value="9">Maps and special areas</option><option value="0">No known place</option></select></label>
<label for="ty">Fights as<select id="ty"><option value="">Any</option><option>Melee</option><option>Ranged</option><option>Caster</option><option>Hybrid</option><option>Utility</option></select></label>
<label for="fa">Family<select id="fa"><option value="">Any</option><option>Beast</option><option>Construct</option><option>Demon</option><option>Humanoid</option><option>Undead</option></select></label>
<label for="sh">Show<select id="sh"><option value="">All spectres</option><option value="y">Used by 20 players or more</option><option value="n">Used by fewer than 20</option><option value="g">With gems from players or the wiki</option><option value="b">The ones I have</option></select></label>
</div></div>
<main class="w" id="lmain"><p id="cnt" role="status"></p><div class="thd" id="thl"></div><div id="list"></div><button id="more" hidden></button></main>
<div id="wk" role="dialog" aria-label="Look up on the wiki" hidden><div><p id="wkt"></p><a id="wka" target="_blank" rel="noopener"></a></div><button id="wkx" aria-label="Close">×</button></div>
@@ARMYHTML@@<div id="tip" role="tooltip" hidden></div>
<footer><div class="w">
<div class="fb"><h2>What the beast grade means</h2><p>The score adds up damage per second (42%), life (20%), running speed (15%), reach (11%), attack speed and value for Spirit. How many people play a beast gives no points. You only have one or two beasts, so raw power counts more than for spectres.</p><p>It is an estimate. The modifiers of the beast you catch can change it a lot.</p></div>
<div class="fb"><h2>What the beast numbers mean</h2><p>Life and DPS are for gem level 20, without gear or passives. DPS is on one enemy with the 5 best damage gems, from the skills in Path of Building when it has them. A ~ means there is no attack data, so it is rough.</p><p>For the ape bosses, critical hits are counted. For some other bosses, their extra damage is counted. Bleeding, poison and blood stacks are not.</p></div>
<div class="fb"><h2>Beast sources</h2><p><a href="https://exiledb.com/best/companions">ExileDB</a> for the list and Spirit, <a href="https://www.poe2wiki.net/wiki/The_Natural_Order">PoE 2 Wiki</a> for boss beasts, <a href="https://raiddex.com/en/path-of-exile-2/guides/tame-beast">RaidDex</a> for taming, <a href="https://pathofmuffins.com/companions">Path of Muffins</a> for places, <a href="https://poe2db.tw/us/Tame_Beast">PoE2DB</a> for gems, and <a href="https://poe.ninja/poe2/builds/conquerorsofwraeclast">poe.ninja</a>: 124,026 characters, 2,201 of them Spirit Walkers, December 25, 2026. Not affiliated with Grinding Gear Games.</p></div>
<div class="fs"><h2>What the grade means</h2><p>S is excellent, D is weak. The score out of 100 adds up damage per second for the Spirit (46%), running speed (18%), reach (range, area, leaps, flying, 16%), life for the Spirit (12%) and big hits (8%). It uses only the numbers of the game: how many people play a spectre gives no points, so a hidden gem can be first. Ones the wiki found weak or bugged lose points.</p><p>It is an estimate, not a measured result. Some monsters have only a rough damage number (~), so test them in the game: they can be better or worse.</p></div>
<div class="fs"><h2>What the numbers mean</h2><p>Spirit is the base cost at patch 1.0, before support gems and efficiency. "About" means it was worked out from the 1.0 price change, so check it in the game.</p><p>Damage and life compare with a normal monster of the same level. Weapon versions of one monster are listed separately.</p><p>Use on builds comes from 124,037 characters at level 90 and up on poe.ninja, December 25, 2026, of which 2,220 are Liches.</p></div>
<div class="fs"><h2>How the army grade works</h2><p>All-round: damage for your Spirit counts for 34%, survival 18%, speed and reach 17%, teamwork 13% and spectre quality 18%. Bosses, Maps and Stay alive change these numbers. The game gives: 7% for each kind of undead with Muster, 20% from shock, 25% from broken armour. My own guesses: about 8 melee minions have place around one enemy, slow ones hit less often, and armour takes more from small hits. Skeleton costs and damage are for gem level 20. Mage damage and Wolf Pack numbers are rough, and support gems and gear are not counted.</p></div>
<div class="fs"><h2>How the best gems are chosen</h2><p>The app reads each gem's text and works out how much damage it adds for that monster: its damage types, attacks or spells, melee or range, and projectiles. Then the strongest five are shown. It is an estimate, checked against the gems ranked players link.</p></div>
<div class="fs"><h2>What the DPS means</h2><p>Damage per second on one enemy, at gem level 20 with the 5 best damage gems and 4 kinds of undead for Muster. It uses the damage, attack speed and special moves of each monster from Path of Building. Gear, passives, curses and enemy armour are not counted, so your real number is much higher. Use it to compare, not as an exact value.</p><p>Spectre spells are lowered by 55% for patch 1.0. Moves that hit many times or leave burning ground can do more than shown.</p></div>
<div class="ft0"><h2>Tips</h2><p>Put your cursor on any stat, or tap it on a phone, to see what it means.</p><p>Support gems have the colour of their attribute: red for Strength, green for Dexterity, blue for Intelligence. Press an underlined name or a gem to look it up on the community PoE2 wiki. Tick "I have it" to keep track of the ones you bound.</p></div>
<div class="fs"><h2>Sources</h2><p><a href="https://exiledb.com/best/spectres">ExileDB</a> and <a href="https://poe2spectrewiki.com/all-spectres-cost-type-and-locations/">POE2 Spectre Wiki</a> for the list, <a href="https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2">Path of Building</a> and <a href="https://poe2db.tw/us/Bind_Spectre">PoE2DB</a> for speed and reach, <a href="https://poe.ninja/poe2/builds/conquerorsofwraeclast">poe.ninja</a> for player numbers. Not affiliated with Grinding Gear Games.</p></div>
</div></footer>
<script>{
'''+D+'''// name|Spirit|1 if the cost is worked out|damage %|life %|fights as|damage|family|places|acts, 9 = maps or special|b = bugged, w = not on the wiki's list|potential 0-100|damage/life/speed/reach/attack out of 10|run speed 0-4|attack seconds|traits|players|Liches
'''+ALL+'''
const BUILDS=124037,LICHES=2220;
'''+LS+N+grade+why+'''
const $=i=>document.getElementById(i),esc=v=>String(v).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
// the 15 with support gem advice, matched to their row in the full list
const ALIAS={'Vaal Guard (grenade)':'Vaal Guard - grenade','Chaos / Powered Zealot (Spark)':'Chaos Zealot Spark'};
D.forEach(d=>{const n=ALIAS[d.n]||d.n,x=ALL.find(z=>z.n===n);if(x)x.g=d;if(d.n.startsWith('Chaos /')){const y=ALL.find(z=>z.n==='Powered Zealot Spark');if(y)y.g=d}});
let have=[];
try{const a=JSON.parse(localStorage.getItem('spectres-have')),b=JSON.parse(localStorage.getItem('spectres1'));have=a||(b?.got||[]).map(n=>ALIAS[n]||n)}catch(e){}
// gem: [attribute colour, attribute, what it does]
const GEM={
"Concentrated Area":["int","Intelligence","30% more area damage, but the area is half as big."],
"Uruk's Smelting":["str","Strength","Stronger Armour Break. Each full break makes the enemy take 5% more physical damage, up to 20%."],
"Corrosion":["dex","Dexterity","Its poison also breaks armour."],
"Overabundance II":["dex","Dexterity","One more at the same time, but it lasts 40% less."],
"Physical Mastery":["int","Intelligence","+1 level for a physical skill."],
"Shock":["dex","Dexterity","Its hits shock more easily."],
"Overamplification":["dex","Dexterity","Stronger shocks, but they come back to the caster too."],
"Elemental Penetration":["int","Intelligence","Its hits ignore 30% of elemental resistances."],
"Rapid Casting II":["int","Intelligence","20% faster casting."],
"Meat Shield II":["str","Strength","The minion takes 40% less damage, but deals 40% less."],
"Last Gasp":["int","Intelligence","The minion keeps fighting 4 seconds after it should die."],
"Minion Mastery":["int","Intelligence","+1 level for a minion skill."],
"Deathmarch":["int","Intelligence","When it dies, minions near it get 25% of their life back."],
"Danse Macabre":["int","Intelligence","30% stronger offering, but it uses one more skeleton."],
"Sacrificial Offering":["int","Intelligence","30% stronger offering, but it takes 15% of your life."],
"Prolonged Duration II":["str","Strength","Lasts 35% longer."],
"Elemental Army":["int","Intelligence","+30% elemental resistances for the minion."],
"Expanse":["int","Intelligence","Area twice as large, but with an 8 second cooldown."],
"Efficiency II":["str","Strength","Costs 40% less mana."],
"Heightened Curse":["int","Intelligence","25% stronger curse."],
"Cursed Ground":["int","Intelligence","Leaves an area that curses everything inside."],
"Ritualistic Curse":["int","Intelligence","50% larger curse area, but a bit slower."],
"Chaos Mastery":["int","Intelligence","+1 level for a chaos skill."],
"Cooldown Recovery II":["dex","Dexterity","Its cooldown comes back 40% faster."],
"Second Wind III":["dex","Dexterity","More uses, but a slower cooldown. It also gives life back."],
"Uhtred's Constellation":["dex","Dexterity","+2 uses, but the cooldown is 50% slower. Lineage gem."],
"Sacrificial Lamb I":["int","Intelligence","Your offerings pick this minion first."],
"Sacrificial Lamb II":["int","Intelligence","Your offerings pick this minion first."],
"Hulking Minions":["int","Intelligence","Bigger, with more life and damage, but costs much more Spirit."],
"Romira's Requital":["int","Intelligence","The companion takes part of your damage, and you get life back from it."],
"Master's Will":["int","Intelligence","Command skills come back 80% faster. Lineage gem."],
"Dialla's Desire":["int","Intelligence","+1 level and more quality for the skill."],
'Feeding Frenzy I':['int','Intelligence','30% more damage, but the minion takes 20% more.'],
'Feeding Frenzy II':['int','Intelligence','35% more damage, but the minion takes 30% more.'],
'Feeding Frenzy':['int','Intelligence','30 to 35% more damage, but the minion takes 20 to 30% more.'],
'Muster':['int','Intelligence','Undead minions deal 7% more damage for each different type of reviving undead you have.'],
'Rage III':['str','Strength','Melee hits build 5 Rage, which raises attack damage. Also 10% attack speed until Rage is full.'],
'Rage':['str','Strength','Melee hits build Rage, which raises attack damage.'],
'Execute III':['str','Strength','30% more hit damage against enemies on low life.'],
'Brutality II':['str','Strength','Adds 30% of damage as extra physical, but halves elemental damage.'],
'Brutality III':['str','Strength','Not in the 1.0 gem list any more. Pure Brutality is the closest one, but avoid it on a Lich.'],
'Pure Brutality':['str','Strength','30% more physical damage, but no elemental or chaos damage at all. Avoid it on a Lich.'],
'Heft':['str','Strength','30% more maximum physical hit damage.'],
'Impale':['dex','Dexterity','Its hits impale enemies, so hits from your other minions do extra physical damage.'],
'Heavy Swing':['str','Strength','35% more melee physical damage, but 10% less attack speed.'],
'Fire Attunement':['str','Strength','Adds 25% of damage as extra fire, but halves cold and lightning.'],
'Infernal Legion II':['str','Strength','Ignites enemies close to the minion, but burns 10% of its own life each second.'],
'Lightning Attunement':['dex','Dexterity','Adds 25% of damage as extra lightning, but halves cold and fire.'],
'Chaos Attunement':['int','Intelligence','Adds 20% of damage as extra chaos.'],
"Esh's Radiance":['int','Intelligence','Adds 40% of lightning damage as extra chaos, and chaos hits help to shock.'],
"Uul-Netol's Embrace":['str','Strength','Adds 40% of physical damage as extra chaos, and chaos damage breaks armour.'],
'Minion Splash II':['str','Strength','Melee strikes also hit enemies nearby, with 20% more area.'],
'Minion Splash':['str','Strength','Melee strikes also hit enemies nearby.'],
'Magnified Area II':['int','Intelligence','45% bigger area of effect.'],
'Multishot II':['dex','Dexterity','Fires 2 more projectiles, but with 25% less damage and 20% less speed.'],
'Pierce III':['dex','Dexterity','Projectiles go through every enemy, but lose 20% damage for each one.'],
'Wildshards II':['int','Intelligence','25% chance to fire 8 more projectiles in a circle.'],
'Projectile Acceleration':['dex','Dexterity','40% increased projectile speed.'],
'Projectile Acceleration II':['dex','Dexterity','Called Phasing since 1.0. Faster projectiles that fly past enemies close to the minion.'],
'Rapid Attacks II':['dex','Dexterity','20% increased attack speed.'],
"Tecrod's Revenge":['int','Intelligence','The minion keeps fighting for up to 20 seconds after it should die, with 40% increased attack speed.']};
const gl=(L,pct)=>`<ul class="gl">${L.flatMap(z=>pct?[z]:z.split(/,\\s*|\\s+or\\s+/).map(q=>[q])).map(z=>{const m=GEM[z[0]];return `<li><button class="lk${m?' gc '+m[0]:''}" data-w="${esc(z[0])}"${m?` data-t="gem"`:''}>${z[0]}${z[1]?` <b>${z[1]}%</b>`:''}${m?`<small>${m[1]}</small>`:''}</button></li>`}).join('')}</ul>`;
const gems=d=>{const k=N[d.n]?.[1]?N[d.n].slice(1):null;return `<div class="gm">${k?`<b>Gems players link most</b>${gl(k,1)}`:''}<b>${k?'Gems the wiki suggests':'Support gems, best first'}</b>${gl(d.s)}${LS[d.n]?`<b>If you play Lich</b>${gl(LS[d.n])}`:''}<p>${d.why}</p>${d.w?`<p class="warn">${d.w}</p>`:''}</div>`};
@@GEMJS@@
@@DPSJS@@
let shown=40,open=new Set();
function draw(){
 const q=$('q').value.trim().toLowerCase(),k=$('so').value,pl=$('ap').value,sh=$('sh').value;
 const L=ALL.filter(x=>(!q||(x.n+' '+x.loc+' '+x.dm+' '+x.t).toLowerCase().includes(q))&&(!pl||(pl==='0'?!x.loc:x.act.includes(pl)))&&(!$('ty').value||x.t===$('ty').value)&&(!$('fa').value||x.f===$('fa').value)&&(!sh||(sh==='y'?x.u>=20:sh==='n'?x.u<20:sh==='g'?x.g||played(x):have.includes(x.n))));
 // monsters nobody can find go last
 L.sort((a,b)=>(!a.loc-!b.loc)||(k==='n'?a.n.localeCompare(b.n):k==='c'?a.c-b.c||b.d-a.d:b[k]-a[k])||b.p-a.p||a.n.localeCompare(b.n));
 $('cnt').textContent=L.length?`${L.length===ALL.length?ALL.length+' spectres':`${L.length} of ${ALL.length} spectres`}${have.length?`. You have ${have.length}.`:''}`:sh==='b'?'You have not marked any spectre yet. Press "I have it" on one.':'No spectre matches. Clear the search or change a filter.';
 $('list').innerHTML=L.slice(0,shown).map(x=>{const g=grade(x),h=have.includes(x.n),n=esc(x.n);return `<article class="s" data-i="${ALL.indexOf(x)}"><header><span class="gr g${g[0]}" data-t="grade" role="img" aria-label="Grade: ${g[1]}">${g[0]}</span><div><h3><button class="lk" data-w="${n}">${n}</button></h3><p class="loc">${x.loc||'No known place'}</p></div><div class="c" data-t="spirit"><b>${x.c}</b>${x.e?'Spirit (about)':'Spirit'}</div></header>
<div class="use"><span data-t="grade">${x.fl.includes('m')?`<b>${g[1]}</b>, cheap death`:`<b>${x.p}</b>/100, ${g[1].toLowerCase()}`}</span><span class="ku" data-t="builds"><b>${x.u?pc(x.u,BUILDS).replace('under ','&lt;'):'0%'}</b> of builds</span>${x.lu?`<span class="ku" data-t="liches"><b>${pc(x.lu,LICHES).replace('under ','&lt;')}</b> of Liches</span>`:''}</div>
<div class="st"><div class="kd" data-t="damage"><b>${x.d}%</b>damage<i><u style="width:${Math.min(100,x.d/4)}%"></u></i></div><div class="kl" data-t="life"><b>${x.l}%</b>life<i><u style="width:${Math.min(100,x.l/4)}%"></u></i></div>${x.x?`<div class="kx" data-t="dps"><b>${nq(x)}</b>DPS with gems<i><u style="width:${Math.min(100,x.x/30)}%"></u></i></div><div class="kx" data-t="dpsS"><b>${x.y.toFixed(1)}</b>DPS per Spirit<i><u style="width:${Math.min(100,x.y/.6)}%"></u></i></div>`:''}</div>
<div class="ch">${x.dm.split(', ').filter(Boolean).map(t=>`<b class="${t}" data-t="${t}">${t[0].toUpperCase()+t.slice(1)}</b>`).join('')}${x.f?`<span data-t="family">${x.f}</span>`:''}${x.t?`<span data-t="${x.t}">${x.t}</span>`:''}${x.f||x.t?'':'<span>Type not known</span>'}</div>
<div class="ac"><details data-n="${n}"${open.has(x.n)?' open':''}><summary>Good, bad and gems</summary>${cbtn(x,'s')}${why(x)}${x.u?`<p class="x">${x.u.toLocaleString('en-US')} ranked player${x.u>1?'s':''}${x.fl.includes('o')?', all versions together':''}.</p>`:''}${allGems(x)}${x.g?gems(x.g):''}</details><button class="hv" data-h="${n}" aria-pressed="${h}">I have it</button><button class="addb" data-ad="${n}">${army.some(z=>z[0]===x.n&&z[1])?`Army: ${army.find(z=>z[0]===x.n)[1]}`:"+ Army"}</button></div></article>`}).join('');
 $('more').hidden=L.length<=shown;$('more').textContent=`Show more (${L.length-shown} left)`;
}
['q','so','ap','ty','fa','sh'].forEach(i=>$(i).addEventListener('input',()=>{shown=40;draw()}));
$('more').addEventListener('click',()=>{const n=shown;shown+=60;draw();const h=$('list').children[n]?.querySelector('h3');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}});
$('list').addEventListener('toggle',e=>{const n=e.target.dataset?.n;if(n)e.target.open?open.add(n):open.delete(n)},true);
$('list').addEventListener('click',e=>{const b=e.target.closest('[data-h]');if(!b)return;const n=b.dataset.h;have=have.includes(n)?have.filter(z=>z!==n):[...have,n];try{localStorage.setItem('spectres-have',JSON.stringify(have))}catch(e){}
 if($('sh').value==='b')draw();else{b.setAttribute('aria-pressed',have.includes(n));$('cnt').textContent=$('cnt').textContent.replace(/\\. You have \\d+\\./,'')+(have.length?`. You have ${have.length}.`:'')}});
'''+icons.replace("document.querySelector('header image')","document.querySelector('#skull image')")+'''// explanation of a stat, shown under the cursor (or on tap / keyboard focus)
const RUN=['very slow','slow','medium','fast','very fast'];
const TIP={
 part:(x,e)=>[PART[e.dataset.p][0],PART[e.dataset.p][2]],
 gem:(x,e)=>[e.dataset.w,`${GEM[e.dataset.w][1]} gem. ${GEM[e.dataset.w][2]}`],
 grade:x=>['Potential',x.fl.includes('m')?'Players use this one as a cheap death that triggers spells, so it has no fighter grade.':`${x.p} out of 100. S is 80 or more, A 72, B 62, C 50, and D is below that. It is an estimate from game data, player use and wiki tests.`],
 spirit:x=>['Spirit cost',`Each one takes ${x.c} of your Spirit, before support gems and efficiency.${x.e?' This price was worked out from the 1.0 change, so check it in the game.':''}`],
 builds:x=>['Used in builds',x.u?`${x.u.toLocaleString('en-US')} of the ${x.be?'124,026':'124,037'} characters at level 90 and up on poe.ninja use it.${x.fl.includes('o')?' All versions of this monster are counted together.':''}`:'No character at level 90 and up on poe.ninja uses it. It may still be good, but it is untested.'],
 liches:x=>['Used by Liches',`${x.lu} of the 2,220 ranked Liches use${x.lu===1?'s':''} it.${x.fl.includes('o')?' All versions are counted together.':''}`],
 damage:x=>['Damage',`Its hits do ${x.d}% of the damage of a normal monster of the same level. 200% means twice as hard. Special skills can do more or less.`],
 dps:x=>['Potential DPS',`About ${nf(x.x)} damage per second on one target with 5 gems, or ${nf(raw(x))} without gems. Gem level 20, no gear. ${dpsHow(x)}`],
 dpsS:x=>['DPS per Spirit',`${nf(x.x)} DPS for ${x.c} Spirit. The best way to compare a cheap spectre with an expensive one.`],
 life:x=>['Life',`It has ${x.l}% of the life of a normal monster of the same level. More life means it dies less often.`],
 physical:()=>['Physical damage',"The enemy's armour makes these hits weaker."],
 fire:()=>['Fire damage','Lowered by fire resistance. Can ignite, which burns the enemy over time.'],
 cold:()=>['Cold damage','Lowered by cold resistance. Can slow enemies with chill, or freeze them.'],
 lightning:()=>['Lightning damage','Lowered by lightning resistance. Can shock, so the enemy takes more damage.'],
 chaos:()=>['Chaos damage','Lowered by chaos resistance. Armour does not stop it.'],
 poison:()=>['Poison','Deals damage over time after the hit.'],
 bleed:()=>['Bleeding','Deals physical damage over time, and hurts more while the enemy moves.'],
 family:x=>['Family: '+x.f,'Some bonuses only work on one family, for example gear that makes Undead minions cheaper.'],
 Melee:()=>['Melee','It must get close to hit, so running speed and leaps matter a lot.'],
 Ranged:()=>['Ranged','It attacks from a distance, so it is safer and starts hitting sooner.'],
 Caster:()=>['Caster','It uses spells. Spectre spells lost about 55% of their damage at gem level 20 in patch 1.0.'],
 Hybrid:()=>['Hybrid','It mixes two styles, such as melee with ranged attacks or spells.'],
 Utility:()=>['Utility','It mostly helps you or weakens enemies. Its grade does not measure that help.'],
 vd:()=>['Damage for Spirit','How much damage you get for the Spirit you pay. 10 is the best value.'],
 vl:()=>['Life for Spirit','How much life you get for the Spirit you pay. 10 is the best value.'],
 run:x=>['Running speed',x.sp<0?'Not known for this monster.':`Its top speed is ${RUN[x.sp]}. Fast spectres keep up with you and reach enemies sooner.`],
 reach:()=>['Reach','How easily it hits enemies. Range, area hits, projectiles, leaps and flying all add points.'],
 att:x=>['Attack speed',`${x.at?`It attacks about every ${x.at} seconds. `:''}Faster attacks trigger on-hit effects more often.`]};
let tipOn=null;
const tipHide=()=>{$('tip').hidden=true;tipOn=null};
const tipShow=e=>{const c=e.closest('article');if(!TIP[e.dataset.t]||(!c&&e.dataset.t!=='part'&&!e.closest('#help')))return;const [h,t]=TIP[e.dataset.t](c&&(c.dataset.bi?BE[c.dataset.bi]:ALL[c.dataset.i]),e),k=$('tip');tipOn=e;k.innerHTML=`<b>${h}</b>${t}`;k.hidden=false;const r=e.getBoundingClientRect(),q=k.getBoundingClientRect();k.style.left=Math.max(8,Math.min(r.left,innerWidth-q.width-8))+'px';k.style.top=(r.bottom+q.height+14>innerHeight?r.top-q.height-8:r.bottom+8)+'px'};
['list','res','cmp','blist','help'].forEach(id=>$(id).addEventListener('pointerover',e=>{if(e.pointerType==='touch')return;const t=e.target.closest('[data-t]');if(t!==tipOn)t?tipShow(t):tipHide()}));
['list','res','cmp','blist','help'].forEach(id=>$(id).addEventListener('pointerleave',e=>{if(e.pointerType!=='touch')tipHide()}));
['list','res','cmp','blist','help'].forEach(id=>$(id).addEventListener('focusin',e=>{const t=e.target.closest('[data-t]');if(t)tipShow(t)}));['list','res','cmp','blist','help'].forEach(id=>$(id).addEventListener('focusout',tipHide));
document.addEventListener('click',e=>{const t=e.target.closest('#list [data-t],#res [data-t],#cmp [data-t],#blist [data-t],#help [data-t]');t&&!t.dataset.w?tipShow(t):tipHide()});
addEventListener('scroll',tipHide,{passive:true});addEventListener('keydown',e=>{if(e.key==='Escape')tipHide()});
@@TIPGLOBAL@@// names and gems open a small box with the wiki link
const wkHide=()=>{$('wk').hidden=true};
document.addEventListener('click',e=>{if(e.target.closest('#wk'))return;const b=e.target.closest('[data-w]');if(!b)return wkHide();const n=b.dataset.w.replace(/ - .*$/,'').replace(/\\s*\\(.*?\\)/g,'');$('wka').href='https://www.poe2wiki.net/index.php?search='+encodeURIComponent(n);$('wka').textContent=`Open ${n} on the wiki`;const gm=GEM[b.dataset.w];$('wkt').hidden=!gm;$('wkt').textContent=gm?gm[2]:'';const k=$('wk');k.hidden=false;const r=b.getBoundingClientRect(),q=k.getBoundingClientRect();k.style.left=Math.max(8,Math.min(r.left,innerWidth-q.width-8))+'px';k.style.top=(r.bottom+q.height+12>innerHeight?r.top-q.height-6:r.bottom+6)+'px';if(!e.detail)$('wka').focus()});
$('wkx').addEventListener('click',wkHide);$('wka').addEventListener('click',()=>setTimeout(wkHide,0));
'''+'''addEventListener('keydown',e=>{if(e.key==='Escape')wkHide()});addEventListener('scroll',wkHide,{passive:true});
@@ARMYJS@@}</script></body></html>
'''
def bp(x):  # beasts: only the numbers of the game
    s=x['paper']+2
    if x['q']==0:s=min(s,72)
    if x['un']:s+=2
    if not x['loc']:s=min(s,30)
    return max(3,min(98,round(s)))
BEJ=json.dumps([dict(n=x['n'],c=x['c'],d=x['d'],l=x['l'],t=x['t'],dm=x['dm'],loc=x['loc'],act=x['act'],sp=x['sp'],at=x['at'],fl=x['fl'].replace('m','').replace('o',''),dq=x['q'],o=[[k[0],k[1],round(v)] for k,v in x['o'].items() if v>.5],un=x['un'],b=x['b'],h=x['h'],u=x['u'],sw=x['sw'],p=bp(x),e=0) for x in json.load(open('/home/claude/beasts.json'))],ensure_ascii=False,separators=(',',':'))
DPJ=json.load(open('/home/claude/dps.json'));html=html.replace('@@DPSJS@@',open('/home/claude/parts/dps.js').read().replace('@@DP@@',json.dumps('\n'.join(n+'|'+str(q)+'|'+' '.join(k+str(round(v)) for k,v in o.items()) for n,(o,q) in DPJ.items()),ensure_ascii=False)))
html=html.replace('@@GEMJS@@',open('/home/claude/parts/gem.js').read().replace('@@PJ@@',json.dumps([n for n,v in PZ.items() if 'p' in v])).replace('@@AZ@@',json.dumps([n for n,v in PZ.items() if 'z' in v])))
html=html.replace('@@ARMYHTML@@',open('/home/claude/parts/army.html').read()+open('/home/claude/parts/cmp.html').read()+open('/home/claude/parts/bst.html').read()+(open('/home/claude/parts/home.html').read()+open('/home/claude/parts/help.html').read()+open('/home/claude/parts/price.html').read()).replace('@@BEAST@@',open('/home/claude/parts/beast.svg').read().strip())).replace('@@ARMYCSS@@',open('/home/claude/parts/army.css').read()+open('/home/claude/parts/cmp.css').read()).replace('@@ARMYJS@@',open('/home/claude/parts/army.js').read()+open('/home/claude/parts/cmp.js').read()+open('/home/claude/parts/bst.js').read().replace('@@BE@@',BEJ).replace('// ---- which page is open',open('/home/claude/parts/vs.js').read()+'// ---- which page is open')).replace('@@TIPGLOBAL@@','')
html=html.replace("const gb=el.querySelector('.gr');let t=el.textContent;if(gb){t=t.slice(gb.textContent.length);off-=gb.textContent.length}","let t=el.textContent.replace(/ - .*$/,'');")
# ---- themes
import json
from themes import T,P
def sub(a,b,n=1):
    global html
    assert html.count(a)>=1,a
    html=html.replace(a,b)
GEAR='<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="3"/><circle cx="8" cy="17" r="3"/></svg>'
COIN='<svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="8.500"/><path d="M14.800 9.200c-.6-.9-1.600-1.300-2.800-1.300-1.600 0-2.800.8-2.800 2.100 0 2.900 5.800 1.300 5.800 4.200 0 1.300-1.300 2-3 2-1.300 0-2.500-.5-3.100-1.500M12 6v12"/></svg>'
sub('Helper</a></nav>','Helper</a><a href="#prices" id="mop"><i class="ni nip"></i>Prices</a><a href="#craft" id="moc"><i class="ni nic"></i>Craft</a><button id="sb" aria-haspopup="dialog">'+GEAR+'<span>Settings</span></button></nav>')
sub('<div id="tip" role="tooltip"','<dialog id="vd" aria-labelledby="vt"><div class="sh"><h2 id="vt">Compare</h2><div><button id="vc">Clear all</button><button id="vx">Close</button></div></div><p id="vi" role="status"></p><div class="va"><label for="vq">Add another one</label><input id="vq" type="search" placeholder="Name, area or damage" autocomplete="off"><p id="vl"></p><div id="vp"></div></div><div id="vb"></div></dialog><dialog id="sd" aria-labelledby="sdt"><div class="sh"><h2 id="sdt">Settings</h2><button id="sx">Close</button></div><h3>Theme</h3><p>Press one to use it. The app remembers your choice.</p><div id="th"></div><h3 style="margin-top:20px">Opening animation</h3><p>Eggzy appears when the app opens.</p><div class="sw"><button id="io1">On</button><button id="io0">Off</button><button id="iop">Play it now</button></div><h3 style="margin-top:20px">Prices</h3><p id="pua"></p><div class="sw"><button id="pub" disabled>Update now</button></div><p id="pus" role="status"></p><p id="ver" hidden></p><div class="sw"><button id="nwo">What is new</button></div></dialog><dialog id="nw" aria-labelledby="nwt"></dialog><div id="inf" role="tooltip" hidden></div><div id="tip" role="tooltip"')
i=html.index('<style>');j=html.index('</style>')
css=html[i:j]
r=css.index(':root{');e=css.index('}',r)+1
A=P['abyss']
rest=css[e:]
rest=rest.replace('#1b4a3ad9','color-mix(in srgb,var(--mid) 85%,transparent)').replace('#0b1715b8','color-mix(in srgb,var(--well) 72%,transparent)')
for a,b in {'#8fb3a8':'var(--dim)','#9db0a0':'var(--dim)','#2c7a5e':'var(--mid2)'}.items(): rest=rest.replace(a,b)
for k,v in A.items():
    rest=re.sub('#'+v+r'\b(?![0-9a-f])','var(--%s)'%k,rest)
rest=rest.replace('@media (prefers-reduced-motion',open('/home/claude/parts/set.css').read()+open('/home/claude/parts/wide.css').read()+open('/home/claude/parts/bst.css').read()+open('/home/claude/parts/home.css').read()+open('/home/claude/parts/help.css').read()+open('/home/claude/parts/intro.css').read()+open('/home/claude/parts/vs.css').read()+'@media (prefers-reduced-motion')
def mix(a,b,t):return ''.join('%02x'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(0,2,4))
def small(c): # flat look: smaller text, tighter boxes
    f=lambda n:n if n<=14 else round(n*.875,1) if n<=19 else round(n*.8) if n<=24 else round(n*.62)
    g=lambda n:('%g'%f(n))
    c=re.sub(r'font-size:(\d+)px',lambda m:'font-size:%spx'%g(int(m[1])),c)
    c=re.sub(r'(font:\d00 )(\d+)px',lambda m:m[1]+g(int(m[2]))+'px',c)
    c=re.sub(r'min-height:(4[4-9]|5\d)px',lambda m:'min-height:%dpx'%round(int(m[1])*.8),c)
    c=re.sub(r'border-radius:(?:6|8|10|12)px',"border-radius:4px",c)
    return c
dec=lambda p:';'.join('--%s:#%s'%x for x in {**p,'edge':mix(p['line'],p['edge'],.4)}.items())
root=':root{color-scheme:dark;--t:"Segoe UI",system-ui,-apple-system,Roboto,sans-serif}'+''.join((':root,' if k=='classic' else '')+'[data-theme=%s]{%s}\n'%(k,dec(p)) for k,p in P.items())
from btheme import B as BP
root+=''.join(('html:not([data-theme]) .bmode,' if k=='classic' else '')+'html[data-theme=%s] .bmode{%s}\n'%(k,dec(p)) for k,p in BP.items())
q=rest.index('#op{position:fixed;inset:0');z=rest.index(open('/home/claude/parts/vs.css').read()[:60]);z2=rest.index('@media (prefers-reduced-motion:reduce){*{animation')
rest=small(rest[:q])+rest[q:z]+small(rest[z:z2])+open('/home/claude/parts/simple.css').read()+open('/home/claude/parts/tree.css').read()+open('/home/claude/parts/price.css').read()+open('/home/claude/parts/craft.css').read()+':root{'+''.join('--eg%d:url(data:image/webp;base64,%s);'%(n,__import__('base64').b64encode(open('/home/claude/eggzy/eg%d.webp'%n,'rb').read()).decode()) for n in(1,2,3))+''.join('--%s:url(data:image/webp;base64,%s);'%(k,__import__('base64').b64encode(open('/home/claude/eggzy/%s.webp'%f,'rb').read()).decode()) for k,f in(('nl','nav_l'),('nh','nav_h'),('np','nav_p'),('nc','nav_c'),('pks','pskull')))+'}'+open('/home/claude/parts/eggzy.css').read()+rest[z2:]
html=html[:i]+css[:r]+root+rest+html[j:]
sub('<style>','<script>try{const k=localStorage.getItem("spectres-theme");if(%s.includes(k))document.documentElement.dataset.theme=k;if(localStorage.getItem("spectres-intro")==="off")document.documentElement.classList.add("nointro")}catch(e){}</script><style>'%json.dumps(list(P)))
for a,k in (('2fae7c','halo'),('b4ffd4','e1'),('4fd994','e2'),('1c7f5c','e3')): sub('stop-color="#%s"'%a,'style="stop-color:var(--%s)"'%k)
sub('stroke="#a3bab0"','stroke="var(--dim)"')
# app icon follows the theme
a=html.index("(()=>{const s=document.querySelector('#skull image')");b=html.index('// explanation of a stat, shown',a);ic=html[a:b]
png=re.search(r"setIcon\('(data:image/png;base64,[^']+)'\)",ic).group(1)
ic=ic[:ic.index('// taskbar')]
def isub(x,y):
    global ic
    assert x in ic,x
    ic=ic.replace(x,y)
ic=''
html=html[:a]+html[b:]
sub('}</script></body>',open('/home/claude/parts/set.js').read().replace('@@TH@@',json.dumps({k:v[:2] for k,v in T.items()}))+open('/home/claude/parts/eggzy.js').read()+open('/home/claude/parts/intro.js').read().replace('@@INTRO@@',__import__('base64').b64encode(open('/home/claude/intro.webp','rb').read()).decode())+open('/home/claude/parts/spr.js').read().replace('@@SPIRIT@@',open('/home/claude/tree/spirit.json').read().replace('\\','').replace("'","\\'"))+open('/home/claude/parts/news.js').read()+open('/home/claude/parts/coin.js').read().replace('@@COINF@@',__import__('base64').b64encode(open('/home/claude/coin/front.webp','rb').read()).decode()).replace('@@COINB@@',__import__('base64').b64encode(open('/home/claude/coin/back.webp','rb').read()).decode()).replace('@@COINP@@',__import__('base64').b64encode(open('/home/claude/coin/plain.webp','rb').read()).decode()).replace('@@COINL@@',__import__('base64').b64encode(open('/home/claude/coin/logo.webp','rb').read()).decode())+'}</script></body>')
sub('Dark abyss look with a hand-drawn skull.','Seven dark colour themes in Settings, with hand-drawn pictures.')
left=re.findall(r'#[0-9a-f]{6}\b',html[html.index('</style>')-1:]);print('left in body',set(left))
sub('/*GENJS*/',open('/home/claude/parts/gear.js').read().replace('@@MODS@@',open('/home/claude/moddata/mods.b64').read())+open('/home/claude/parts/gen.js').read())
sub('@@GEMALL@@',open('/home/claude/gen/gem.b64').read())
sub('/*PRICEJS*/',open('/home/claude/parts/uniq.js').read().replace('@@UNIQ@@',open('/home/claude/moddata/uniq.b64').read())+open('/home/claude/parts/price.js').read().replace('/*KEYSJS*/',open('/home/claude/parts/keys.js').read())+open('/home/claude/parts/craft.js').read().replace('@@CRAFT@@',open('/home/claude/moddata/craft.b64').read()))
sub('<style>','<script type="application/json" id="claude-artifacts-manifest">{"permissions":["shortcuts","overlay","full-access"]}</script><style>')
sub('@@PRICE@@',open('/home/claude/price/price.b64').read())
sub('@@TREEDATA@@',open('/home/claude/tree/tree.b64').read())
open('/home/claude/spectres/index.html','w').write(html);print(len(html),len(fav))

# copy for the tests: no opening, and it stays on the page asked for
import os;os.makedirs('/home/claude/st',exist_ok=True)
t=html.replace('<script>try{const k=','<script>document.documentElement.classList.add("nointro");try{const k=',1);assert t!=html
a="if(location.hash&&location.hash!=='#home'){";assert a in t;open('/home/claude/st/index.html','w').write(t.replace(a,'if(0){'))
