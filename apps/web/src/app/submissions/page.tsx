// apps/web/src/app/submissions/page.tsx
"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { AppHeader } from "@/components/AppHeader";
import { VerdictBadge } from "@/components/Badges";
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { SubmissionListItem } from "@/lib/api/models";
import { timeAgo } from "@/lib/format";

const PAGE = 30;

export default function SubmissionsPage() {
  const [items, setItems] = useState<SubmissionListItem[] | null>(null);
  const [mode, setMode] = useState<"" | "run" | "submit">("submit");
  const [error, setError] = useState<string | null>(null);
  const [more, setMore] = useState(false);
  const [loadingMore, setLoadingMore] = useState(false);

  const load = useCallback(
    async (before?: string) => {
      const page = await api.submissions({ mode: mode || undefined, before, limit: PAGE });
      setMore(page.length === PAGE);
      setItems((prev) => (before && prev ? [...prev, ...page] : page));
    },
    [mode],
  );

  useEffect(() => {
    setItems(null);
    load().catch((e: Error) => setError(e.message));
  }, [load]);

  async function loadMore() {
    if (!items?.length) return;
    setLoadingMore(true);
    await load(items[items.length - 1].created_at).catch((e: Error) => setError(e.message));
    setLoadingMore(false);
  }

  return (
    <>
      <AppHeader />
      <main className="mx-auto max-w-6xl px-6 py-10">
        <div className="mb-6 flex items-center justify-between">
          <h1 className="text-2xl font-bold tracking-tight">My submissions</h1>
          <div className="flex rounded-lg border border-slate-200 p-0.5 text-sm">
            {(["submit", "run", ""] as const).map((m) => (
              <button
                key={m || "all"}
                onClick={() => setMode(m)}
                className={`rounded-md px-3 py-1 ${mode === m ? "bg-slate-900 text-white" : "text-slate-600 hover:bg-slate-100"}`}
              >
                {m === "submit" ? "Submits" : m === "run" ? "Runs" : "All"}
              </button>
            ))}
          </div>
        </div>
        {error && <ErrorBox message={error} />}
        {!items && !error && <PageLoading />}
        {items && (
          <div className="overflow-hidden rounded-xl border border-slate-200">
            <table className="w-full text-sm">
              <thead className="bg-slate-50 text-left text-xs uppercase tracking-wider text-slate-500">
                <tr>
                  <th className="px-4 py-3">When</th>
                  <th className="px-4 py-3">Problem</th>
                  <th className="px-4 py-3">Mode</th>
                  <th className="px-4 py-3">Result</th>
                  <th className="px-4 py-3 text-right">Score</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100">
                {items.map((s) => (
                  <tr key={s.id} className="hover:bg-slate-50">
                    <td className="px-4 py-3 text-slate-500">
                      <Link href={`/submissions/${s.id}`} className="hover:text-brand-600">
                        {timeAgo(s.created_at)}
                      </Link>
                    </td>
                    <td className="px-4 py-3 font-medium">
                      <Link href={`/submissions/${s.id}`} className="hover:text-brand-600">
                        {s.problem_slug}
                      </Link>
                    </td>
                    <td className="px-4 py-3 capitalize text-slate-600">{s.mode}</td>
                    <td className="px-4 py-3">
                      {s.verdict ? <VerdictBadge verdict={s.verdict} /> : <span className="text-slate-500">{s.status}…</span>}
                    </td>
                    <td className="px-4 py-3 text-right text-slate-600">
                      {s.score === null ? "—" : Math.round(s.score)}
                    </td>
                  </tr>
                ))}
                {items.length === 0 && (
                  <tr>
                    <td colSpan={5} className="px-4 py-10 text-center text-slate-500">
                      No submissions yet.
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        )}
        {more && (
          <button
            onClick={loadMore}
            disabled={loadingMore}
            className="mx-auto mt-4 flex items-center gap-2 rounded-lg border border-slate-300 px-4 py-2 text-sm hover:bg-slate-50"
          >
            {loadingMore && <Spinner />} Load more
          </button>
        )}
      </main>
    </>
  );
}
