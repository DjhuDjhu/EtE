// Reads the public poe.ninja economy lists once and writes out/prices.json for the app.
import { deflateSync } from 'node:zlib';
import { mkdirSync, writeFileSync } from 'node:fs';
const B = 'https://poe.ninja/poe2/api/economy/', repo = process.env.GITHUB_REPOSITORY || 'eggzy';
const H = { 'user-agent': `EggzyTheExiled/1.0 (+https://github.com/${repo})`, accept: 'application/json' };
const X = 'Currency Fragments Abyss UncutGems LineageSupportGems Essences SoulCores Idols Runes Ritual Expedition Delirium Breach Verisium Forgemarks'.split(' ');
const S = 'UniqueWeapons UniqueArmours UniqueAccessories UniqueFlasks UniqueCharms UniqueJewels UniqueSanctumRelics UniqueTablets PrecursorTablets'.split(' ');
const get = async (u) => { const r = await fetch(B + u, { headers: H, signal: AbortSignal.timeout(30000) }); if (!r.ok) throw new Error(`poe.ninja answered ${r.status} for ${u}`); return r.json(); };
const rd = (a) => (a || []).map((x) => (x == null ? null : Math.round(x)));
const lg = (await get('leagues'))[0].id, d = { v: 1, lg, at: new Date().toISOString(), rates: null, o: {} };
for (const k of [...X, ...S]) {
  const e = X.includes(k), j = await get(`${e ? 'exchange/current/overview' : 'stash/current/item/overview'}?league=${encodeURIComponent(lg)}&type=${k}`);
  if (e) {
    if (k === 'Currency') d.rates = j.core.rates;
    const n = Object.fromEntries(j.items.map((i) => [i.id, i.name]));
    d.o[k] = j.lines.map((l) => [l.id, n[l.id], l.primaryValue, l.volumePrimaryValue, l.sparkline?.totalChange ?? 0, rd(l.sparkline?.data)]);
  } else d.o[k] = j.lines.map((l) => [l.name, l.baseType, l.variant || l.rarity || '', l.primaryValue, l.listingCount, l.sparkLine?.totalChange ?? 0, l.corrupted ? 1 : 0, l.category, rd(l.sparkLine?.data)]);
  await new Promise((r) => setTimeout(r, 500));
}
const n = Object.values(d.o).reduce((s, a) => s + a.length, 0);
if (!(n > 800 && d.rates?.exalted > 0 && d.rates?.chaos > 0)) throw new Error(`The lists look wrong (${n} prices)`);
mkdirSync('out', { recursive: true });
writeFileSync('out/prices.json', JSON.stringify({ at: d.at, n, z: deflateSync(JSON.stringify(d), { level: 9 }).toString('base64') }));
console.log(`${n} prices, ${lg}, 1 Divine = ${d.rates.exalted} Exalted`);
