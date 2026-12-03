// apps/web/src/app/profile/page.tsx
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { Crown, Flame, Settings, Star, Trophy } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { Difficulty, ProblemListItem, TopicListItem } from "@/lib/api/models";
import { topicHref } from "@/lib/courses";
import { initials, formatDate } from "@/lib/format";
import { useI18n, type Key } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";

const DIFF: { id: Difficulty; bar: string }[] = [
  { id: "easy", bar: "bg-emerald-500" },
  { id: "medium", bar: "bg-amber-500" },
  { id: "hard", bar: "bg-rose-500" },
];

export default function ProfilePage() {
  const { t } = useI18n();
  const { user } = useAuth();
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [problems, setProblems] = useState<ProblemListItem[]>([]);
  const [points, setPoints] = useState<number | null>(null);
  const [streak, setStreak] = useState<number | null>(null);

  useEffect(() => {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC";
    api.topics().then(setTopics).catch(() => setTopics([]));
    api.problems().then(setProblems).catch(() => undefined);
    api.rankings("all", tz).then((r) => setPoints(r.me?.points ?? 0)).catch(() => setPoints(0));
    const today = new Date();
    const iso = (d: Date) => d.toISOString().slice(0, 10);
    api
      .activity({ from: iso(new Date(today.getFullYear(), today.getMonth(), 1)), to: iso(today), tz })
      .then((a) => setStreak(a.current_streak))
      .catch(() => setStreak(0));
  }, []);

  const byDiff = useMemo(() => {
    const out: Record<Difficulty, { solved: number; total: number }> = {
      easy: { solved: 0, total: 0 },
      medium: { solved: 0, total: 0 },
      hard: { solved: 0, total: 0 },
    };
    problems.forEach((p) => {
      out[p.difficulty].total++;
      if (p.status === "solved") out[p.difficulty].solved++;
    });
    return out;
  }, [problems]);

  if (!user || !topics) {
    return (
      <>
        <AppHeader />
        <main className="page-container">
          <PageLoading />
        </main>
      </>
    );
  }
  const solved = topics.reduce((n, tp) => n + tp.solved_count, 0);
  const total = topics.reduce((n, tp) => n + tp.problem_count, 0);

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <section className="overflow-hidden rounded-3xl border border-stone-200 bg-white shadow-sm">
          <div className="h-24 bg-brand-gradient-diag" />
          <div className="flex flex-wrap items-end justify-between gap-4 px-6 pb-6">
            <div className="-mt-10 flex items-end gap-4">
              <span className="grid h-20 w-20 place-items-center rounded-2xl border-4 border-white bg-brand-gradient-diag text-2xl font-extrabold text-white shadow">
                {initials(user.full_name, user.email)}
              </span>
              <div className="pb-1">
                <h1 className="flex items-center gap-2 text-2xl font-extrabold text-stone-900">
                  {user.full_name || user.email}
                  {user.has_premium && <Crown className="h-5 w-5 text-amber-500" />}
                </h1>
                <p className="text-sm text-stone-500">
                  {user.email}
                  {user.created_at && ` · ${t("profile.memberSince")} ${formatDate(user.created_at)}`}
                </p>
              </div>
            </div>
            <Link
              href="/settings"
              className="flex items-center gap-1.5 rounded-xl border border-stone-300 px-4 py-2 text-sm font-medium hover:border-brand-400 hover:text-brand-700"
            >
              <Settings className="h-4 w-4" /> {t("profile.edit")}
            </Link>
          </div>
        </section>

        <div className="mt-6 grid gap-3 sm:grid-cols-3">
          {[
            { icon: Trophy, label: "profile.solved" as Key, value: `${solved} / ${total}`, tone: "bg-emerald-50 text-emerald-600" },
            { icon: Star, label: "profile.points" as Key, value: points === null ? "–" : String(points), tone: "bg-amber-50 text-amber-600" },
            { icon: Flame, label: "profile.streak" as Key, value: streak === null ? "–" : String(streak), tone: "bg-rose-50 text-rose-600" },
          ].map((s) => (
            <div key={s.label} className="flex items-center gap-3 rounded-2xl border border-stone-200 bg-white p-4 shadow-sm">
              <span className={clsx("grid h-11 w-11 place-items-center rounded-xl", s.tone)}>
                <s.icon className="h-5 w-5" />
              </span>
              <div>
                <div className="text-2xl font-extrabold text-stone-900">{s.value}</div>
                <div className="text-xs text-stone-500">{t(s.label)}</div>
              </div>
            </div>
          ))}
        </div>

        <div className="mt-6 grid gap-6 lg:grid-cols-[1fr_320px]">
          <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
            <h2 className="mb-4 font-bold text-stone-900">{t("profile.topics")}</h2>
            <ul className="space-y-3">
              {topics.map((tp) => {
                const pct = tp.problem_count ? Math.round((100 * tp.solved_count) / tp.problem_count) : 0;
                return (
                  <li key={tp.slug}>
                    <Link href={topicHref(tp.course, tp.slug)} className="group block">
                      <div className="mb-1 flex justify-between text-sm">
                        <span className="font-medium text-stone-800 group-hover:text-brand-700">{tp.title}</span>
                        <span className="text-stone-500">
                          {tp.solved_count}/{tp.problem_count}
                        </span>
                      </div>
                      <div className="h-2 overflow-hidden rounded-full bg-stone-100">
                        <div className="h-full rounded-full bg-brand-gradient" style={{ width: `${pct}%` }} />
                      </div>
                    </Link>
                  </li>
                );
              })}
            </ul>
          </section>
          <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
            <h2 className="mb-4 font-bold text-stone-900">{t("profile.byDifficulty")}</h2>
            <ul className="space-y-4">
              {DIFF.map((d) => {
                const v = byDiff[d.id];
                const pct = v.total ? Math.round((100 * v.solved) / v.total) : 0;
                return (
                  <li key={d.id}>
                    <div className="mb-1 flex justify-between text-sm">
                      <span className="font-medium text-stone-700">{t(`diff.${d.id}` as Key)}</span>
                      <span className="text-stone-500">
                        {v.solved}/{v.total}
                      </span>
                    </div>
                    <div className="h-2 overflow-hidden rounded-full bg-stone-100">
                      <div className={clsx("h-full rounded-full", d.bar)} style={{ width: `${pct}%` }} />
                    </div>
                  </li>
                );
              })}
            </ul>
          </section>
        </div>
      </main>
    </>
  );
}
