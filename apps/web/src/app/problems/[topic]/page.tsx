// apps/web/src/app/problems/[topic]/page.tsx
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useMemo, useState } from "react";
import { ArrowLeft, Bookmark } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { DifficultyBadge, StatusIcon } from "@/components/Badges";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { Difficulty, ProblemStatus, TopicDetail } from "@/lib/api/models";
import { TYPE_LABEL } from "@/lib/format";

const DIFFICULTIES: (Difficulty | "")[] = ["", "easy", "medium", "hard"];
const STATUSES: (ProblemStatus | "")[] = ["", "todo", "attempted", "solved"];

export default function TopicPage() {
  const { topic: slug } = useParams<{ topic: string }>();
  const [topic, setTopic] = useState<TopicDetail | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [difficulty, setDifficulty] = useState<Difficulty | "">("");
  const [status, setStatus] = useState<ProblemStatus | "">("");
  const [tag, setTag] = useState("");

  useEffect(() => {
    api.topic(slug).then(setTopic).catch((e: Error) => setError(e.message));
  }, [slug]);

  const tags = useMemo(() => [...new Set(topic?.problems.flatMap((p) => p.tags) ?? [])].sort(), [topic]);
  const problems = useMemo(
    () =>
      topic?.problems.filter(
        (p) =>
          (!difficulty || p.difficulty === difficulty) && (!status || p.status === status) && (!tag || p.tags.includes(tag)),
      ) ?? [],
    [topic, difficulty, status, tag],
  );

  return (
    <>
      <AppHeader />
      <main className="mx-auto max-w-6xl px-6 py-8">
        <Link href="/problems" className="mb-4 inline-flex items-center gap-1 text-sm text-slate-500 hover:text-slate-900">
          <ArrowLeft className="h-4 w-4" /> All topics
        </Link>
        {error && <ErrorBox message={error} />}
        {!topic && !error && <PageLoading />}
        {topic && (
          <>
            <h1 className="text-2xl font-bold tracking-tight">{topic.title}</h1>
            <p className="mt-1 max-w-3xl text-sm text-slate-500">{topic.description}</p>

            <div className="mt-6 flex flex-wrap items-center gap-3 text-sm">
              <Select value={difficulty} onChange={(v) => setDifficulty(v as Difficulty | "")} options={DIFFICULTIES} label="Difficulty" />
              <Select value={status} onChange={(v) => setStatus(v as ProblemStatus | "")} options={STATUSES} label="Status" />
              <Select value={tag} onChange={setTag} options={["", ...tags]} label="Tag" />
              <span className="ml-auto text-slate-500">
                {problems.length} of {topic.problems.length} problems
              </span>
            </div>

            <div className="mt-4 overflow-hidden rounded-xl border border-slate-200">
              <table className="w-full text-sm">
                <thead className="bg-slate-50 text-left text-xs uppercase tracking-wider text-slate-500">
                  <tr>
                    <th className="w-12 px-4 py-3">Status</th>
                    <th className="px-4 py-3">Title</th>
                    <th className="w-24 px-4 py-3">Type</th>
                    <th className="w-28 px-4 py-3">Difficulty</th>
                    <th className="hidden px-4 py-3 md:table-cell">Tags</th>
                    <th className="w-20 px-4 py-3 text-right">Best</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {problems.map((p) => (
                    <tr key={p.slug} className="hover:bg-slate-50">
                      <td className="px-4 py-3">
                        <StatusIcon status={p.status} />
                      </td>
                      <td className="px-4 py-3">
                        <Link href={`/problems/${topic.slug}/${p.slug}`} className="font-medium text-slate-900 hover:text-brand-600">
                          {p.title}
                        </Link>
                        {p.bookmarked && <Bookmark className="ml-2 inline h-3.5 w-3.5 fill-amber-400 text-amber-400" />}
                      </td>
                      <td className="px-4 py-3 text-slate-600">{TYPE_LABEL[p.type]}</td>
                      <td className="px-4 py-3">
                        <DifficultyBadge difficulty={p.difficulty} />
                      </td>
                      <td className="hidden px-4 py-3 md:table-cell">
                        <div className="flex flex-wrap gap-1">
                          {p.tags.map((t) => (
                            <button
                              key={t}
                              onClick={() => setTag(t)}
                              className={clsx(
                                "rounded bg-slate-100 px-1.5 py-0.5 text-xs text-slate-600 hover:bg-slate-200",
                                tag === t && "bg-brand-100 text-brand-700",
                              )}
                            >
                              {t}
                            </button>
                          ))}
                        </div>
                      </td>
                      <td className="px-4 py-3 text-right text-slate-600">
                        {p.best_score === null ? "—" : `${Math.round(p.best_score)}%`}
                      </td>
                    </tr>
                  ))}
                  {problems.length === 0 && (
                    <tr>
                      <td colSpan={6} className="px-4 py-10 text-center text-slate-500">
                        No problems match these filters.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>
          </>
        )}
      </main>
    </>
  );
}

function Select({
  value,
  onChange,
  options,
  label,
}: {
  value: string;
  onChange: (v: string) => void;
  options: string[];
  label: string;
}) {
  return (
    <select
      value={value}
      onChange={(e) => onChange(e.target.value)}
      className="rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-sm capitalize outline-none focus:border-brand-500"
      aria-label={label}
    >
      {options.map((o) => (
        <option key={o} value={o}>
          {o === "" ? `${label}: all` : o}
        </option>
      ))}
    </select>
  );
}
