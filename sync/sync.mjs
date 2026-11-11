#!/usr/bin/env node
// Sync the PM knowledge base from pm-assistant-mcp, plus the plugin's own standards snapshots
// (EXTRA_DOCS below), into the astraler-pm-kb Worker.
// Pushes new or changed markdown files, deletes files that disappeared upstream.
//
//   node kb/sync/sync.mjs [--dry-run] [--force] [--source-dir <dir>] [--allow-mass-delete]
//
// Source: shallow clone of the upstream repo (default), or --source-dir for a local copy.
// API key: env KB_API_KEY, else macOS Keychain service "astraler-pm-kb-api-key". Never printed.
// Node 20+, no dependencies.
import { readdir, readFile, mkdtemp, rm, stat, copyFile } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join, relative, sep, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const args = process.argv.slice(2);
const flag = (n) => args.includes(n);
const opt = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : undefined; };

const BASE = process.env.KB_URL ?? 'https://pm.kb.astraler.com';
const REPO = process.env.KB_UPSTREAM_REPO ?? 'https://gitlab.com/hunghoang/pm-assistant-mcp.git';
const RAW_SUBDIR = 'src/pm_assistant/bundled_data/raw';
const DRY = flag('--dry-run');
const FORCE = flag('--force');
const MASS_DELETE = flag('--allow-mass-delete');

const log = (...a) => console.log(new Date().toISOString(), ...a);
const sha = (s) => createHash('sha256').update(s).digest('hex');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

function apiKey() {
  if (process.env.KB_API_KEY) return process.env.KB_API_KEY;
  return execFileSync('security', ['find-generic-password', '-s', 'astraler-pm-kb-api-key', '-w'], { encoding: 'utf8' }).trim();
}

async function call(key, method, path, body) {
  let lastErr;
  for (let a = 0; a < 4; a++) {
    try {
      const r = await fetch(`${BASE}${path}`, {
        method, headers: { Authorization: `Bearer ${key}`, 'content-type': 'application/json' },
        body: body ? JSON.stringify(body) : undefined,
      });
      const j = await r.json().catch(() => ({}));
      if (r.ok) return j;
      lastErr = new Error(`HTTP ${r.status} ${JSON.stringify(j).slice(0, 300)}`);
      if (r.status < 500) throw lastErr;
    } catch (e) { lastErr = e; if (/^HTTP 4/.test(e.message)) throw e; }
    await sleep(1000 * 2 ** a);
  }
  throw lastErr;
}

async function walk(dir, root = dir, out = [], ext = '.md') {
  for (const name of await readdir(dir)) {
    const p = join(dir, name);
    if ((await stat(p)).isDirectory()) await walk(p, root, out, ext);
    else if (name.endsWith(ext)) out.push(relative(root, p).split(sep).join('/'));
  }
  return out;
}

