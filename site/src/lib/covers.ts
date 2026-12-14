function esc(value: string): string {
  return value.replace(/[&<>"']/g, (char) => (
    { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[char] || char
  ));
}

export function newsCover(options: {
  name: string;
  tone: string;
  toneDark?: string;
  score: number | null;
  heat: number | null;
  heatMax: number;
  wide?: boolean;
  /** Small line above the name, e.g. "Related benchmark". */
  kicker?: string;
  /** Visible label for the bar, e.g. "Academic impact 64.9". Required whenever a number is drawn. */
  metricLabel?: string;
  /** Full sentence read by screen readers. */
  aria?: string;
}): string {
  const width = options.wide ? 640 : 360;
  const height = options.wide ? 220 : 140;
  const name = options.name.length > 28 ? `${options.name.slice(0, 26)}…` : options.name;
  const accentStyle = `--cover-light:${options.tone};--cover-dark:${options.toneDark ?? options.tone}`;
  const lines = [];
  for (let i = -height; i < width; i += 18) {
    lines.push(`<line class="cover-stripe" x1="${i}" y1="0" x2="${i + height}" y2="${height}" stroke="${options.tone}" stroke-opacity="0.22" stroke-width="2" />`);
  }
  let metric = '';
  if (options.score != null) {
    const bar = Math.max(8, Math.min(width - 36, ((width - 36) * options.score) / 100));
    metric = `<rect x="18" y="${height - 28}" width="${width - 36}" height="8" rx="4" fill="var(--paper-2, #fffdf8)" fill-opacity="0.72" /><rect class="cover-bar" x="18" y="${height - 28}" width="${bar.toFixed(1)}" height="8" rx="4" fill="${options.tone}" /><text x="${width - 18}" y="${height - 36}" text-anchor="end" fill="var(--ink, #1b1916)" font-size="13">${esc(options.metricLabel ?? options.score.toFixed(1))}</text>`;
  } else if (options.heat != null && options.heatMax > 0) {
    const bar = Math.max(8, Math.min(width - 36, ((width - 36) * options.heat) / options.heatMax));
    metric = `<rect x="18" y="${height - 28}" width="${width - 36}" height="8" rx="4" fill="var(--paper-2, #fffdf8)" fill-opacity="0.72" /><rect class="cover-bar" x="18" y="${height - 28}" width="${bar.toFixed(1)}" height="8" rx="4" fill="${options.tone}" /><text x="${width - 18}" y="${height - 36}" text-anchor="end" fill="var(--ink, #1b1916)" font-size="13">${esc(options.metricLabel ?? String(options.heat))}</text>`;
  }
  return `<svg class="news-cover" style="${accentStyle}" viewBox="0 0 ${width} ${height}" role="img" aria-label="${esc(options.aria ?? name)}"><rect class="cover-surface" width="${width}" height="${height}" fill="var(--amber-tint, #f8e7b8)" />${lines.join('')}${options.kicker ? `<text x="18" y="26" fill="var(--ink, #1b1916)" font-size="13" font-weight="600">${esc(options.kicker)}</text>` : ''}<text x="18" y="${metric ? height - 48 : height / 2}" fill="var(--ink, #1b1916)" font-size="${options.wide ? 28 : 20}" font-family="Newsreader, serif">${esc(name)}</text>${metric}</svg>`;
}
