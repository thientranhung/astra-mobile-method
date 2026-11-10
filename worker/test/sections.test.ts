import { describe, it, expect } from 'vitest';
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { parseDoc, MAX_PART } from '../src/sections';

describe('parseDoc', () => {
  it('takes the first H1 as the title and builds heading paths', () => {
    const d = parseDoc('# Doc\n\nintro\n\n# Part 1\n\n## A\n\ntext a\n\n### A.1\n\ntext a1\n\n## B\n\ntext b\n', 'x');
    expect(d.title).toBe('Doc');
    expect(d.sections.map((s) => s.heading_path)).toEqual(['', 'Part 1 > A', 'Part 1 > A > A.1', 'Part 1 > B']);
    expect(d.sections[0].body).toBe('intro');
  });

  it('ignores # inside code fences and strips bold from headings', () => {
    const d = parseDoc('# T\n\n## **Bold** head\n\n```\n# not a heading\n```\n', 'x');
    expect(d.sections).toHaveLength(1);
    expect(d.sections[0].heading_path).toBe('Bold head');
    expect(d.sections[0].body).toContain('# not a heading');
  });

  it('splits long sections into parts no longer than MAX_PART', () => {
    const para = 'word '.repeat(150).trim();
    const d = parseDoc(`# T\n\n## Long\n\n${Array(10).fill(para).join('\n\n')}\n`, 'x');
    expect(d.sections.length).toBeGreaterThan(1);
    expect(d.sections.every((s) => s.body.length <= MAX_PART && s.heading_path === 'Long')).toBe(true);
    expect(d.sections.map((s) => s.part)).toEqual(d.sections.map((_, i) => i));
  });

  it('reads Confluence provenance', () => {
    const d = parseDoc('# Bets\n\n> **Fetched from Confluence 2026-09-17**, space `PM`, page `1508900878`, author Thomas Siegl, folder *X*.\n\n## A\n\nx\n', 'x');
    expect(d.provenance).toMatchObject({ source: 'confluence', space: 'PM', page_id: '1508900878', author: 'Thomas Siegl', fetched_at: '2026-09-17' });
  });
});

// Real corpus: every document yields sections, and no text is lost.
const RAW = process.env.KB_RAW_DIR;
describe.skipIf(!RAW || !existsSync(RAW))('real corpus', () => {
  const files: string[] = [];
  const walk = (d: string) => readdirSync(d).forEach((f) => { const p = join(d, f); statSync(p).isDirectory() ? walk(p) : p.endsWith('.md') && files.push(p); });
  if (RAW && existsSync(RAW)) walk(RAW);
  it.each(files)('%s', (f) => {
    const text = readFileSync(f, 'utf8');
    const d = parseDoc(text, f);
    expect(d.sections.length).toBeGreaterThan(0);
    const kept = d.sections.reduce((n, s) => n + s.body.replace(/\s/g, '').length, 0);
    const src = text.split('\n').filter((l) => !/^#{1,6}\s/.test(l)).join('').replace(/\s/g, '').length;
    expect(kept / src).toBeGreaterThan(0.97);
  });
});
