// apps/web/src/lib/lang.ts
// The learner's language, readable outside React (API client). Set by lib/i18n.tsx.
export type Lang = "en" | "vi";
export const LANG_STORAGE_KEY = "lang";
export const DEFAULT_LANG: Lang = "vi";

export function storedLang(): Lang {
  // Vietnamese is the default; English only when the learner picked it.
  if (typeof window === "undefined") return DEFAULT_LANG;
  try {
    return window.localStorage.getItem(LANG_STORAGE_KEY) === "en" ? "en" : "vi";
  } catch {
    return DEFAULT_LANG;
  }
}
