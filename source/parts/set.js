// settings: colour theme
const TH=@@TH@@;
let th=document.documentElement.dataset.theme||'classic';
const drawTh=()=>{$('th').innerHTML=Object.entries(TH).map(([k,v])=>`<button data-theme="${k}" aria-pressed="${k===th}"><b>${v[0]}<em>On</em></b><small>${v[1]}</small><i aria-hidden="true">${['mid','glow','bone','b2'].map(c=>`<u style="background:var(--${c})"></u>`).join('')}</i></button>`).join('')};
const setTh=k=>{th=k;document.documentElement.dataset.theme=k;document.querySelector('meta[name=theme-color]').content=getComputedStyle(document.body).getPropertyValue('--bg').trim();try{localStorage.setItem('spectres-theme',k)}catch(e){}appIcon()};
$('th').addEventListener('click',e=>{const b=e.target.closest('[data-theme]');if(!b)return;setTh(b.dataset.theme);$('th').querySelectorAll('button').forEach(z=>z.setAttribute('aria-pressed',z===b))});
$('sb').addEventListener('click',()=>{drawTh();$('sd').showModal()});
$('sx').addEventListener('click',()=>$('sd').close());
$('sd').addEventListener('click',e=>{if(e.target===$('sd')){const r=$('sd').getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)$('sd').close()}});
