#!/usr/bin/env node
// Sync the PM knowledge base from pm-assistant-mcp into the astraler-pm-kb Worker.
// Pushes new or changed markdown files, deletes files that disappeared upstream.
//
//   node kb/sync/sync.mjs [--dry-run] [--force] [--source-dir <dir>] [--allow-mass-delete]
//
// Source: shallow clone of the upstream repo (default), or --source-dir for a local copy.
// API key: env KB_API_KEY, else macOS Keychain service "astraler-pm-kb-api-key". Never printed.
// Node 20+, no dependencies.
import { readdir, readFile, mkdtemp, rm, stat } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join, relative, sep } from 'node:path';

const args = process.argv.slice(2);
const flag = (n) => args.includes(n);
const opt = (n) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : undefined; };

const BASE = process.env.KB_URL ?? 'https://astraler-pm-kb.thien-tranhung.workers.dev';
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

async function walk(dir, root = dir, out = []) {
  for (const name of await readdir(dir)) {
    const p = join(dir, name);
    if ((await stat(p)).isDirectory()) await walk(p, root, out);
    else if (name.endsWith('.md')) out.push(relative(root, p).split(sep).join('/'));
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