// Spreadsheets (e.g. the Amplitude events template) become markdown via xlsx2md.py, indexed as
// "<name>.md". Needs uv; openpyxl is fetched on the fly.
const here = dirname(fileURLToPath(import.meta.url));
async function convertSheets(root) {
  const out = new Map();
  const sheets = await walk(root, root, [], '.xlsx').catch(() => []);
  if (!sheets.length) return out;
  const tmp = await mkdtemp(join(tmpdir(), 'pm-kb-xlsx-'));
  try {
    for (const [i, rel] of sheets.entries()) {
      const dir = join(tmp, String(i));             // each file in its own folder before conversion
      execFileSync('mkdir', ['-p', dir]);
      const src = join(dir, 'in.xlsx'), dst = join(dir, 'out.md');
      await copyFile(join(root, rel), src);
      execFileSync('uv', ['run', '-q', '--no-project', '--with', 'openpyxl', 'python', '-I', join(here, 'xlsx2md.py'), src, dst], { stdio: ['ignore', 'ignore', 'inherit'] });
      const md = (await readFile(dst, 'utf8')).replace(/^# in\n/, `# ${rel.split('/').pop().replace(/\.xlsx$/, '')}\n`).replace('`in.xlsx`', `\`${rel.split('/').pop()}\``);
      out.set(rel.replace(/\.xlsx$/, '.md'), md);
    }
  } finally { await rm(tmp, { recursive: true, force: true }); }
  return out;
}

// ---------- the plugin's own team documents ----------
// Snapshots in the plugin's standards/ that upstream does not carry. Indexed under "Standards/",
// read straight from the repo so an edit to the snapshot reaches the KB on the next sync, and
// listed here so the delete step never removes them.
const REPO_ROOT = join(here, '..', '..');
const STANDARDS = join(REPO_ROOT, 'plugins', 'astraler-mobile-pm', 'standards');
const EXTRA_DOCS = [
  { path: 'Standards/Experiments Template.md', src: 'experiment/template.md', title: 'Experiments Template (snapshot)',
    what: "the CPO's *Experiments Template* (Confluence, space PM)",
    // the snapshot keeps the template inside ```markdown fences; unwrap them so each of its
    // sections is indexed on its own, and give the toolkit's block its own labelled heading
    fix: (md) => md
      .replace(/\nBelow the template, clearly separated, the toolkit's additions\./,
        "\n## Toolkit additions (not part of the team template)\n\nBelow the template, clearly separated, the toolkit's additions.")
      .replace(/^```(markdown)?\s*$/gm, '') },
  { path: 'Standards/Bet Quality Bar.md', src: 'bet/quality-bar.md', title: 'Bet Quality Bar — Review Rubric',
    what: "the Bet Quality Bar, the review rubric for bets that the CPO approved (companion to Bets and Roadmapping v2)" },
];
async function extraDocs() {
  const out = new Map();
  for (const d of EXTRA_DOCS) {
    let body = (await readFile(join(STANDARDS, d.src), 'utf8')).replace(/^# .*\n/, '');
    if (d.fix) body = d.fix(body);
    const head = `# ${d.title}\n\n> **Source**: the astraler-mobile-pm plugin's snapshot of ${d.what}, ` +
      `file \`standards/${d.src}\`. Status \`unverified\`: not yet checked against the source page ` +
      `(see standards/registry.yaml). Blocks labelled as the toolkit's are not part of the source.\n`;
    out.set(d.path, head + body);
  }
  return out;
}

// ---------- source ----------
let srcRoot, commit = null, cleanup = async () => {};
if (opt('--source-dir')) {
  srcRoot = opt('--source-dir');
  log(`source: local ${srcRoot}`);
} else {
  const tmp = await mkdtemp(join(tmpdir(), 'pm-kb-src-'));
  cleanup = () => rm(tmp, { recursive: true, force: true });
  execFileSync('git', ['clone', '--quiet', '--depth', '1', REPO, tmp], { stdio: ['ignore', 'ignore', 'inherit'] });
  commit = execFileSync('git', ['-C', tmp, 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
  srcRoot = join(tmp, RAW_SUBDIR);
  log(`source: ${REPO} @ ${commit.slice(0, 12)}`);
}

try {
  const files = await walk(srcRoot).catch(() => []);
  // Guard: an empty source means the clone failed or upstream moved the folder. Never empty the index for that.
  if (!files.length) throw new Error(`no .md files under ${srcRoot}; refusing to sync (nothing pushed, nothing deleted)`);

  const key = apiKey();
  const remote = (await call(key, 'GET', '/docs')).docs ?? [];
  const remoteHash = new Map(remote.map((d) => [d.file_path, d.file_hash]));
  const local = new Map();
  for (const f of files) local.set(f, await readFile(join(srcRoot, f), 'utf8'));
  for (const [f, md] of await convertSheets(srcRoot)) {
    if (local.has(f)) { log(`  skip sheet ${f}: a markdown file of that name exists`); continue; }
    local.set(f, md); files.push(f);
  }

  for (const [f, md] of await extraDocs()) { local.set(f, md); files.push(f); }

  const toPush = [...local].filter(([f, c]) => FORCE || remoteHash.get(f) !== sha(c));
  const toDelete = remote.map((d) => d.file_path).filter((f) => !local.has(f));
  log(`files: ${files.length} upstream, ${remote.length} indexed → push ${toPush.length}, delete ${toDelete.length}, unchanged ${files.length - toPush.length}`);

  // Guard: deleting more than half the index at once is more likely a broken source than a real change.
  if (toDelete.length && remote.length && toDelete.length / remote.length > 0.5 && !MASS_DELETE) {
    throw new Error(`would delete ${toDelete.length} of ${remote.length} documents; re-run with --allow-mass-delete if that is intended`);
  }
  if (DRY) {
    toPush.forEach(([f]) => log(`  would push   ${f}`));
    toDelete.forEach((f) => log(`  would delete ${f}`));
    log('dry run: nothing changed');
  } else {
    const totals = { pushed: 0, sections: 0, embedded: 0, deleted_sections: 0, deleted_docs: 0, failed: 0 };
    for (const [f, content] of toPush) {
      try {
        const r = await call(key, 'POST', '/ingest-doc', { file_path: f, content, upstream_repo: REPO, upstream_commit: commit, force: FORCE });
        totals.pushed++; totals.sections += r.sections ?? 0; totals.embedded += r.embedded ?? 0; totals.deleted_sections += r.deleted ?? 0;
        log(`  ${r.status.padEnd(7)} ${f} (${r.sections ?? 0} sections, ${r.embedded ?? 0} embedded, ${r.deleted ?? 0} removed)`);
      } catch (e) { totals.failed++; log(`  FAILED  ${f}: ${e.message}`); }
    }
    for (const f of toDelete) {
      try { const r = await call(key, 'POST', '/delete-doc', { file_path: f, upstream_commit: commit }); totals.deleted_docs++; log(`  deleted ${f} (${r.deleted} sections)`); }
      catch (e) { totals.failed++; log(`  FAILED  delete ${f}: ${e.message}`); }
    }
    log('done', JSON.stringify(totals));
    if (totals.failed) process.exitCode = 1;
  }
} catch (e) {
  log(`ERROR ${e.message}`);
  process.exitCode = 1;
} finally {
  await cleanup();
}
