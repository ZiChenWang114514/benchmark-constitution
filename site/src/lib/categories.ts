import type { Locale } from '../i18n';
import { SECTIONS } from './chapters';
import { loadIndex } from './data';
import { page } from './format';
import { sectionSlug } from './sections';
import { CATEGORY_LABELS } from './category-labels';
import { isInCollection, loadScopeRegistry, scopeById } from './scope';

/** Dossiers that are not registry rows. Categories follow each dossier's own summary. */
export const DOSSIER_ONLY_CATEGORY: Record<string, string> = {
  'arc-challenge': '综合知识与推理',
  realworldqa: '三维与空间理解',
  'furniture-assembly': '视觉推理（数学、谜题、直觉与因果）',
  hss: '视觉推理（数学、谜题、直觉与因果）',
  'prbench-finance': '金融、法律与专业推理',
  'prbench-legal': '金融、法律与专业推理',
  'julius-deepfinance': '专业知识工作与办公智能体',
};

export type CatalogEntry = {
  id: string;
  name: string;
  domain: string;
  category: string;
  description: string;
  dossier: string;
  paper: string;
};

export type CategoryGroup = {
  category: string;
  slug: string;
  items: CatalogEntry[];
};

export type DomainCatalog = {
  id: string;
  slug: string;
  count: number;
  groups: CategoryGroup[];
};

export function categoryLabel(category: string, locale: Locale): string {
  if (locale === 'zh') return category;
  const label = CATEGORY_LABELS[category];
  if (!label) throw new Error(`缺少分类译文：${category}`);
  return label.en;
}

export function categoryAnchor(category: string): string {
  const label = CATEGORY_LABELS[category];
  if (!label) throw new Error(`缺少分类锚点：${category}`);
  return label.slug;
}

export function categoryHref(domain: string, category?: string | null): string {
  const path = page(`categories/${sectionSlug(domain)}`);
  if (!category) return path;
  return `${path}#${categoryAnchor(category)}`;
}

export function llmCatalog(): CatalogEntry[] {
  const known = new Map(loadIndex().benchmarks.map((item) => [item.id, item]));
  const entries: CatalogEntry[] = [];
  const seen = new Set<string>();
  for (const item of loadScopeRegistry().items) {
    if (item.llm_scope !== 'llm' || !item.domain || !item.category) continue;
    seen.add(item.id);
    entries.push({
      id: item.id,
      name: item.name,
      domain: item.domain,
      category: item.category,
      description: item.description_zh || '',
      dossier: known.has(item.id) ? page(`benchmarks/${item.id}`) : '',
      paper: item.paper_url || '',
    });
  }
  for (const item of loadIndex().benchmarks) {
    if (seen.has(item.id) || !isInCollection(item.id)) continue;
    const category = DOSSIER_ONLY_CATEGORY[item.id];
    if (!category || !item.section) continue;
    entries.push({
      id: item.id,
      name: item.name,
      domain: item.section,
      category,
      description: item.summary || '',
      dossier: page(`benchmarks/${item.id}`),
      paper: '',
    });
  }
  return entries;
}

export function domainCatalogs(): DomainCatalog[] {
  const byDomain = new Map<string, CatalogEntry[]>();
  for (const entry of llmCatalog()) {
    const list = byDomain.get(entry.domain) ?? [];
    list.push(entry);
    byDomain.set(entry.domain, list);
  }
  const order = [...SECTIONS.map((section) => section.id), '其他'];
  const domains: DomainCatalog[] = [];
  for (const id of order) {
    const items = byDomain.get(id);
    if (!items?.length) continue;
    const byCategory = new Map<string, CatalogEntry[]>();
    for (const item of items) {
      const list = byCategory.get(item.category) ?? [];
      list.push(item);
      byCategory.set(item.category, list);
    }
    const groups = [...byCategory.entries()]
      .sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0], 'zh'))
      .map(([category, group]) => ({
        category,
        slug: categoryAnchor(category),
        items: group.sort((a, b) => a.name.localeCompare(b.name, 'en')),
      }));
    domains.push({ id, slug: sectionSlug(id), count: items.length, groups });
  }
  for (const [id, items] of byDomain) {
    if (domains.some((domain) => domain.id === id)) continue;
    domains.push({
      id,
      slug: sectionSlug(id),
      count: items.length,
      groups: [],
    });
  }
  return domains;
}

export function dossierCategory(id: string): { domain: string; category: string } | null {
  const scoped = scopeById(id);
  if (scoped?.llm_scope === 'llm' && scoped.domain && scoped.category) {
    return { domain: scoped.domain, category: scoped.category };
  }
  if (scoped?.llm_scope === 'non_llm') return null;
  const category = DOSSIER_ONLY_CATEGORY[id];
  const index = loadIndex().benchmarks.find((item) => item.id === id);
  if (!category || !index?.section) return null;
  return { domain: index.section, category };
}
