// apps/web/src/components/workspace/SubmissionsTab.tsx
"use client";

import { useEffect, useState } from "react";
import { ArrowLeft, Code2 } from "lucide-react";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { Submission, SubmissionListItem } from "@/lib/api/models";
import { timeAgo } from "@/lib/format";
import { VerdictBadge } from "../Badges";
import { SubmissionResult } from "../SubmissionResult";
import { ErrorBox, PageLoading } from "../ui/States";

export function SubmissionsTab({
  slug,
  refreshKey,
  onLoadCode,
}: {
  slug: string;
  refreshKey: number;
  onLoadCode: (code: string) => void;
}) {
  const [items, setItems] = useState<SubmissionListItem[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [selected, setSelected] = useState<Submission | null>(null);
  const [showRuns, setShowRuns] = useState(false);

  useEffect(() => {
    api
      .submissions({ problem_slug: slug, mode: showRuns ? undefined : "submit", limit: 50 })
      .then(setItems)
      .catch((e: Error) => setError(e.message));
  }, [slug, refreshKey, showRuns]);

  async function open(id: string) {
    try {
      setSelected(await api.submission(id));
    } catch (e) {
      setError((e as Error).message);
    }
  }

  if (selected) {
    return (
      <div className="space-y-4 pb-10">
        <div className="flex items-center justify-between">
          <button onClick={() => setSelected(null)} className="flex items-center gap-1 text-sm text-slate-500 hover:text-slate-900">
            <ArrowLeft className="h-4 w-4" /> All submissions
          </button>
          <button
            onClick={() => onLoadCode(selected.code)}
            className="flex items-center gap-1.5 rounded-lg border border-slate-300 px-3 py-1.5 text-sm font-medium hover:bg-slate-50"
          >
            <Code2 className="h-4 w-4" /> Load into editor
          </button>
        </div>
        <p className="text-xs text-slate-500">
          <span className="capitalize">{selected.mode}</span> · {new Date(selected.created_at).toLocaleString()}
        </p>
        {selected.status === "done" || selected.status === "failed" ? (
          <SubmissionResult sub={selected} />
        ) : (
          <p className="text-sm text-slate-500">Still grading…</p>
        )}
        <pre className="overflow-x-auto rounded-lg border border-slate-200 bg-slate-50 p-3 font-mono text-[12.5px] leading-relaxed">
          {selected.code}
        </pre>
      </div>
    );
  }

  return (
    <div className="pb-10">
      <label className="mb-3 flex items-center gap-2 text-sm text-slate-600">
        <input type="checkbox" checked={showRuns} onChange={(e) => setShowRuns(e.target.checked)} />
        Include runs
      </label>
      {error && <ErrorBox message={error} />}
      {!items && !error && <PageLoading />}
      {items && items.length === 0 && <p className="text-sm text-slate-500">No submissions yet. Write a query and press Submit.</p>}
      {items && items.length > 0 && (
        <ul className="divide-y divide-slate-100 overflow-hidden rounded-lg border border-slate-200">
          {items.map((s) => (
            <li key={s.id}>
              <button onClick={() => open(s.id)} className="flex w-full items-center gap-3 px-3 py-2.5 text-left text-sm hover:bg-slate-50">
                <span className="w-32">
                  {s.verdict ? <VerdictBadge verdict={s.verdict} /> : <span className="text-slate-500">{s.status}…</span>}
                </span>
                <span className={clsx("w-14 text-xs uppercase", s.mode === "submit" ? "text-slate-700" : "text-slate-400")}>
                  {s.mode}
                </span>
                <span className="flex-1 text-slate-500">{timeAgo(s.created_at)}</span>
                <span className="text-slate-600">{s.score === null ? "" : `${Math.round(s.score)}/100`}</span>
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
