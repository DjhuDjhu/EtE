// ==== What is new: one window after an update. Newest version first. k = the number saved when the player has seen it ====
const NEWS=[{k:'1.3',t:'Eggzy 1.3',p:'You can craft everything now, almost.',go:['#craft','Try Craft'],L:[
['Craft: all the stats','New',['900 stats, it was 224. Minion and caster stats of the Genesis Tree too.','Stats from bones, Bloodvials, Alloys, Liquid Emotions and special runes.','See where each stat comes from.']],
['Craft: new items','New',['Jewels, Time-Lost jewels, flasks, charms and traps.']],
['Learn','Better',['6 new lessons, from Alloys to Fluxes.']],
['Window','Better',['The full screen stays when you go home or come back from the small window.']]]},
{k:'1.2',t:'Eggzy 1.2',p:'Find the next best army, even one that nobody plays.',go:['#army','Try the Army builder'],L:[
['Army builder','New',['One button makes the best army for your Spirit. Choose bosses, maps or staying alive.','Melee, ranged or a mix? See which one is better for you.','Hidden gems: good spectres that almost nobody plays.']],
['Grades','Better',['Spectres and beasts are graded only with the numbers of the game. How many people play them gives no points now.','So some grades are different from before.']],
['Look','Better',['All the skull logos have the same colour, in every theme.']]]},
{k:'1.1',t:'Eggzy 1.1',p:'Small and useful changes.',go:['#craft','Try Craft'],L:[
['Craft','Better',['Stats, Orbs, Essences and Omens have colours now, like the Lists.','New button to reset all your stats. You can bring them back.']],
['Lists','New',['Army builder and Team builder: one button takes Spirit, other skills and efficiency from your build in the Helper.']],
['Home','Better',['A simpler home page.']]]},
{k:'1.0',t:'Eggzy 1.0 is here!',p:'The first big version. Here is what changed.',go:['#craft','Try Craft'],L:[
['Craft','New',['Choose an item and your stats, then follow the steps.','Or copy an item from the market, the game or your build.','See the price, a shopping list and all the ways to do each step.','New to crafting? Open the Learn page.']],
['Helper','Better',['Gems, passives, ascendancy, items and players have their own tabs.','Your gear shows which stats are good, and what good players wear.','Skip a tip, and bring it back when you want.']],
['Prices','Better',['Boss keys show the big prices they can drop.','For a unique item, choose the lines that matter.']],
['Look','New',['New Classic theme: black, grey and white. You can change it in Settings.']]]}];
const NWK='seen-news',nwSeen=()=>{try{localStorage.setItem(NWK,NEWS[0].k)}catch(e){}};
const openNews=()=>{const d=$('nw'),n=NEWS[0];d.innerHTML=`<div class="nwh"><span class="eg" aria-hidden="true"><i></i><i></i><i></i></span><div><h2 id="nwt">${n.t}</h2><p>${n.p}</p></div></div><div class="nwg">${n.L.map(([h,b,L])=>`<section><h3>${h}<em>${b}</em></h3><ul>${L.map(x=>`<li>${x}</li>`).join('')}</ul></section>`).join('')}</div><div class="nwb"><button class="go" data-nw="1">${n.go[1]}</button><button data-nw="0">Close</button></div>`;if(!d.open)d.showModal();d.scrollTop=0;nwSeen()};
$('nw').addEventListener('click',e=>{const b=e.target.closest('[data-nw]');if(b){$('nw').close();if(b.dataset.nw==='1')location.hash=NEWS[0].go[0]}});
$('nwo').addEventListener('click',()=>{$('sd').close();openNews()});
// after the opening animation. A first install has nothing saved: there is nothing new to tell
(()=>{let old=null,n=0;try{old=localStorage.getItem(NWK);n=localStorage.length}catch(e){return}if(old===NEWS[0].k)return;if(!n){nwSeen();return}
 const wait=()=>{const o=$('op');if(document.body.classList.contains('mini')||$('sd').open||!(o.className==='off'||getComputedStyle(o).display==='none')||location.hash==='#prices'&&document.hidden){setTimeout(wait,300);return}openNews()};setTimeout(wait,500)})();
