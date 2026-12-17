// apps/web/src/lib/usePageTitle.ts
// Browser tab title for client pages (UX review 2026-12-15: every tab read "LYDATA", so several open problems
// or lessons could not be told apart). Restores the site title when the page unmounts.
import { useEffect } from "react";

export const SITE_TITLE = "LYDATA";

export function usePageTitle(title: string | null | undefined) {
  useEffect(() => {
    if (!title) return;
    document.title = `${title} · ${SITE_TITLE}`;
    return () => {
      document.title = SITE_TITLE;
    };
  }, [title]);
}
