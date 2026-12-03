// apps/web/src/app/submissions/page.tsx
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useMemo, useState } from "react";
import { CheckCircle2, Clock, FileCode2, Play, Send, Target, Trophy } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { DifficultyBadge, VerdictBadge } from "@/components/Badges";
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { SubmissionListItem, TopicListItem } from "@/lib/api/models";

import { timeAgo, formatDateTime } from "@/lib/format";
import { useI18n, type Key } from "@/lib/i18n";

const PAGE = 30;
type Mode = "" | "run" | "submit";

function Stat({ icon: Icon, label, value, tone }: { icon: typeof Send; label: string; value: string; tone: string }) {
  return (
    <div className="flex items-center gap-3 rounded-2xl border border-stone-200 bg-white p-4 shadow-sm">
      <span className={clsx("grid h-10 w-10 place-items-center rounded-xl", tone)}>
        <Icon className="h-5 w-5" />
      </span>
      <div>
        <div className="text-xl font-extrabold text-stone-900">{value}</div>
        <div className="text-xs text-stone-500">{label}</div>
      </div>
    </div>
  );
}

function ScoreBar({ score }: { score: number | null }) {
  if (score === null) return <span className="text-stone-400">—</span>;
  const s = Math.round(score);
  return (
    <div className="flex items-center justify-end gap-2">
      <div className="h-1.5 w-16 overflow-hidden rounded-full bg-stone-200">
        <div
          className={clsx("h-full rounded-full", s === 100 ? "bg-emerald-500" : s > 0 ? "bg-amber-500" : "bg-rose-400")}
          style={{ width: `${Math.max(s, 4)}%` }}
        />
      </div>
      <span className="w-8 text-right tabular-nums text-stone-700">{s}</span>
    </div>
  );
}

