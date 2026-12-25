// apps/web/src/components/workspace/SubmissionsTab.tsx
"use client";

import { useEffect, useState } from "react";
import { ArrowLeft, Code2 } from "lucide-react";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { ProblemType, Submission, SubmissionListItem } from "@/lib/api/models";
import { timeAgo, formatDateTime } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import { VerdictBadge } from "../Badges";
import { SubmissionResult } from "../SubmissionResult";
import { ErrorBox, PageLoading } from "../ui/States";
import { PbiCode } from "./PbiSolution";

export function SubmissionsTab({
  slug,
  problemType,
  pyfunc = false,
  refreshKey,
  onLoadCode,
}: {
  slug: string;
  problemType: ProblemType;
  pyfunc?: boolean;
  refreshKey: number;
  onLoadCode: (code: string) => void;
}) {
  const { t } = useI18n();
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
          <button onClick={() => setSelected(null)} className="flex items-center gap-1 text-sm text-stone-500 hover:text-stone-900">
            <ArrowLeft className="h-4 w-4" /> {t("wssub.back").replace("← ", "")}
          </button>
          <button
            onClick={() => onLoadCode(selected.code)}
            className="flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-sm font-medium hover:bg-stone-50"
          >
            <Code2 className="h-4 w-4" /> {t("sol.loadEditor")}
          </button>
        </div>
        <p className="text-xs text-stone-500">
          <span>{t(selected.mode === "run" ? "mode.run" : "mode.submit")}</span> · {formatDateTime(selected.created_at)}
        </p>
        {selected.status === "done" || selected.status === "failed" ? (
          <SubmissionResult sub={selected} problemType={problemType} pyfunc={pyfunc} />
        ) : (
          <p className="text-sm text-stone-500">{t("wssub.grading")}</p>
        )}
        {problemType === "pbi" ? (
          <PbiCode code={selected.code} />
        ) : (
          <pre className="overflow-x-auto rounded-lg border border-stone-200 bg-stone-50 p-3 font-mono text-[12.5px] leading-relaxed">
            {selected.code}
          </pre>
        )}
      </div>
    );
  }

  return (
    <div className="pb-10">
      <label className="mb-3 flex items-center gap-2 text-sm text-stone-600">
        <input type="checkbox" checked={showRuns} onChange={(e) => setShowRuns(e.target.checked)} />
        {t("wssub.includeRuns")}
      </label>
      {error && <ErrorBox message={error} />}
      {!items && !error && <PageLoading />}
      {items && items.length === 0 && <p className="text-sm text-stone-500">{t("wssub.empty")}</p>}
      {items && items.length > 0 && (
        <ul className="divide-y divide-stone-100 overflow-hidden rounded-lg border border-stone-200">
          {items.map((s) => (
            <li key={s.id}>
              <button onClick={() => open(s.id)} className="flex w-full items-center gap-3 px-3 py-2.5 text-left text-sm hover:bg-stone-50">
                <span className="w-32">
                  {s.verdict ? (
                    <VerdictBadge verdict={s.verdict} />
                  ) : s.status === "done" ? (
                    <span className="rounded bg-stone-100 px-1.5 py-0.5 text-xs font-semibold text-stone-600">{t("wssub.ran")}</span>
                  ) : (
                    <span className="text-stone-500">{s.status}…</span>
                  )}
                </span>
                <span className={clsx("w-14 text-xs uppercase", s.mode === "submit" ? "text-stone-700" : "text-stone-400")}>
                  {t(s.mode === "run" ? "mode.run" : "mode.submit")}
                </span>
                <span className="flex-1 text-stone-500">{timeAgo(s.created_at, t)}</span>
                <span className="text-stone-600">{s.score === null ? "" : `${Math.round(s.score)}/100`}</span>
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
