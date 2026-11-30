// Lädt die Dateien aus <siteDir> als Pages-Assets hoch (Direct Upload) und schreibt das Manifest.
// Aufruf: node pages-upload.mjs <siteDir> <manifestOut>   (JWT in env PAGES_JWT, blake3 in env BLAKE3_DIR)
import { readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { join, extname, relative, sep } from 'node:path';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
const { hash } = require(join(process.env.BLAKE3_DIR, 'dist', 'node'));
const [siteDir, manifestOut] = process.argv.slice(2);
const jwt = process.env.PAGES_JWT;
const API = 'https://api.cloudflare.com/client/v4/pages/assets';
const TYPES = { html: 'text/html', css: 'text/css', js: 'application/javascript', svg: 'image/svg+xml', png: 'image/png',
  jpg: 'image/jpeg', xml: 'application/xml', txt: 'text/plain', json: 'application/json' };

const walk = (d) => readdirSync(d).flatMap((f) => { const p = join(d, f); return statSync(p).isDirectory() ? walk(p) : [p]; });
const files = walk(siteDir).filter((p) => !['_headers', '_redirects'].includes(relative(siteDir, p)));
const entries = files.map((p) => {
  const b64 = readFileSync(p).toString('base64');
  const ext = extname(p).slice(1);
  return { path: '/' + relative(siteDir, p).split(sep).join('/'), b64, ext, key: hash(b64 + ext).toString('hex').slice(0, 32) };
});

async function call(path, body) {
  const r = await fetch(`${API}/${path}`, { method: 'POST', headers: { Authorization: `Bearer ${jwt}`, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json();
  if (!j.success) throw new Error(`${path}: ${JSON.stringify(j.errors)}`);
  return j.result;
}

const missing = new Set(await call('check-missing', { hashes: entries.map((e) => e.key) }));
const up = entries.filter((e) => missing.has(e.key));
for (let i = 0; i < up.length; i += 20) {
  await call('upload', up.slice(i, i + 20).map((e) => ({ key: e.key, value: e.b64, metadata: { contentType: TYPES[e.ext] || 'application/octet-stream' }, base64: true })));
}
await call('upsert-hashes', { hashes: entries.map((e) => e.key) });
writeFileSync(manifestOut, JSON.stringify(Object.fromEntries(entries.map((e) => [e.path, e.key]))));
console.log(`${entries.length} Dateien, ${up.length} hochgeladen`);