export default function SubmissionsPage() {
  const { t } = useI18n();
  const router = useRouter();
  const [items, setItems] = useState<SubmissionListItem[] | null>(null);
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [mode, setMode] = useState<Mode>("submit");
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

  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]));
  }, []);

  async function loadMore() {
    if (!items?.length) return;
    setLoadingMore(true);
    await load(items[items.length - 1].created_at).catch((e: Error) => setError(e.message));
    setLoadingMore(false);
  }

  const stats = useMemo(() => {
    const submits = (items ?? []).filter((s) => s.mode === "submit" && s.status === "done");
    const ac = submits.filter((s) => s.verdict === "AC").length;
    return {
      total: submits.length,
      ac,
      rate: submits.length ? Math.round((100 * ac) / submits.length) : 0,
      solved: topics?.reduce((n, tp) => n + tp.solved_count, 0) ?? 0,
    };
  }, [items, topics]);

  const tabs: { id: Mode; label: Key; icon: typeof Send }[] = [
    { id: "submit", label: "sub.submits", icon: Send },
    { id: "run", label: "sub.runs", icon: Play },
    { id: "", label: "sub.all", icon: FileCode2 },
  ];

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("sub.title")}</h1>
            <p className="mt-1 text-sm text-stone-500">{t("sub.subtitle")}</p>
          </div>
          <div className="inline-flex rounded-xl bg-stone-100 p-1">
            {tabs.map((x) => (
              <button
                key={x.id || "all"}
                onClick={() => setMode(x.id)}
                className={clsx(
                  "flex items-center gap-1.5 rounded-lg px-4 py-1.5 text-sm font-medium transition",
                  mode === x.id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500 hover:text-stone-800",
                )}
              >
                <x.icon className="h-3.5 w-3.5" /> {t(x.label)}
              </button>
            ))}
          </div>
        </div>

        <div className="mb-6 grid grid-cols-2 gap-3 lg:grid-cols-4">
          <Stat icon={Send} label={t("sub.total")} value={String(stats.total)} tone="bg-brand-50 text-brand-600" />
          <Stat icon={CheckCircle2} label={t("sub.accepted")} value={String(stats.ac)} tone="bg-emerald-50 text-emerald-600" />
          <Stat icon={Target} label={t("sub.rate")} value={`${stats.rate}%`} tone="bg-amber-50 text-amber-600" />
          <Stat icon={Trophy} label={t("sub.solved")} value={String(stats.solved)} tone="bg-sky-50 text-sky-600" />
        </div>

        {error && <ErrorBox message={error} />}
        {!items && !error && <PageLoading />}
        {items && items.length === 0 && (
          <div className="rounded-2xl border border-dashed border-stone-300 bg-white p-12 text-center">
            <FileCode2 className="mx-auto h-10 w-10 text-stone-300" />
            <p className="mt-3 text-sm text-stone-500">{t("sub.empty")}</p>
            <Link
              href="/courses"
              className="mt-4 inline-block rounded-xl bg-brand-gradient px-5 py-2 text-sm font-semibold text-white"
            >
              {t("sub.browse")}
            </Link>
          </div>
        )}
        {items && items.length > 0 && (
          <div className="overflow-x-auto rounded-2xl border border-stone-200 bg-white shadow-sm">
            <table className="w-full min-w-[760px] text-sm">
              <thead>
                <tr className="border-b border-stone-200 bg-stone-50 text-left text-[11px] font-semibold uppercase tracking-wider text-stone-500">
                  <th className="px-5 py-3">{t("sub.problem")}</th>
                  <th className="px-3 py-3">{t("sub.difficulty")}</th>
                  <th className="px-3 py-3">{t("sub.result")}</th>
                  <th className="px-3 py-3 text-right">{t("sub.score")}</th>
                  <th className="px-3 py-3 text-right">{t("sub.runtime")}</th>
                  <th className="px-5 py-3 text-right">{t("sub.when")}</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-stone-100">
                {items.map((s) => (
                  <tr
                    key={s.id}
                    onClick={() => router.push(`/submissions/${s.id}`)}
                    className="cursor-pointer transition hover:bg-brand-50/50"
                  >
                    <td className="px-5 py-3">
                      <div className="flex items-center gap-3">
                        <span
                          className={clsx(
                            "grid h-8 w-8 shrink-0 place-items-center rounded-lg",
                            s.mode === "submit" ? "bg-brand-50 text-brand-600" : "bg-stone-100 text-stone-500",
                          )}
                          title={t(s.mode === "submit" ? "sub.submit" : "sub.run")}
                        >
                          {s.mode === "submit" ? <Send className="h-3.5 w-3.5" /> : <Play className="h-3.5 w-3.5" />}
                        </span>
                        <div className="min-w-0">
                          <Link
                            href={`/problems/${s.topic_slug}/${s.problem_slug}`}
                            onClick={(e) => e.stopPropagation()}
                            className="block truncate font-semibold text-stone-800 hover:text-brand-700"
                          >
                            {s.problem_title}
                          </Link>
                          <span className="block truncate text-xs text-stone-400">{s.topic_title}</span>
                        </div>
                      </div>
                    </td>
                    <td className="px-3 py-3">
                      <DifficultyBadge difficulty={s.difficulty} />
                    </td>
                    <td className="px-3 py-3">
                      {s.verdict ? (
                        <VerdictBadge verdict={s.verdict} />
                      ) : s.status === "done" ? (
                        <span className="rounded-md bg-stone-100 px-2 py-0.5 text-xs font-semibold text-stone-600">
                          {t("sub.ran")}
                        </span>
                      ) : (
                        <span className="flex items-center gap-1.5 text-xs text-stone-500">
                          <Spinner className="h-3 w-3" /> {s.status}
                        </span>
                      )}
                    </td>
                    <td className="px-3 py-3">
                      <ScoreBar score={s.score} />
                    </td>
                    <td className="px-3 py-3 text-right tabular-nums text-stone-500">
                      {s.runtime_ms === null ? "—" : `${s.runtime_ms} ms`}
                    </td>
                    <td className="px-5 py-3 text-right">
                      <span className="flex items-center justify-end gap-1 text-xs text-stone-500" title={formatDateTime(s.created_at)}>
                        <Clock className="h-3 w-3" /> {timeAgo(s.created_at, t)}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {more && (
          <button
            onClick={loadMore}
            disabled={loadingMore}
            className="mx-auto mt-4 flex items-center gap-2 rounded-xl border border-stone-300 bg-white px-5 py-2 text-sm hover:bg-stone-50"
          >
            {loadingMore && <Spinner />} {t("sub.more")}
          </button>
        )}
      </main>
    </>
  );
}
