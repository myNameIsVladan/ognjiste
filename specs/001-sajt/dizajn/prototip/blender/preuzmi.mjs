// Preuzima CC0 materijale sa Poly Haven u izvor/polyhaven. Pokretanje: node preuzmi.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { pipeline } from 'node:stream/promises';
import { Readable } from 'node:stream';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../../../izvor/polyhaven');
const H = { 'User-Agent': 'Mozilla/5.0' };

const hdri = { rolling_hills: '8k', autumn_hill_view: '4k', rural_evening_road: '4k' };
const tex = [
  'oak_veneer_01', 'white_oak_veneer', 'silver_oak_veneer_01', 'oak_veneer_05', 'oak_wood_planks', 'wood_floor',
  'concrete_wall_008', 'rough_linen', 'painted_plaster_wall', 'withered_grass', 'leafy_grass', 'gravel_floor_02',
];
const mod = {
  fir_tree_01: '2k', fir_sapling_medium: '2k', grass_medium_01: '2k', grass_medium_02: '2k', fern_02: '2k',
  mid_century_lounge_chair: '2k', modern_arm_chair_01: '2k', rock_moss_set_01: '2k', shrub_04: '2k',
  pachira_aquatica_01: '2k', ceramic_vase_01: '2k', ceramic_vase_03: '2k', decorative_book_set_01: '2k',
  wicker_basket_01: '2k', tree_small_02: '1k', wooden_bowl_01: '2k',
};

const jobs = [];
const add = (url, size, dest) => jobs.push({ url, size, dest });
const files = async (id) => (await fetch(`https://api.polyhaven.com/files/${id}`, { headers: H })).json();

for (const [id, r] of Object.entries(hdri)) {
  const f = (await files(id)).hdri[r].hdr;
  add(f.url, f.size, `hdri/${id}_${r}.hdr`);
}
for (const id of tex) {
  const f = await files(id);
  for (const [k, out] of [['Diffuse', 'diff'], ['nor_gl', 'nor'], ['Rough', 'rough']]) {
    const x = f[k]?.['2k']?.jpg;
    if (x) add(x.url, x.size, `tex/${id}_${out}.jpg`);
    else console.log('nema', id, k);
  }
}
for (const [id, r] of Object.entries(mod)) {
  const f = await files(id);
  if (!f.blend) { console.log('nema modela', id); continue; }
  const b = f.blend[r].blend;
  add(b.url, b.size, `mod/${id}/${id}.blend`);
  for (const [p, x] of Object.entries(b.include ?? {})) add(x.url, x.size, `mod/${id}/${p}`);
}

console.log(jobs.length, 'fajlova', Math.round(jobs.reduce((s, j) => s + j.size, 0) / 1e6), 'MB');
let done = 0;
async function worker() {
  for (let j; (j = jobs.shift()); ) {
    const out = path.join(root, j.dest);
    if (!(fs.existsSync(out) && fs.statSync(out).size === j.size)) {
      fs.mkdirSync(path.dirname(out), { recursive: true });
      for (let t = 0; t < 4; t++) {
        try {
          const res = await fetch(j.url, { headers: H });
          if (!res.ok) throw new Error(res.status);
          await pipeline(Readable.fromWeb(res.body), fs.createWriteStream(out));
          break;
        } catch (e) { if (t === 3) console.log('GREŠKA', j.dest, String(e)); }
      }
    }
    done++;
  }
}
await Promise.all(Array.from({ length: 6 }, worker));
console.log('gotovo', done);
