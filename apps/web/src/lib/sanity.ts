// apps/web/src/lib/sanity.ts — chữ giao diện + thông tin khóa học sửa trên Sanity (architecture.md §12).
// Chỉ dùng ở server (layout.tsx, không import từ client component). Đọc document public (uiSection, course), không token.
// Cache theo tag "sanity" (Sanity webhook -> POST /revalidate/sanity), tự làm mới sau 1 giờ.
// Lỗi mạng / Sanity tắt / UI_TEXT_SOURCE=off -> không ghi đè gì, web dùng chữ mặc định trong lib/i18n*.ts.

export type FaqItem = { question: string; questionVi: string; answer: string; answerVi: string };
export type UiOverrides = { en: Record<string, string>; vi: Record<string, string>; faq: FaqItem[] };

export const EMPTY_OVERRIDES: UiOverrides = { en: {}, vi: {}, faq: [] };

const PROJECT_ID = process.env.SANITY_PROJECT_ID || "1tukyhzu";
const DATASET = process.env.SANITY_DATASET || "production";
const QUERY = `{
  "sections": *[_type == "uiSection"] | order(page asc, order asc){ section, strings[]{ key, placeholders, en, vi }, faq[]{ question, questionVi, answer, answerVi } },
  "courses": *[_type == "course"]{ key, title, titleVi, tagline, taglineVi, description, descriptionVi, short, shortVi, skills, skillsVi }
}`;

type UiString = { key?: string; placeholders?: string[]; en?: string; vi?: string };
type Section = { section?: string; strings?: UiString[]; faq?: Partial<FaqItem>[] };
type Course = Record<string, unknown> & { key?: string };

const PLACEHOLDER = /\{[a-zA-Z0-9_]+\}/g;
const placeholders = (s: string) => Array.from(new Set(s.match(PLACEHOLDER) ?? [])).sort().join(",");
const clean = (v: unknown) => (typeof v === "string" ? v.trim() : "");

/** Sanity -> key i18n. Bỏ ô trống và ô sai biến {x} so với bản gốc (giữ chữ mặc định). */
export function toOverrides(data: { sections?: Section[]; courses?: Course[] }): UiOverrides {
  const out: UiOverrides = { en: {}, vi: {}, faq: [] };
  for (const sec of data.sections ?? []) {
    for (const s of sec.strings ?? []) {
      if (!s.key) continue;
      const want = [...(s.placeholders ?? [])].sort().join(",");
      for (const lang of ["en", "vi"] as const) {
        const text = clean(s[lang]);
        if (text && placeholders(text) === want) out[lang][s.key] = text;
      }
    }
    for (const f of sec.faq ?? []) {
      const item = { question: clean(f.question), questionVi: clean(f.questionVi), answer: clean(f.answer), answerVi: clean(f.answerVi) };
      if ((item.question || item.questionVi) && (item.answer || item.answerVi)) out.faq.push(item);
    }
  }
  for (const c of data.courses ?? []) {
    if (!c.key) continue;
    // "sql" was "SQL for Data Analysis" until the split into SQL Fundamentals + Intermediate SQL (2026-12-17):
    // a Sanity entry still describing the old course is ignored until it is edited in the Studio.
    if (c.key === "sql" && clean(c.title) === "SQL for Data Analysis") continue;
    for (const f of ["title", "tagline", "description", "short"]) {
      const en = clean(c[f]);
      const vi = clean(c[`${f}Vi`]);
      if (en) out.en[`course.${c.key}.${f}`] = en;
      if (vi) out.vi[`course.${c.key}.${f}`] = vi;
    }
    for (const [field, lang] of [["skills", "en"], ["skillsVi", "vi"]] as const) {
      const list = Array.isArray(c[field]) ? (c[field] as unknown[]).map(clean).filter(Boolean) : [];
      if (list.length) out[lang][`course.${c.key}.skills`] = list.join("|");
    }
  }
  return out;
}

export async function getUiOverrides(): Promise<UiOverrides> {
  if ((process.env.UI_TEXT_SOURCE ?? "sanity") === "off") return EMPTY_OVERRIDES;
  const url = `https://${PROJECT_ID}.api.sanity.io/v2025-01-01/data/query/${DATASET}?query=${encodeURIComponent(QUERY)}&perspective=published`;
  try {
    const res = await fetch(url, { next: { tags: ["sanity"], revalidate: 3600 }, signal: AbortSignal.timeout(5000) });
    if (!res.ok) throw new Error(`Sanity ${res.status}`);
    const body = (await res.json()) as { result?: { sections?: Section[]; courses?: Course[] } };
    return toOverrides(body.result ?? {});
  } catch (err) {
    console.error("[sanity] UI text not loaded, using built-in texts:", err);
    return EMPTY_OVERRIDES;
  }
}
