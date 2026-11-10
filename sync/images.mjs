#!/usr/bin/env node
// Extract the images listed in kb/images/manifest.json from the upstream PDFs and index them:
// the Worker stores each in R2, has a vision model describe it, and embeds the description.
//
//   node kb/sync/images.mjs [--dry-run] [--source-dir <bundled_data/raw>] [--extract-to <dir>]
//
// Needs poppler's `pdfimages` (brew install poppler). Same key lookup as sync.mjs.
import { readFile, readdir, mkdtemp, rm, copyFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const args = process.argv.slice(2);
const opt = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : undefined; };
const DRY = args.includes('--dry-run');
const OUT = opt('--extract-to');   // only extract the images into this folder (for writing captions), push nothing
const BASE = process.env.KB_URL ?? 'https://astraler-pm-kb.thien-tranhung.workers.dev';
const REPO = process.env.KB_UPSTREAM_REPO ?? 'https://gitlab.com/hunghoang/pm-assistant-mcp.git';
const here = dirname(fileURLToPath(import.meta.url));
const log = (...a) => console.log(new Date().toISOString(), ...a);

const { images } = JSON.parse(await readFile(join(here, '../images/manifest.json'), 'utf8'));
const work = await mkdtemp(join(tmpdir(), 'pm-kb-img-'));
try {
  let raw = opt('--source-dir');
  if (!raw) {
    execFileSync('git', ['clone', '--quiet', '--depth', '1', REPO, join(work, 'src')], { stdio: ['ignore', 'ignore', 'inherit'] });
    raw = join(work, 'src/src/pm_assistant/bundled_data/raw');
  }
  const key = DRY || OUT ? '' : (process.env.KB_API_KEY ?? execFileSync('security', ['find-generic-password', '-s', 'astraler-pm-kb-api-key', '-w'], { encoding: 'utf8' }).trim());
  for (const [i, im] of images.entries()) {
    // copy the PDF into its own folder before handing it to pdfimages
    const dir = join(work, `img${i}`);
    execFileSync('mkdir', ['-p', dir]);
    await copyFile(join(raw, im.pdf), join(dir, 'in.pdf'));
    execFileSync('pdfimages', ['-png', '-p', join(dir, 'in.pdf'), join(dir, 'x')]);   // whole file: keeps the global image numbers of `pdfimages -list`
    const want = `x-${String(im.page).padStart(3, '0')}-${String(im.index).padStart(3, '0')}.png`;
    if (!(await readdir(dir)).includes(want)) { log(`  MISSING ${im.pdf} p${im.page} #${im.index}`); process.exitCode = 1; continue; }
    const b64 = (await readFile(join(dir, want))).toString('base64');
    // caption_file: a description written by Claude in a session (kb/images/captions/). Without one the Worker uses its vision model.
    const caption = im.caption_file ? (await readFile(join(here, '../images', im.caption_file), 'utf8')).trim() : undefined;
    if (OUT) { await copyFile(join(dir, want), join(OUT, `${i}-${want}`)); log(`  saved ${join(OUT, `${i}-${want}`)}`); continue; }
    if (DRY) { log(`  would index ${im.name} (${Math.round(b64.length * 0.75 / 1024)} KB) → ${im.file_path} › ${im.heading_path}`); continue; }
    const r = await fetch(`${BASE}/ingest-image`, {
      method: 'POST', headers: { Authorization: `Bearer ${key}`, 'content-type': 'application/json' },
      body: JSON.stringify({ file_path: im.file_path, heading_path: im.heading_path, name: im.name, mime: 'image/png', image_b64: b64, source_note: `${im.pdf}, page ${im.page}`, caption, caption_model: caption ? im.caption_by : undefined }),
    });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) { log(`  FAILED ${im.name}: HTTP ${r.status} ${JSON.stringify(j).slice(0, 300)}`); process.exitCode = 1; continue; }
    log(`  ${j.status} ${im.name} · id ${j.id} · caption by ${j.caption_model ?? '-'}`);
    if (j.caption) console.log(`\n${j.caption}\n`);
  }
} finally {
  await rm(work, { recursive: true, force: true });
}
