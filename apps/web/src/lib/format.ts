// apps/web/src/lib/format.ts
import type { Difficulty, Verdict } from "./api/models";
import type { Key } from "./i18n";

type T = (k: Key, vars?: Record<string, string | number>) => string;

export const BRAND = "LYDATA";

export const VERDICT_LABEL: Record<Verdict, string> = {
  AC: "Accepted",
  WA: "Wrong Answer",
  RE: "Runtime Error",
  TLE: "Time Limit Exceeded",
  MLE: "Memory Limit Exceeded",
  CE: "Compile Error",
  SE: "System Error",
};

export const DIFFICULTY_LABEL: Record<Difficulty, string> = { easy: "Easy", medium: "Medium", hard: "Hard" };

export const TYPE_LABEL = { sql: "SQL", python: "Python", excel: "Excel", git: "Git", pbi: "Power BI" } as const;

export const DIALECT_LABEL = { sql: "PostgreSQL 16", python: "Python 3.12", excel: "Excel", git: "Git", pbi: "DAX / Power Query" } as const;

export function initials(name: string, email: string): string {
  const source = name.trim() || email;
  const parts = source.split(/[\s@._-]+/).filter(Boolean);
  return ((parts[0]?.[0] ?? "") + (parts[1]?.[0] ?? "")).toUpperCase() || "?";
}

/** Public name: the chosen display name, else "Hứa Lý Thị Thảo" -> "Thảo H.". Mirrors apps/api/app/services/names.py. */
export function publicName(fullName: string, displayName = ""): string {
  const chosen = displayName.split(/\s+/).filter(Boolean).join(" ");
  if (chosen) return chosen;
  const parts = fullName.split(/\s+/).filter(Boolean);
  if (!parts.length) return "Learner";
  if (parts.length === 1) return parts[0];
  return `${parts[parts.length - 1]} ${parts[0][0].toUpperCase()}.`;
}

/** Dates in the UI language: 30/11/2026 (vi) or Nov 30, 2026 (en) — audit: no more US-only "11/30/2026". */
function uiLang(): string {
  return typeof document !== "undefined" ? document.documentElement.lang || "en" : "en";
}

export function formatDate(iso: string | Date, lang: string = uiLang(), opts: Intl.DateTimeFormatOptions = { day: "2-digit", month: "2-digit", year: "numeric" }): string {
  const d = typeof iso === "string" ? new Date(iso) : iso;
  const locale = lang === "vi" ? "vi-VN" : "en-GB";
  return new Intl.DateTimeFormat(locale, opts).format(d);
}

export function formatDateTime(iso: string | Date, lang: string = uiLang()): string {
  return formatDate(iso, lang, { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" });
}

/** "5 min ago" in the learner's language when `t` is given (pass useI18n().t), English otherwise. */
export function timeAgo(iso: string, t?: T, lang?: string): string {
  const s = Math.max(0, Math.round((Date.now() - new Date(iso).getTime()) / 1000));
  if (s < 60) return t ? t("time.justNow") : "just now";
  const m = Math.round(s / 60);
  if (m < 60) return t ? t("time.min", { n: m }) : `${m} min ago`;
  const h = Math.round(m / 60);
  if (h < 24) return t ? t("time.hour", { n: h }) : `${h} h ago`;
  const d = Math.round(h / 24);
  return d < 30 ? (t ? t("time.day", { n: d }) : `${d} d ago`) : formatDate(iso, lang ?? uiLang());
}

export function formatClock(totalSeconds: number): string {
  const h = Math.floor(totalSeconds / 3600);
  const m = Math.floor((totalSeconds % 3600) / 60);
  const s = totalSeconds % 60;
  const mm = h > 0 ? String(m).padStart(2, "0") : String(m);
  return `${h > 0 ? `${h}:` : ""}${mm}:${String(s).padStart(2, "0")}`;
}
