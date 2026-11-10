#!/usr/bin/env node
// Run the frozen query set against astraler-pm-kb and report recall@1, recall@5 and MRR,
// at document level and at section level, per language and per search mode.
//
//   node kb/eval/run-eval.mjs [--mode hybrid|semantic|keyword|all] [--min-recall5 0.8] [--json out.json]
//
// Refuses to run while Vectorize is still indexing (vectorCount < sections), because the
// numbers would read falsely low.
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const BASE = process.env.KB_URL ?? 'https://astraler-pm-kb.thien-tranhung.workers.dev';
const here = dirname(fileURLToPath(import.meta.url));
const modeArg = opt('--mode', 'all');
const MODES = modeArg === 'all' ? ['hybrid', 'semantic', 'keyword'] : [modeArg];
const MIN_R5 = opt('--min-recall5') ? Number(opt('--min-recall5')) : null;

const key = process.env.KB_API_KEY ?? execFileSync('security', ['find-generic-password', '-s', 'astraler-pm-kb-api-key', '-w'], { encoding: 'utf8' }).trim();
const get = async (path) => {
  const r = await fetch(`${BASE}${path}`, { headers: { Authorization: `Bearer ${key}` } });
  if (!r.ok) throw new Error(`HTTP ${r.status} on ${path}`);
  return r.json();
};

const stats = await get('/stats');
if ((stats.vectorize?.vectorCount ?? 0) < stats.sections) {
  console.error(`Vectorize still indexing: ${stats.vectorize?.vectorCount ?? 0}/${stats.sections} vectors. Wait and re-run.`);
  process.exit(2);
}

const { cases } = JSON.parse(await readFile(join(here, 'queries.json'), 'utf8'));
const docName = (fp) => fp.split('/').pop().replace(/\.md$/, '');
const docOk = (c, r) => [c.doc].flat().includes(docName(r.file_path));
const secOk = (c, r) => docOk(c, r) && (!c.section || r.heading_path.toLowerCase().includes(c.section.toLowerCase()));

const report = { at: new Date().toISOString(), base: BASE, docs: stats.docs, sections: stats.sections, modes: {} };
for (const mode of MODES) {
  const rows = [];
  for (const c of cases) {
    const { results } = await get(`/search?q=${encodeURIComponent(c.q)}&k=5&mode=${mode}`);
    const docRank = results.findIndex((r) => docOk(c, r)) + 1;
    const secRank = results.findIndex((r) => secOk(c, r)) + 1;
    rows.push({ id: c.id, lang: c.lang, q: c.q, in_corpus: c.in_corpus !== false, docRank, secRank, top: results[0] ? `${docName(results[0].file_path)} › ${results[0].heading_path}` : '—' });
  }
  const agg = (sel, rankKey) => {
    const s = rows.filter(sel);
    const n = s.length || 1;
    return { n: s.length, r1: s.filter((r) => r[rankKey] === 1).length / n, r5: s.filter((r) => r[rankKey] > 0).length / n, mrr: s.reduce((a, r) => a + (r[rankKey] ? 1 / r[rankKey] : 0), 0) / n };
  };
  const inC = (r) => r.in_corpus;
  report.modes[mode] = {
    doc: { all: agg(inC, 'docRank'), en: agg((r) => inC(r) && r.lang === 'en', 'docRank'), vi: agg((r) => inC(r) && r.lang === 'vi', 'docRank') },
    section: { all: agg(inC, 'secRank'), en: agg((r) => inC(r) && r.lang === 'en', 'secRank'), vi: agg((r) => inC(r) && r.lang === 'vi', 'secRank') },
    rows,
  };
}

const pct = (x) => `${Math.round(x * 100)}%`.padStart(4);
console.log(`astraler-pm-kb eval · ${report.docs} docs, ${report.sections} sections · ${cases.length} queries (${cases.filter((c) => c.in_corpus === false).length} not in corpus, excluded from scores)\n`);
console.log('mode      level    lang   n   R@1   R@5   MRR');
for (const [mode, m] of Object.entries(report.modes)) for (const level of ['doc', 'section']) for (const lang of ['all', 'en', 'vi']) {
  const a = m[level][lang];
  console.log(`${mode.padEnd(9)} ${level.padEnd(8)} ${lang.padEnd(4)} ${String(a.n).padStart(3)}  ${pct(a.r1)}  ${pct(a.r5)}  ${a.mrr.toFixed(2)}`);
}
const first = report.modes[MODES[0]];
console.log(`\nper query (${MODES[0]}): doc rank / section rank, top result`);
for (const r of first.rows) console.log(`  ${r.in_corpus ? (r.secRank === 1 ? '✓' : r.docRank ? '~' : '✗') : '·'} ${r.id} ${String(r.docRank || '-').padStart(2)}/${String(r.secRank || '-').padEnd(2)} ${r.q.padEnd(48)} → ${r.top.slice(0, 70)}`);

if (opt('--json')) { await mkdir(dirname(opt('--json')), { recursive: true }); await writeFile(opt('--json'), JSON.stringify(report, null, 1)); }
if (MIN_R5 !== null && first.doc.all.r5 < MIN_R5) {
  console.error(`\nFAIL: doc recall@5 ${pct(first.doc.all.r5)} below threshold ${pct(MIN_R5)}`);
  process.exit(1);
}
