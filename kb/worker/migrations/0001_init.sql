-- astraler-pm-kb: team PM knowledge, one row per document section.
CREATE TABLE docs (
  file_path TEXT PRIMARY KEY,          -- path relative to the source root, e.g. Playbook/PRD Guideline and Template.md
  title TEXT NOT NULL,
  file_hash TEXT NOT NULL,             -- sha256 of the file bytes
  source TEXT,                         -- confluence | pdf | deck | null
  space TEXT,
  page_id TEXT,
  author TEXT,
  fetched_at TEXT,                     -- when the upstream copy was taken
  provenance_note TEXT,
  upstream_repo TEXT,
  upstream_commit TEXT,
  section_count INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE sections (
  id TEXT PRIMARY KEY,                 -- sha256(file_path|heading_path|ord|part)[0:32]
  file_path TEXT NOT NULL REFERENCES docs(file_path),
  doc_title TEXT NOT NULL,
  heading_path TEXT NOT NULL,
  ord INTEGER NOT NULL,
  part INTEGER NOT NULL DEFAULT 0,
  body TEXT NOT NULL,
  content_hash TEXT NOT NULL,          -- sha256(doc_title|heading_path|body): re-embed only when it changes
  embedding BLOB,                      -- 1024 x float32 LE, so Vectorize can be rebuilt without re-embedding
  embedding_model TEXT DEFAULT '@cf/baai/bge-m3',
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX idx_sections_file ON sections(file_path, ord, part);

CREATE VIRTUAL TABLE sections_fts USING fts5(
  doc_title, heading_path, body, content='sections', content_rowid='rowid', tokenize='unicode61 remove_diacritics 2'
);
CREATE TRIGGER sections_ai AFTER INSERT ON sections BEGIN
  INSERT INTO sections_fts(rowid, doc_title, heading_path, body) VALUES (new.rowid, new.doc_title, new.heading_path, new.body);
END;
CREATE TRIGGER sections_ad AFTER DELETE ON sections BEGIN
  INSERT INTO sections_fts(sections_fts, rowid, doc_title, heading_path, body) VALUES ('delete', old.rowid, old.doc_title, old.heading_path, old.body);
END;
CREATE TRIGGER sections_au AFTER UPDATE ON sections BEGIN
  INSERT INTO sections_fts(sections_fts, rowid, doc_title, heading_path, body) VALUES ('delete', old.rowid, old.doc_title, old.heading_path, old.body);
  INSERT INTO sections_fts(rowid, doc_title, heading_path, body) VALUES (new.rowid, new.doc_title, new.heading_path, new.body);
END;

CREATE TABLE ingest_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  file_path TEXT NOT NULL,
  file_hash TEXT,
  action TEXT NOT NULL CHECK (action IN ('ingest','delete')),
  status TEXT NOT NULL CHECK (status IN ('ok','skipped','failed')),
  sections INTEGER DEFAULT 0,
  embedded INTEGER DEFAULT 0,
  deleted INTEGER DEFAULT 0,
  upstream_commit TEXT,
  error TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX idx_ingest_file ON ingest_log(file_path, file_hash);
