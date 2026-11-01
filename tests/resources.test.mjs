import { readFile } from 'node:fs/promises';
import assert from 'node:assert/strict';
import { test } from 'node:test';

test('resources offers GraphArch documentation through a complete resource card', async () => {
  const source = await readFile(new URL('../src/app/resources/page.tsx', import.meta.url), 'utf8');
  assert.match(source, /<a\s+href="https:\/\/ekgf\.github\.io\/grapharch\/"[\s\S]*?<Card[\s\S]*?<CardTitle[^>]*>\s*GraphArch\s*<\/CardTitle>[\s\S]*?<CardDescription>[\s\S]*?ontology[\s\S]*?PDF[\s\S]*?<\/CardDescription>[\s\S]*?<\/a>/);
});
