import { readFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '../../..');

export type LlmScope = 'llm' | 'non_llm';

export type ScopedItem = {
  id: string;
  name: string;
  domain?: string | null;
  subdomain?: string | null;
  category?: string | null;
  llm_scope?: LlmScope | null;
  scope_reason?: string | null;
  provenance?: string | null;
  description_zh?: string | null;
  paper_url?: string | null;
  homepage?: string | null;
  github_url?: string | null;
  aliases?: string[];
  release_date?: string | null;
  metrics?: { citations?: number | null; gh_stars?: number | null };
};

type RegistryFile = { generated_at?: string; count?: number; items: ScopedItem[] };

let registry: RegistryFile | null = null;
let byId: Map<string, ScopedItem> | null = null;

export function loadScopeRegistry(): RegistryFile {
  if (!registry) {
    registry = JSON.parse(readFileSync(join(ROOT, 'data/registry/registry.json'), 'utf8')) as RegistryFile;
  }
  return registry;
}

export function scopeById(id: string): ScopedItem | undefined {
  if (!byId) byId = new Map(loadScopeRegistry().items.map((item) => [item.id, item]));
  return byId.get(id);
}

/**
 * Published collection. A dossier that is not in the registry stays listed.
 * non_llm entries stay on disk but are left out of lists, search, and boards.
 */
export function isInCollection(id: string): boolean {
  const item = scopeById(id);
  if (!item) return true;
  return item.llm_scope === 'llm';
}
