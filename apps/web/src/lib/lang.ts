// apps/web/src/lib/lang.ts
// The learner's language, readable outside React (API client). Set by lib/i18n.tsx.
export type Lang = "en" | "vi";
export const LANG_STORAGE_KEY = "lang";

export function storedLang(): Lang {
  if (typeof window === "undefined") return "en";
  try {
    return window.localStorage.getItem(LANG_STORAGE_KEY) === "vi" ? "vi" : "en";
  } catch {
    return "en";
  }
}
