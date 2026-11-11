// astraler KB Worker (one codebase, one deployment per knowledge base; PM is the first). Serves the team's knowledge base. Hybrid search (D1 FTS5 BM25 + Vectorize bge-m3, RRF)
// over document sections, served as REST and as an MCP server.
// Structure follows the astraler-news Worker; bindings, key and data are separate.
import { Hono } from 'hono';
import { OAuthProvider, AuthorizationError, CimdFetchError, type OAuthHelpers } from '@cloudflare/workers-oauth-provider';
import { parseDoc } from './sections';

export interface Env {
  DB: D1Database;
  RAW: R2Bucket;
  VECTORS: VectorizeIndex;
  AI: Ai;
  API_KEY?: string;
  /** Public origin of this KB instance, e.g. https://pm.kb.astraler.com. Set per instance in kb/instances/<kb>.jsonc. */
  BASE_URL: string;
  OAUTH_KV: KVNamespace;
  OAUTH_PROVIDER: OAuthHelpers;
}

const MODEL = '@cf/baai/bge-m3';
const EMBED_BATCH = 25;
const app = new Hono<{ Bindings: Env }>();

// ---------- helpers ----------
const enc = new TextEncoder();
async function sha256hex(s: string): Promise<string> {
  const d = await crypto.subtle.digest('SHA-256', enc.encode(s));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
async function safeEqual(a: string, b: string): Promise<boolean> {
  const [ha, hb] = await Promise.all([crypto.subtle.digest('SHA-256', enc.encode(a)), crypto.subtle.digest('SHA-256', enc.encode(b))]);
  return (crypto.subtle as any).timingSafeEqual(ha, hb);
}
const toF32Blob = (v: number[]) => new Float32Array(v).buffer as ArrayBuffer;
function chunk<T>(a: T[], n: number): T[][] {
  const o: T[][] = [];
  for (let i = 0; i < a.length; i += n) o.push(a.slice(i, i + n));
  return o;
}
async function embed(env: Env, texts: string[]): Promise<number[][]> {
  const out: number[][] = [];
  for (const part of chunk(texts, EMBED_BATCH)) {
    const r = (await env.AI.run(MODEL as any, { text: part })) as unknown as { data: number[][] };
    out.push(...r.data);
  }
  return out;
}
const embedText = (s: { doc_title: string; heading_path: string; body: string }) =>
  `${s.doc_title}\n${s.heading_path}\n${s.body}`.slice(0, 2000);

// ---------- auth ----------
app.get('/health', (c) => c.text('ok'));
app.use('*', async (c, next) => {
  const key = c.env.API_KEY;
  const h = c.req.header('Authorization') ?? '';
  const tok = h.startsWith('Bearer ') ? h.slice(7) : '';
  if (!key || !tok || !(await safeEqual(tok, key))) return c.json({ error: 'unauthorized' }, 401);
  await next();
});

// ---------- ingest ----------
interface IngestBody { file_path: string; content: string; upstream_repo?: string; upstream_commit?: string; force?: boolean }

app.post('/ingest-doc', async (c) => {
  const env = c.env;
  const b = await c.req.json<IngestBody>();
  if (!b.file_path || typeof b.content !== 'string' || !b.file_path.endsWith('.md') || b.file_path.includes('..')) {
    return c.json({ error: 'bad request: need file_path (*.md, relative) and content' }, 400);
  }
  const fileHash = await sha256hex(b.content);
  const log = (status: string, n: number, embedded: number, deleted: number, error: string | null) =>
    env.DB.prepare('INSERT INTO ingest_log(file_path,file_hash,action,status,sections,embedded,deleted,upstream_commit,error) VALUES (?,?,?,?,?,?,?,?,?)')
      .bind(b.file_path, fileHash, 'ingest', status, n, embedded, deleted, b.upstream_commit ?? null, error).run();

  const prior = await env.DB.prepare('SELECT file_hash FROM docs WHERE file_path=?').bind(b.file_path).first<{ file_hash: string }>();
  if (prior?.file_hash === fileHash && !b.force) {
    // content unchanged: only record the newer upstream commit
    if (b.upstream_commit) await env.DB.prepare('UPDATE docs SET upstream_commit=? WHERE file_path=?').bind(b.upstream_commit, b.file_path).run();
    return c.json({ status: 'skipped', sections: 0, embedded: 0, deleted: 0 });
  }

  try {
    await env.RAW.put(`raw/docs/${b.file_path}`, b.content, { customMetadata: { sha256: fileHash, upstream_commit: b.upstream_commit ?? '' } });
    const fallback = b.file_path.split('/').pop()!.replace(/\.md$/, '');
    const doc = parseDoc(b.content, fallback);
    if (!doc.sections.length) {
      await log('failed', 0, 0, 0, 'no sections parsed');
      return c.json({ status: 'failed', error: 'no sections parsed' }, 422);
    }
    const rows = await Promise.all(doc.sections.map(async (s) => {
      const r = { ...s, doc_title: doc.title };
      return { ...r, id: (await sha256hex(`${b.file_path}|${s.heading_path}|${s.ord}|${s.part}`)).slice(0, 32), content_hash: await sha256hex(`${doc.title}|${s.heading_path}|${s.body}`) };
    }));

    // image sections are managed by /ingest-image; a markdown re-sync must not touch them
    const existing = await env.DB.prepare("SELECT id, content_hash, (embedding IS NOT NULL) AS has_emb FROM sections WHERE file_path=? AND kind='text'")
      .bind(b.file_path).all<{ id: string; content_hash: string; has_emb: number }>();
    const ex = new Map(existing.results.map((r) => [r.id, r]));
    const toEmbed = rows.filter((r) => { const e = ex.get(r.id); return !e || e.content_hash !== r.content_hash || !e.has_emb; });
    const vecs = toEmbed.length ? await embed(env, toEmbed.map(embedText)) : [];
    const vecById = new Map(toEmbed.map((r, i) => [r.id, vecs[i]]));

    const p = doc.provenance;
    const stmts: D1PreparedStatement[] = [env.DB.prepare(`INSERT INTO docs (file_path,title,file_hash,source,space,page_id,author,fetched_at,provenance_note,upstream_repo,upstream_commit,section_count)
      VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
      ON CONFLICT(file_path) DO UPDATE SET title=excluded.title, file_hash=excluded.file_hash, source=excluded.source, space=excluded.space, page_id=excluded.page_id,
        author=excluded.author, fetched_at=excluded.fetched_at, provenance_note=excluded.provenance_note, upstream_repo=excluded.upstream_repo,
        upstream_commit=excluded.upstream_commit, section_count=excluded.section_count, updated_at=datetime('now')`)
      .bind(b.file_path, doc.title, fileHash, p.source, p.space, p.page_id, p.author, p.fetched_at, p.note, b.upstream_repo ?? null, b.upstream_commit ?? null, rows.length)];
    const up = env.DB.prepare(`INSERT INTO sections (id,file_path,doc_title,heading_path,ord,part,body,content_hash,embedding,embedding_model)
      VALUES (?,?,?,?,?,?,?,?,?,?)
      ON CONFLICT(id) DO UPDATE SET doc_title=excluded.doc_title, heading_path=excluded.heading_path, ord=excluded.ord, part=excluded.part, body=excluded.body,
        content_hash=excluded.content_hash, embedding=COALESCE(excluded.embedding, sections.embedding), updated_at=datetime('now')`);
    for (const r of rows) stmts.push(up.bind(r.id, b.file_path, r.doc_title, r.heading_path, r.ord, r.part, r.body, r.content_hash,
      vecById.has(r.id) ? toF32Blob(vecById.get(r.id)!) : null, MODEL));
    const keep = new Set(rows.map((r) => r.id));
    const stale = existing.results.map((r) => r.id).filter((id) => !keep.has(id));
    for (const s of stale) stmts.push(env.DB.prepare('DELETE FROM sections WHERE id=?').bind(s));
    for (const part of chunk(stmts, 50)) await env.DB.batch(part);

    for (const part of chunk(toEmbed, 100)) {
      await env.VECTORS.upsert(part.map((r) => ({ id: r.id, values: vecById.get(r.id)! })));
    }
    if (stale.length) for (const part of chunk(stale, 100)) await env.VECTORS.deleteByIds(part);

    await log('ok', rows.length, toEmbed.length, stale.length, null);
    return c.json({ status: 'ok', title: doc.title, sections: rows.length, embedded: toEmbed.length, deleted: stale.length });
  } catch (e) {
    const msg = e instanceof Error ? e.message : String(e);
    await log('failed', 0, 0, 0, msg.slice(0, 500));
    return c.json({ status: 'failed', error: msg }, 500);
  }
});

app.post('/delete-doc', async (c) => {
  const env = c.env;
  const { file_path, upstream_commit } = await c.req.json<{ file_path: string; upstream_commit?: string }>();
  if (!file_path) return c.json({ error: 'file_path required' }, 400);
  const secs = (await env.DB.prepare('SELECT id, image_key FROM sections WHERE file_path=?').bind(file_path).all<{ id: string; image_key: string | null }>()).results;
  const ids = secs.map((r) => r.id);
  for (const s of secs) if (s.image_key) await env.RAW.delete(s.image_key);
  await env.DB.batch([
    env.DB.prepare('DELETE FROM sections WHERE file_path=?').bind(file_path),
    env.DB.prepare('DELETE FROM docs WHERE file_path=?').bind(file_path),
    env.DB.prepare('INSERT INTO ingest_log(file_path,action,status,deleted,upstream_commit) VALUES (?,?,?,?,?)').bind(file_path, 'delete', 'ok', ids.length, upstream_commit ?? null),
  ]);
  for (const part of chunk(ids, 100)) await env.VECTORS.deleteByIds(part);
  await env.RAW.delete(`raw/docs/${file_path}`);
  return c.json({ status: 'ok', deleted: ids.length });
});

// ---------- images ----------
const VISION_MODEL = '@cf/meta/llama-4-scout-17b-16e-instruct';
const CAPTION_PROMPT = `You are indexing an image from an internal product-management playbook so it can be found by search.
Context: document "{doc}", section "{section}".
Write plain text with these parts, nothing else:
TITLE: one line naming what the image shows.
DESCRIPTION: what the image shows and how its parts relate (flow order, branches, axes, groupings). Be specific.
TEXT IN IMAGE: every label, number and word visible in the image, in reading order.
VIETNAMESE: two sentences in Vietnamese summarising the image, so Vietnamese questions can find it.`;

function b64ToBytes(b64: string): Uint8Array {
  const bin = atob(b64);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}
function bytesToB64(buf: ArrayBuffer): string {
  const u = new Uint8Array(buf);
  let s = '';
  for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode(...u.subarray(i, i + 0x8000));
  return btoa(s);
}
async function caption(env: Env, b64: string, mime: string, doc: string, section: string): Promise<string> {
  const r = (await env.AI.run(VISION_MODEL as any, {
    messages: [{ role: 'user', content: [
      { type: 'text', text: CAPTION_PROMPT.replace('{doc}', doc).replace('{section}', section) },
      { type: 'image_url', image_url: { url: `data:${mime};base64,${b64}` } },
    ] }],
    max_tokens: 1200,
  })) as any;
  const text = typeof r?.response === 'string' ? r.response : r?.choices?.[0]?.message?.content ?? '';
  if (!String(text).trim()) throw new Error(`empty caption from ${VISION_MODEL}: ${JSON.stringify(r).slice(0, 300)}`);
  return String(text).trim();
}

// Short-lived signed link so a person can open an image without the API key.
async function signImage(env: Env, id: string, exp: number): Promise<string> {
  const k = await crypto.subtle.importKey('raw', enc.encode(env.API_KEY ?? ''), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', k, enc.encode(`img|${id}|${exp}`));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, '0')).join('');
}
async function imageLink(env: Env, id: string, ttlSec = 3600): Promise<string> {
  const exp = Math.floor(Date.now() / 1000) + ttlSec;
  return `${env.BASE_URL}/img/${id}?exp=${exp}&sig=${await signImage(env, id, exp)}`;
}

app.post('/ingest-image', async (c) => {
  const env = c.env;
  // caption: optional description written elsewhere (e.g. by Claude in a session). Without it the Worker asks VISION_MODEL.
  const b = await c.req.json<{ file_path: string; heading_path: string; name: string; mime: string; image_b64: string; source_note?: string; caption?: string; caption_model?: string }>();
  if (!b.file_path || !b.name || !b.image_b64 || !/^image\/(png|jpeg|webp)$/.test(b.mime ?? '')) {
    return c.json({ error: 'bad request: need file_path, name, mime (png/jpeg/webp), image_b64' }, 400);
  }
  const doc = await env.DB.prepare('SELECT title FROM docs WHERE file_path=?').bind(b.file_path).first<{ title: string }>();
  if (!doc) return c.json({ error: `document not indexed: ${b.file_path}` }, 404);
  const bytes = b64ToBytes(b.image_b64);
  const imgHash = await sha256hex(b.image_b64);
  const given = b.caption?.trim() || null;
  const captionModel = given ? (b.caption_model?.trim() || 'provided') : VISION_MODEL;
  // re-index when the image, the provided caption or the captioning model changes
  const contentHash = await sha256hex(`${imgHash}|${captionModel}|${given ?? ''}`);
  const id = (await sha256hex(`${b.file_path}|image|${b.name}`)).slice(0, 32);
  const prior = await env.DB.prepare('SELECT content_hash FROM sections WHERE id=?').bind(id).first<{ content_hash: string }>();
  if (prior?.content_hash === contentHash) return c.json({ status: 'skipped', id });

  const key = `raw/images/${imgHash.slice(0, 32)}.${b.mime.split('/')[1]}`;
  await env.RAW.put(key, bytes, { httpMetadata: { contentType: b.mime }, customMetadata: { file_path: b.file_path, name: b.name } });
  const desc = given ?? await caption(env, b.image_b64, b.mime, doc.title, b.heading_path);
  const body = `[Image: ${b.name}]${b.source_note ? ` (${b.source_note})` : ''}\n\n${desc}`;
  const headingPath = `${b.heading_path} › [Hình] ${b.name}`;
  const [vec] = await embed(env, [embedText({ doc_title: doc.title, heading_path: headingPath, body })]);
  const ord = 100000 + (await env.DB.prepare("SELECT COUNT(*) n FROM sections WHERE file_path=? AND kind='image'").bind(b.file_path).first<{ n: number }>())!.n;
  await env.DB.prepare(`INSERT INTO sections (id,file_path,doc_title,heading_path,ord,part,body,content_hash,embedding,embedding_model,kind,image_key,image_mime,caption_model)
    VALUES (?,?,?,?,?,0,?,?,?,?,'image',?,?,?)
    ON CONFLICT(id) DO UPDATE SET heading_path=excluded.heading_path, body=excluded.body, content_hash=excluded.content_hash, embedding=excluded.embedding,
      image_key=excluded.image_key, image_mime=excluded.image_mime, caption_model=excluded.caption_model, updated_at=datetime('now')`)
    .bind(id, b.file_path, doc.title, headingPath, ord, body, contentHash, toF32Blob(vec), MODEL, key, b.mime, captionModel).run();
  await env.VECTORS.upsert([{ id, values: vec }]);
  return c.json({ status: 'ok', id, image_key: key, caption_model: captionModel, caption: given ? undefined : desc });
});

// Signed, no API key: /img/<id>?exp=<unix>&sig=<hmac>. Routed in the default export, before auth.
async function serveSignedImage(req: Request, env: Env): Promise<Response> {
  const u = new URL(req.url);
  const id = u.pathname.split('/')[2] ?? '';
  const exp = Number(u.searchParams.get('exp'));
  const sig = u.searchParams.get('sig') ?? '';
  if (!id || !exp || exp < Date.now() / 1000 || !(await safeEqual(sig, await signImage(env, id, exp)))) return new Response('link expired or invalid', { status: 403 });
  const s = await env.DB.prepare("SELECT image_key, image_mime FROM sections WHERE id=? AND kind='image'").bind(id).first<{ image_key: string; image_mime: string }>();
  const obj = s ? await env.RAW.get(s.image_key) : null;
  if (!obj) return new Response('not found', { status: 404 });
  return new Response(obj.body, { headers: { 'Content-Type': s!.image_mime, 'Cache-Control': 'private, max-age=600' } });
}

app.get('/docs', async (c) => {
  const r = await c.env.DB.prepare('SELECT file_path,title,file_hash,source,space,page_id,author,fetched_at,upstream_commit,section_count,updated_at FROM docs ORDER BY file_path').all();
  return c.json({ docs: r.results });
});

// ---------- search ----------
interface SearchParams { q: string; file_path?: string; k?: number; mode?: 'hybrid' | 'semantic' | 'keyword' }
type Row = { id: string; file_path: string; doc_title: string; heading_path: string; part: number; body: string; kind: string };
const COLS = 'sections.id, sections.file_path, sections.doc_title, sections.heading_path, sections.part, sections.body, sections.kind';

function ftsQuery(q: string): string {
  const toks = q.normalize('NFC').split(/[^\p{L}\p{N}]+/u).filter((t) => t.length > 1).slice(0, 12);
  return toks.map((t) => `"${t}"`).join(' OR ');
}

async function search(env: Env, p: SearchParams) {
  const t0 = Date.now();
  const k = Math.min(Math.max(Number(p.k) || 8, 1), 30);
  const mode = p.mode ?? 'hybrid';
  const keywordP = async (): Promise<Row[]> => {
    const fq = ftsQuery(p.q);
    if (!fq) return [];
    const where = p.file_path ? ' AND sections.file_path=?' : '';
    const sql = `SELECT ${COLS} FROM sections_fts JOIN sections ON sections.rowid=sections_fts.rowid WHERE sections_fts MATCH ?${where} ORDER BY bm25(sections_fts, 2.0, 3.0, 1.0) LIMIT ?`;
    return (await env.DB.prepare(sql).bind(fq, ...(p.file_path ? [p.file_path] : []), k * 3).all<Row>()).results;
  };
  const semanticP = async (): Promise<Row[]> => {
    const [v] = await embed(env, [p.q.slice(0, 1000)]);
    const res = await env.VECTORS.query(v, { topK: Math.min(k * 3, 100), returnMetadata: 'none' });
    const ids = res.matches.map((m) => m.id);
    if (!ids.length) return [];
    const where = p.file_path ? ' AND sections.file_path=?' : '';
    const rows = (await env.DB.prepare(`SELECT ${COLS} FROM sections WHERE id IN (${ids.map(() => '?').join(',')})${where}`)
      .bind(...ids, ...(p.file_path ? [p.file_path] : [])).all<Row>()).results;
    const m = new Map(rows.map((r) => [r.id, r]));
    return ids.map((id) => m.get(id)).filter((r): r is Row => !!r);
  };
  const [sem, kw] = await Promise.all([
    mode === 'keyword' ? Promise.resolve([] as Row[]) : semanticP(),
    mode === 'semantic' ? Promise.resolve([] as Row[]) : keywordP(),
  ]);
  const score = new Map<string, { row: Row; s: number }>();
  for (const list of [sem, kw]) list.forEach((row, rank) => {
    const e = score.get(row.id) ?? { row, s: 0 };
    e.s += 1 / (60 + rank + 1);
    score.set(row.id, e);
  });
  const results = [...score.values()].sort((a, b) => b.s - a.s).slice(0, k).map(({ row, s }) => ({
    id: row.id, file_path: row.file_path, doc_title: row.doc_title, heading_path: row.heading_path, part: row.part, kind: row.kind,
    snippet: row.body.slice(0, 300), score: Number(s.toFixed(5)),
  }));
  return { results, took_ms: Date.now() - t0 };
}

app.on(['GET', 'POST'], '/search', async (c) => {
  let p: SearchParams;
  if (c.req.method === 'GET') {
    const u = new URL(c.req.url).searchParams;
    p = { q: u.get('q') ?? '', file_path: u.get('file_path') ?? undefined, k: u.get('k') ? Number(u.get('k')) : undefined, mode: (u.get('mode') as any) ?? undefined };
  } else p = await c.req.json<SearchParams>();
  if (!p.q?.trim()) return c.json({ error: 'q required' }, 400);
  return c.json(await search(c.env, p));
});

type SecMeta = { id: string; file_path: string; doc_title: string; heading_path: string; ord: number; part: number; kind: string; image_key: string | null; image_mime: string | null };
async function getSection(env: Env, id: string) {
  const s = await env.DB.prepare('SELECT id,file_path,doc_title,heading_path,ord,part,kind,image_key,image_mime FROM sections WHERE id=?').bind(id).first<SecMeta>();
  if (!s) return null;
  // return the whole section: every part with the same ord (images are always one part)
  const parts = (await env.DB.prepare('SELECT body FROM sections WHERE file_path=? AND ord=? AND kind=? ORDER BY part').bind(s.file_path, s.ord, s.kind).all<{ body: string }>()).results;
  const doc = await env.DB.prepare('SELECT title,source,space,page_id,author,fetched_at,provenance_note,upstream_commit FROM docs WHERE file_path=?').bind(s.file_path).first();
  const out: Record<string, unknown> = { id: s.id, kind: s.kind, file_path: s.file_path, doc_title: s.doc_title, heading_path: s.heading_path, body: parts.map((p) => p.body).join('\n\n'), provenance: doc };
  if (s.kind === 'image') { out.image_link = await imageLink(env, s.id); out.image_link_expires_in = '1 hour'; }
  return { meta: s, out };
}
async function getDocument(env: Env, file_path: string) {
  const doc = await env.DB.prepare('SELECT * FROM docs WHERE file_path=?').bind(file_path).first();
  if (!doc) return null;
  const secs = (await env.DB.prepare("SELECT heading_path, part, body FROM sections WHERE file_path=? AND kind='text' ORDER BY ord, part").bind(file_path).all<{ heading_path: string; part: number; body: string }>()).results;
  const imgs = (await env.DB.prepare("SELECT id, heading_path FROM sections WHERE file_path=? AND kind='image' ORDER BY ord").bind(file_path).all<{ id: string; heading_path: string }>()).results;
  let text = secs.map((s) => (s.part === 0 && s.heading_path ? `## ${s.heading_path}\n\n` : '') + s.body).join('\n\n');
  if (imgs.length) text += `\n\n## Images in this document (open one with get_section)\n\n${imgs.map((i) => `- ${i.heading_path} · id ${i.id}`).join('\n')}`;
  return { doc, text };
}

app.get('/section/:id', async (c) => {
  const r = await getSection(c.env, c.req.param('id'));
  return r ? c.json(r.out) : c.json({ error: 'not found' }, 404);
});
app.get('/doc', async (c) => {
  const r = await getDocument(c.env, c.req.query('file_path') ?? '');
  return r ? c.json(r) : c.json({ error: 'not found' }, 404);
});

app.get('/stats', async (c) => {
  const db = c.env.DB;
  const [docs, secs, emb, last, fails, vec] = await Promise.all([
    db.prepare('SELECT COUNT(*) n FROM docs').first<{ n: number }>(),
    db.prepare('SELECT COUNT(*) n FROM sections').first<{ n: number }>(),
    db.prepare('SELECT COUNT(*) n FROM sections WHERE embedding IS NOT NULL').first<{ n: number }>(),
    db.prepare("SELECT upstream_commit, created_at FROM ingest_log WHERE status='ok' ORDER BY id DESC LIMIT 1").first(),
    db.prepare("SELECT file_path,action,error,created_at FROM ingest_log WHERE status='failed' ORDER BY id DESC LIMIT 10").all(),
    c.env.VECTORS.describe().catch(() => null),
  ]);
  return c.json({ docs: docs?.n ?? 0, sections: secs?.n ?? 0, sections_embedded: emb?.n ?? 0, last_ingest: last, recent_failures: fails.results, vectorize: vec });
});

// ---------- MCP (Streamable HTTP, stateless) ----------
const MCP_TOOLS = [
  {
    name: 'search_knowledge',
    description: "Search Astraler's PM knowledge base (team playbooks, the CPO's PRD and bets guidelines, Amplitude setup guides, product frameworks). Hybrid semantic + keyword, Vietnamese or English. Returns sections; read one in full with get_section.",
    inputSchema: {
      type: 'object',
      properties: {
        q: { type: 'string', description: 'Question or keywords, Vietnamese or English' },
        file_path: { type: 'string', description: 'Only search inside this document (from list_documents)' },
        k: { type: 'number', description: 'Number of results, 1-30, default 8' },
        mode: { type: 'string', enum: ['hybrid', 'semantic', 'keyword'] },
      },
      required: ['q'],
    },
  },
  { name: 'get_section', description: 'Full text of one section by id (from search_knowledge), with the source document and its provenance. For an [IMAGE] result it also returns the image itself and a 1-hour link the user can open.',
    inputSchema: { type: 'object', properties: { id: { type: 'string' } }, required: ['id'] } },
  { name: 'get_document', description: 'Full text of one document by file_path, with provenance (Confluence page, author, date fetched).',
    inputSchema: { type: 'object', properties: { file_path: { type: 'string' } }, required: ['file_path'] } },
  { name: 'list_documents', description: 'List every document in the knowledge base: title, file_path, source page, author, date fetched.',
    inputSchema: { type: 'object', properties: {} } },
];

type RpcReq = { jsonrpc: '2.0'; id?: string | number | null; method: string; params?: any };
const rpcOk = (id: RpcReq['id'], result: unknown) => ({ jsonrpc: '2.0', id: id ?? null, result });
const rpcErr = (id: RpcReq['id'], code: number, message: string) => ({ jsonrpc: '2.0', id: id ?? null, error: { code, message } });
const textResult = (text: string, isError = false) => ({ content: [{ type: 'text', text }], isError });

async function mcpHandle(env: Env, m: RpcReq): Promise<object | null> {
  if (m.id === undefined) return null;
  switch (m.method) {
    case 'initialize':
      return rpcOk(m.id, { protocolVersion: m.params?.protocolVersion ?? '2025-03-26', capabilities: { tools: {} }, serverInfo: { name: 'astraler-pm-kb', version: '1.0.0' } });
    case 'ping': return rpcOk(m.id, {});
    case 'tools/list': return rpcOk(m.id, { tools: MCP_TOOLS });
    case 'tools/call': {
      const { name, arguments: a = {} } = m.params ?? {};
      try {
        if (name === 'search_knowledge') {
          if (!String(a.q ?? '').trim()) return rpcOk(m.id, textResult('q required', true));
          const { results, took_ms } = await search(env, a as SearchParams);
          const lines = results.map((r, i) => `${i + 1}. ${r.kind === 'image' ? '[IMAGE] ' : ''}${r.doc_title}${r.heading_path ? ' › ' + r.heading_path : ''}${r.part ? ` (part ${r.part + 1})` : ''}\n   id ${r.id} · ${r.file_path} · score ${r.score}\n   ${r.snippet.replace(/\s+/g, ' ')}`);
          return rpcOk(m.id, textResult(`${results.length} results (${took_ms}ms)\n\n${lines.join('\n\n')}`));
        }
        if (name === 'get_section') {
          const r = await getSection(env, String(a.id ?? ''));
          if (!r) return rpcOk(m.id, textResult('not found', true));
          const content: object[] = [{ type: 'text', text: JSON.stringify(r.out, null, 2) }];
          if (r.meta.kind === 'image' && r.meta.image_key) {
            const obj = await env.RAW.get(r.meta.image_key);
            // the image itself, so the model reads the original rather than only its description
            if (obj) content.push({ type: 'image', data: bytesToB64(await obj.arrayBuffer()), mimeType: r.meta.image_mime ?? 'image/png' });
          }
          return rpcOk(m.id, { content, isError: false });
        }
        if (name === 'get_document') {
          const r = await getDocument(env, String(a.file_path ?? ''));
          return rpcOk(m.id, r ? textResult(`${JSON.stringify(r.doc, null, 2)}\n\n${r.text}`) : textResult('not found', true));
        }
        if (name === 'list_documents') {
          const r = await env.DB.prepare('SELECT title,file_path,source,space,page_id,author,fetched_at,section_count FROM docs ORDER BY file_path').all();
          return rpcOk(m.id, textResult(JSON.stringify(r.results, null, 2)));
        }
        return rpcErr(m.id, -32602, `unknown tool: ${name}`);
      } catch (e) {
        return rpcOk(m.id, textResult(e instanceof Error ? e.message : String(e), true));
      }
    }
    default: return rpcErr(m.id, -32601, `method not found: ${m.method}`);
  }
}

async function mcpRequest(env: Env, req: Request): Promise<Response> {
  if (req.method !== 'POST') return new Response(null, { status: 405 });
  let body: RpcReq | RpcReq[];
  try { body = await req.json(); } catch { return Response.json(rpcErr(null, -32700, 'parse error'), { status: 400 }); }
  if (Array.isArray(body)) {
    const out = (await Promise.all(body.map((m) => mcpHandle(env, m)))).filter(Boolean);
    return out.length ? Response.json(out) : new Response(null, { status: 202 });
  }
  const out = await mcpHandle(env, body);
  return out ? Response.json(out) : new Response(null, { status: 202 });
}

// ---------- OAuth: /authorize signs in with the API key ----------
const esc = (v: string) => v.replace(/[&<>"']/g, (ch) => `&#${ch.charCodeAt(0)};`);
const PAGE_CSP = "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'";

function consentPage(d: Awaited<ReturnType<OAuthHelpers['describeConsent']>>, handle: string, error?: string): string {
  const origin = d.clientDomain ? `Công bố bởi <strong>${esc(d.clientDomain)}</strong>.` : 'Ứng dụng này tự đăng ký, tên chưa được xác minh.';
  const scopes = d.scope.map((x) => `<li>${esc(x)}</li>`).join('');
  return `<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cấp quyền cho ${esc(d.clientName)}</title>
<style>body{font:16px/1.5 system-ui;max-width:28rem;margin:10vh auto;padding:0 1rem;color:#111}input,button{font:inherit;padding:.6rem .8rem;margin:.3rem 0}input{width:100%;box-sizing:border-box}button{cursor:pointer}.err{color:#b00020}</style>
<h1>Kho kiến thức PM Astraler</h1>
<p><strong>${esc(d.clientName)}</strong> muốn đọc kho kiến thức PM. ${origin} Token sẽ gửi tới <strong>${esc(d.redirectHost)}</strong>.</p>
${d.redirectIsLoopback ? '<p><strong>Quyền sẽ gửi tới một ứng dụng trên máy này.</strong> Chỉ tiếp tục nếu anh vừa mở đăng nhập từ ứng dụng đó.</p>' : ''}
<p>Quyền: <ul>${scopes}</ul></p>
${error ? `<p class="err">${esc(error)}</p>` : ''}
<form method="post">
  <input type="hidden" name="handle" value="${esc(handle)}">
  <input type="password" name="passphrase" placeholder="API key" autocomplete="current-password" required autofocus>
  <button name="decision" value="approve">Cho phép</button>
  <button name="decision" value="deny" formnovalidate>Từ chối</button>
</form></html>`;
}

async function authorize(req: Request, env: Env): Promise<Response> {
  const oauth = env.OAUTH_PROVIDER;
  const text = (msg: string, status = 400) => new Response(msg, { status, headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
  try {
    if (req.method === 'GET') {
      const r = await oauth.parseAuthRequest(req);
      const details = await oauth.describeConsent(r);
      const consent = await oauth.beginConsent(r);
      consent.headers.set('Content-Type', 'text/html; charset=utf-8');
      consent.headers.set('Content-Security-Policy', PAGE_CSP);
      return new Response(consentPage(details, consent.handle), { headers: consent.headers });
    }
    if (req.method !== 'POST') return text('method not allowed', 405);
    const form = await req.formData();
    const handle = String(form.get('handle') ?? '');
    if (form.get('decision') !== 'approve') {
      const denied = await oauth.denyConsent(req, handle);
      return new Response(null, { status: 302, headers: denied.headers });
    }
    const pass = String(form.get('passphrase') ?? '');
    if (!env.API_KEY || !pass || !(await safeEqual(pass, env.API_KEY))) {
      const r = await oauth.parseAuthRequest(req).catch(() => null);
      if (!r) return text('Phiên hết hạn, hãy bắt đầu lại từ ứng dụng.');
      const details = await oauth.describeConsent(r);
      const h = new Headers({ 'Content-Type': 'text/html; charset=utf-8', 'Content-Security-Policy': PAGE_CSP });
      return new Response(consentPage(details, handle, 'Sai API key.'), { status: 401, headers: h });
    }
    const approved = await oauth.approveConsent(req, handle, { scope: ['mcp:read'] });
    const { redirectTo } = await oauth.completeAuthorization({
      request: approved.request, userId: 'thien', metadata: {}, scope: approved.request.scope, props: { userId: 'thien' },
    });
    approved.headers.set('Location', redirectTo);
    return new Response(null, { status: 302, headers: approved.headers });
  } catch (e) {
    if (e instanceof AuthorizationError && e.redirectTo) return Response.redirect(e.redirectTo, 302);
    if (e instanceof AuthorizationError) return text(e.description ?? 'authorization error');
    if (e instanceof CimdFetchError) return text('Không xác minh được ứng dụng này.');
    throw e;
  }
}

// Built on first request because the public origin comes from the instance's env, not from code.
const makeProvider = (baseUrl: string) => new OAuthProvider<Env>({
  apiRoute: '/mcp',
  apiHandler: { fetch: (req: Request, env: Env) => mcpRequest(env, req) },
  defaultHandler: {
    fetch: (req: Request, env: Env, ctx: ExecutionContext) =>
      new URL(req.url).pathname === '/authorize' ? authorize(req, env) : app.fetch(req, env, ctx),
  },
  authorizeEndpoint: '/authorize',
  tokenEndpoint: '/oauth/token',
  clientRegistrationEndpoint: '/oauth/register',
  clientIdMetadataDocumentEnabled: true,
  scopesSupported: ['mcp:read'],
  requiredScopes: ['mcp:read'],
  resourceMetadata: { resource: `${baseUrl}/mcp`, authorization_servers: [baseUrl] },
});
let provider: ReturnType<typeof makeProvider> | undefined;

// Bearer API key works on /mcp directly (Claude Code, scripts); everything else goes through the OAuth provider.
export default {
  async fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    if (req.method === 'GET' && new URL(req.url).pathname.startsWith('/img/')) return serveSignedImage(req, env);
    if (new URL(req.url).pathname === '/mcp') {
      const h = req.headers.get('Authorization') ?? '';
      const tok = h.startsWith('Bearer ') ? h.slice(7) : '';
      if (env.API_KEY && tok && (await safeEqual(tok, env.API_KEY))) return mcpRequest(env, req);
    }
    provider ??= makeProvider(env.BASE_URL);
    return provider.fetch(req, env, ctx);
  },
};
