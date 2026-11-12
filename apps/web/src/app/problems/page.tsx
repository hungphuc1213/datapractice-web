// apps/web/src/app/problems/page.tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ChevronRight } from "lucide-react";
import { AppHeader } from "@/components/AppHeader";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { TopicListItem } from "@/lib/api/models";

export default function TopicsPage() {
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api.topics().then(setTopics).catch((e: Error) => setError(e.message));
  }, []);

  const solved = topics?.reduce((n, t) => n + t.solved_count, 0) ?? 0;
  const total = topics?.reduce((n, t) => n + t.problem_count, 0) ?? 0;

  return (
    <>
      <AppHeader />
      <main className="mx-auto max-w-6xl px-6 py-10">
        <div className="mb-8 flex items-end justify-between">
          <div>
            <h1 className="text-2xl font-bold tracking-tight">Problems</h1>
            <p className="mt-1 text-sm text-slate-500">Pick a topic, solve problems, get graded instantly.</p>
          </div>
          {topics && (
            <div className="text-right">
              <div className="text-2xl font-bold">
                {solved}
                <span className="text-base font-medium text-slate-400"> / {total}</span>
              </div>
              <div className="text-xs text-slate-500">solved</div>
            </div>
          )}
        </div>

        {error && <ErrorBox message={error} />}
        {!topics && !error && <PageLoading />}
        {topics && topics.length === 0 && <p className="text-sm text-slate-500">No topics published yet.</p>}

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {topics?.map((t, i) => {
            const pct = t.problem_count ? Math.round((100 * t.solved_count) / t.problem_count) : 0;
            return (
              <Link
                key={t.slug}
                href={`/problems/${t.slug}`}
                className="group flex flex-col rounded-xl border border-slate-200 bg-white p-5 transition hover:border-brand-500 hover:shadow-md"
              >
                <div className="mb-3 flex items-center justify-between">
                  <span className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                    Topic {i + 1}
                  </span>
                  <ChevronRight className="h-4 w-4 text-slate-300 transition group-hover:translate-x-0.5 group-hover:text-brand-600" />
                </div>
                <h2 className="text-[17px] font-semibold text-slate-900">{t.title}</h2>
                <p className="mt-1 line-clamp-2 flex-1 text-sm text-slate-500">{t.description}</p>
                <div className="mt-5">
                  <div className="mb-1 flex justify-between text-xs text-slate-500">
                    <span>
                      {t.solved_count}/{t.problem_count} solved
                    </span>
                    <span>{pct}%</span>
                  </div>
                  <div className="h-1.5 overflow-hidden rounded-full bg-slate-100">
                    <div className="h-full rounded-full bg-brand-600" style={{ width: `${pct}%` }} />
                  </div>
                </div>
              </Link>
            );
          })}
        </div>
      </main>
    </>
  );
}
