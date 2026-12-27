// the lines of every unique item and how much each one can change (Path of Building)
const UNQ=(()=>{const RAW='@@UNIQ@@';let M=null;const tp=t=>t.replace(/(?<![\w.])\d+(?:\.\d+)?/g,'#').replace(/\+-/g,'-'),vs=t=>(t.match(/(?<![\w.])\d+(?:\.\d+)?/g)||[]).map(Number);
const load=async()=>M||(M=JSON.parse(await new Response(new Blob([Uint8Array.from(atob(RAW),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('deflate'))).text()));
// null: unknown item or line, 0: always the same, [text, how good from 0 to 1 or null]
const get=(n,t)=>{const o=M?.[n];if(!o)return null;const r=o[tp(t)];if(r===undefined)return null;if(!r)return 0;const v=vs(t),P=r.map(([a,b],i)=>a===b?null:[a,b,v[i]]).filter(Boolean);if(!P.length)return 0;const f=P.every(([a,b])=>b>a)?P.reduce((s,[a,b,x])=>s+Math.max(0,Math.min(1,(x-a)/(b-a))),0)/P.length:null;return[P.map(([a,b])=>`${a} to ${b}`).join(' and '),f]};
return{load,get,has:n=>!!M?.[n]}})();
