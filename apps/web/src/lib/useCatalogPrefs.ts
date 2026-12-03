// apps/web/src/lib/useCatalogPrefs.ts
// /courses filters (type, view, search) kept in the URL (shareable link) and in localStorage (restored on the
// next visit). The URL wins over the stored value. Read in an effect, not with useSearchParams, so the page
// needs no Suspense boundary.
"use client";

import { useCallback, useEffect, useState } from "react";
import { COURSE_TYPES, type CourseType } from "./courses";

export type CatalogView = "roadmap" | "grid";
export type CatalogPrefs = { type: CourseType | "all"; view: CatalogView; q: string };

const KEY = "lydata.courses.prefs";
const DEFAULTS: CatalogPrefs = { type: "all", view: "roadmap", q: "" };
const TYPES = new Set<string>(COURSE_TYPES.map((t) => t.key));

function clean(raw: Partial<Record<keyof CatalogPrefs, unknown>>): Partial<CatalogPrefs> {
  const out: Partial<CatalogPrefs> = {};
  if (typeof raw.type === "string" && (raw.type === "all" || TYPES.has(raw.type))) out.type = raw.type as CatalogPrefs["type"];
  if (raw.view === "roadmap" || raw.view === "grid") out.view = raw.view;
  if (typeof raw.q === "string") out.q = raw.q.slice(0, 80);
  return out;
}

export function useCatalogPrefs(): [CatalogPrefs, (patch: Partial<CatalogPrefs>) => void] {
  const [prefs, setPrefs] = useState<CatalogPrefs>(DEFAULTS);

  useEffect(() => {
    let stored: Partial<CatalogPrefs> = {};
    try {
      stored = clean(JSON.parse(window.localStorage.getItem(KEY) ?? "{}"));
    } catch {
      /* storage unavailable or corrupt */
    }
    const url = new URLSearchParams(window.location.search);
    const fromUrl = clean({ type: url.get("type") ?? undefined, view: url.get("view") ?? undefined, q: url.get("q") ?? undefined });
    setPrefs({ ...DEFAULTS, ...stored, ...fromUrl });
  }, []);

  const update = useCallback((patch: Partial<CatalogPrefs>) => {
    setPrefs((prev) => {
      const next = { ...prev, ...patch };
      try {
        window.localStorage.setItem(KEY, JSON.stringify({ type: next.type, view: next.view }));
      } catch {
        /* ignore */
      }
      const url = new URL(window.location.href);
      for (const [k, v] of Object.entries(next) as [keyof CatalogPrefs, string][]) {
        if (v && v !== DEFAULTS[k]) url.searchParams.set(k, v);
        else url.searchParams.delete(k);
      }
      window.history.replaceState(window.history.state, "", url.toString());
      return next;
    });
  }, []);

  return [prefs, update];
}
