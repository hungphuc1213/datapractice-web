// apps/web/src/components/problems/FilterSidebar.tsx
"use client";

import clsx from "clsx";
import { Search, X } from "lucide-react";
import type { Difficulty, ProblemStatus } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";

export interface Filters {
  difficulties: Difficulty[]; // empty = all
  status: ProblemStatus | "all";
  q: string;
}

export const EMPTY_FILTERS: Filters = { difficulties: [], status: "all", q: "" };

const DIFFS: { id: Difficulty; dot: string; active: string }[] = [
  { id: "easy", dot: "bg-emerald-500", active: "border-emerald-300 bg-emerald-50 text-emerald-800" },
  { id: "medium", dot: "bg-amber-500", active: "border-amber-300 bg-amber-50 text-amber-800" },
  { id: "hard", dot: "bg-rose-500", active: "border-rose-300 bg-rose-50 text-rose-800" },
];

const STATUSES: { id: Filters["status"]; label: Key }[] = [
  { id: "all", label: "filter.all" },
  { id: "todo", label: "filter.todo" },
  { id: "attempted", label: "filter.attempted" },
  { id: "solved", label: "filter.solved" },
];

export function FilterSidebar({
  filters,
  onChange,
  counts,
}: {
  filters: Filters;
  onChange: (f: Filters) => void;
  counts: Record<Difficulty, number>;
}) {
  const { t } = useI18n();
  const dirty = filters.difficulties.length > 0 || filters.status !== "all" || filters.q !== "";
  const toggle = (d: Difficulty) =>
    onChange({
      ...filters,
      difficulties: filters.difficulties.includes(d)
        ? filters.difficulties.filter((x) => x !== d)
        : [...filters.difficulties, d],
    });

  return (
    <aside className="space-y-4 lg:sticky lg:top-20 lg:self-start">
      <div className="relative">
        <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-stone-400" />
        <input
          value={filters.q}
          onChange={(e) => onChange({ ...filters, q: e.target.value })}
          placeholder={t("filter.search")}
          className="w-full rounded-xl border border-stone-200 bg-white py-2 pl-9 pr-3 text-sm outline-none focus:border-brand-400 focus:ring-2 focus:ring-brand-100"
        />
      </div>

      <section className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm">
        <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-stone-500">{t("filter.difficulty")}</h3>
        <div className="space-y-1.5">
          {DIFFS.map(({ id, dot, active }) => {
            const on = filters.difficulties.includes(id);
            return (
              <button
                key={id}
                onClick={() => toggle(id)}
                className={clsx(
                  "flex w-full items-center gap-2 rounded-lg border px-3 py-2 text-sm font-medium transition",
                  on ? active : "border-transparent text-stone-700 hover:bg-stone-50",
                )}
                aria-pressed={on}
              >
                <span className={clsx("h-2.5 w-2.5 rounded-full", dot)} />
                {t(`diff.${id}` as Key)}
                <span className="ml-auto text-xs text-stone-400">{counts[id]}</span>
              </button>
            );
          })}
        </div>

        <h3 className="mb-2 mt-5 text-xs font-semibold uppercase tracking-wider text-stone-500">{t("filter.status")}</h3>
        <div className="grid grid-cols-2 gap-1.5">
          {STATUSES.map(({ id, label }) => (
            <button
              key={id}
              onClick={() => onChange({ ...filters, status: id })}
              className={clsx(
                "rounded-lg px-2 py-1.5 text-xs font-medium transition",
                filters.status === id ? "bg-brand-gradient text-white shadow-sm" : "bg-stone-100 text-stone-600 hover:bg-stone-200",
              )}
            >
              {t(label)}
            </button>
          ))}
        </div>

        {dirty && (
          <button
            onClick={() => onChange(EMPTY_FILTERS)}
            className="mt-4 flex items-center gap-1 text-xs font-medium text-brand-700 hover:underline"
          >
            <X className="h-3.5 w-3.5" /> {t("filter.clear")}
          </button>
        )}
      </section>
    </aside>
  );
}
