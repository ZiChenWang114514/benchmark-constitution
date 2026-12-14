import { currentLocale, t } from '../i18n';
import { benchmarksMentioned, type IndexBenchmark, type NewsItem } from './data';
import { loadHeat } from './boards';
import { sectionLabel, sectionSlug } from './sections';

/** Dates shown on the site are always YYYY-MM-DD. Anything else is shown as written. */
export function isoDate(value?: string | null): string {
  const match = /^(\d{4}-\d{2}-\d{2})/.exec((value || '').trim());
  return match ? match[1] : value || '';
}

/**
 * Rewrites raw ISO timestamps inside prose (2026-12-04T15:14:27Z) as "2026-12-04 15:14 UTC".
 * Only the display changes; the instant is the same, and a time with no zone is left untouched.
 */
export function readableTimestamps(text: string): string {
  return text.replace(
    /\b(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::\d{2}(?:\.\d+)?)?(Z|[+-]\d{2}:?\d{2})\b/g,
    (_match, day: string, hh: string, mm: string, zone: string) => `${day} ${hh}:${mm} ${zone === 'Z' ? 'UTC' : `UTC${zone}`}`,
  );
}

/** "Added 2026-12-13, happened 2026-12-11" with the locale's wording. */
export function newsDates(item: NewsItem): { added: string; happened: string; happenedKnown: boolean } {
  const locale = currentLocale();
  const added = t(locale, 'news.added', { date: isoDate(item.observed_date) });
  const known = !!item.event_date && item.event_date !== '待核实' && item.event_date !== 'Unverified';
  const happened = known ? t(locale, 'news.happened', { date: isoDate(item.event_date) }) : t(locale, 'news.happened_unverified');
  return { added, happened, happenedKnown: known };
}

let orgIndex: { org: string; needles: string[] }[] | null = null;

/** Organizations named in a news item, found from the frontier model list (model names and organization names). */
export function newsOrganizations(item: NewsItem): string[] {
  if (!orgIndex) {
    const byOrg = new Map<string, Set<string>>();
    for (const model of loadHeat()?.models ?? []) {
      if (!model.organization) continue;
      const set = byOrg.get(model.organization) ?? new Set<string>();
      set.add(model.organization);
      // The brand part of an organization name ("Google DeepMind" -> "Google", "Alibaba Qwen" -> "Qwen") also counts.
      for (const word of model.organization.split(/\s+/)) if (word.length > 2) set.add(word);
      set.add(model.name);
      byOrg.set(model.organization, set);
    }
    orgIndex = [...byOrg].map(([org, needles]) => ({ org, needles: [...needles] }));
  }
  const text = item.title;
  return orgIndex.filter(({ needles }) => needles.some((needle) => new RegExp(`(^|[^A-Za-z0-9])${needle.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}([^A-Za-z0-9]|$)`).test(text))).map(({ org }) => org);
}

export type NewsFacets = {
  type: string;
  sections: { slug: string; label: string }[];
  orgs: string[];
};

export function newsFacets(item: NewsItem, catalog: IndexBenchmark[]): NewsFacets {
  const locale = currentLocale();
  const hits = benchmarksMentioned(`${item.title}\n${item.body}`, catalog);
  const sections = [...new Map(hits.map((hit) => [sectionSlug(hit.section), sectionLabel(hit.section, locale)])).entries()].map(([slug, label]) => ({ slug, label }));
  return { type: item.type || t(locale, 'news.type_other'), sections, orgs: newsOrganizations(item) };
}

/**
 * What the picture on a news card shows. The benchmark is the first one named in the item;
 * `inTitle` is false when the headline is about something else and the benchmark only appears in the text.
 */
export function coverSubject(item: NewsItem, catalog: IndexBenchmark[]): { hit: IndexBenchmark | undefined; inTitle: boolean } {
  const inTitle = benchmarksMentioned(item.title, catalog)[0];
  if (inTitle) return { hit: inTitle, inTitle: true };
  return { hit: benchmarksMentioned(`${item.title}\n${item.body}`, catalog)[0], inTitle: false };
}

/**
 * The card body without a repeat of the headline. Some items open their text with the headline itself;
 * the card shows the headline once and the rest of the text (or nothing when nothing is left).
 */
export function bodyWithoutTitle(title: string, body: string): string {
  const clean = (value: string) => value.trim().replace(/[。.!！?？;；:：,，\s]+$/u, '');
  const head = clean(title);
  const text = body.trim();
  if (!head) return text;
  if (clean(text) === head) return '';
  if (text.startsWith(head)) return text.slice(head.length).replace(/^[。.!！?？;；:：,，\s]+/u, '').trim();
  return text;
}
