// ==== opening animation: Eggzy, from the user's own drawing (the other skull is on the Helper card) ====
const OPSRC='data:image/webp;base64,@@INTRO@@';$('artf').style.backgroundImage=`url(${OPSRC})`;
const introOff=()=>{try{return localStorage.getItem('spectres-intro')==='off'}catch(e){return false}};
let opRun=0;
function playIntro(){const op=$('op'),id=++opRun,root=document.documentElement,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let done=0;const T=[];
 root.classList.remove('nointro','opin');op.className='';op.style.cssText='';op.style.animation='none';void op.offsetWidth;op.style.animation='';root.style.overflow='hidden';
 const tt=$('opt');tt.className='';
 const end=()=>{if(done||id!==opRun)return;done=1;T.forEach(clearTimeout);removeEventListener('keydown',skip,true);root.style.overflow='';op.className='off'},skip=e=>{if(e?.type==='keydown'&&['Shift','Control','Alt','Meta'].includes(e.key))return;if(done)return;op.style.transition='opacity .25s';op.style.opacity=0;setTimeout(end,240)};
 op.onclick=skip;addEventListener('keydown',skip,true);const at=(ms,f)=>T.push(setTimeout(()=>{if(!done&&id===opRun)f()},ms));
 if(calm){op.querySelectorAll('.eg i').forEach(i=>{i.style.opacity=1});tt.classList.add('in');at(900,skip);return}op.querySelectorAll('.eg i').forEach(i=>{i.style.opacity=''});
 op.classList.add('go');at(1500,()=>tt.classList.add('in'));at(3000,()=>{tt.classList.add('out');op.classList.add('bye');root.classList.add('opin');setTimeout(()=>root.classList.remove('opin'),900)});at(3560,end)}
const drawSw=()=>{const o=introOff();$('io1').setAttribute('aria-pressed',!o);$('io0').setAttribute('aria-pressed',o)};
$('io1').addEventListener('click',()=>{try{localStorage.setItem('spectres-intro','on')}catch(e){}drawSw()});$('io0').addEventListener('click',()=>{try{localStorage.setItem('spectres-intro','off')}catch(e){}drawSw()});$('iop').addEventListener('click',()=>{$('sd').close();location.hash='home';playIntro()});drawSw();
if(!document.documentElement.classList.contains('nointro'))playIntro();
