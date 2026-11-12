#!/usr/bin/env node
// Print the MCP tool names the Worker exposes, as JSON, for the plugin repo's validator
// (../scripts/knowledge-tools.json in astra-mobile-method). Reads MCP_TOOLS in worker/src/index.ts.
import { readFile } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const src = await readFile(join(dirname(fileURLToPath(import.meta.url)), '..', 'worker', 'src', 'index.ts'), 'utf8');
const block = src.split('const MCP_TOOLS', 2)[1]?.split('];', 1)[0];
if (!block) { console.error('MCP_TOOLS not found in worker/src/index.ts'); process.exit(1); }
const tools = [...block.matchAll(/name: '(\w+)'/g)].map((m) => m[1]);
console.log(JSON.stringify({ source: 'knowledge/worker/src/index.ts', tools }, null, 2));
