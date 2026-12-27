// app icon: Eggzy's head, in the theme's colours
const dockIcon=async u=>{try{const dt=await window.claude?.use?.('desktop');await dt?.app?.dock.setIcon(u)}catch(e){}};
const appIcon=async()=>{const R=getComputedStyle(document.documentElement),V=n=>R.getPropertyValue('--'+n).trim(),I=await Promise.all([1,2,3].map(n=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=V('eg'+n).replace(/^url\(["']?|["']?\)$/g,'')})));if(I.includes(null))return;
 const Z=256,mk=()=>{const c=document.createElement('canvas');c.width=c.height=Z;return c},c=mk(),x=c.getContext('2d'),k=Z*3.24;x.beginPath();x.arc(Z/2,Z/2,Z/2-1,0,7);x.clip();x.fillStyle=V('bg');x.fillRect(0,0,Z,Z);
 [V('bone'),V('deep'),V('title')].forEach((col,n)=>{const t=mk(),y=t.getContext('2d');y.drawImage(I[n],-1.29*Z,-.96*Z,k,k);y.globalCompositeOperation='source-in';y.fillStyle=col;y.fillRect(0,0,Z,Z);x.drawImage(t,0,0)});
 const u=c.toDataURL('image/png');[['icon','image/png'],['apple-touch-icon','']].forEach(([rel,t])=>{let l=document.querySelector(`link[rel="${rel}"]`);if(!l){l=document.createElement('link');l.rel=rel;document.head.appendChild(l)}if(t)l.type=t;l.href=u});dockIcon(u)};appIcon();
