// apps/web/src/components/courses/CatalogSpotlight.tsx
// /courses row under the hero: today's challenge (one free problem, same for everyone on a given day) and the weekly top 5.
// Both come from real data (GET /problems, GET /rankings); nothing is invented when the data is missing.
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight, CalendarDays, Flame, Trophy } from "lucide-react";
import clsx from "clsx";
import { useGate } from "@/components/AccessGate";
import { DifficultyBadge } from "@/components/Badges";
import { api } from "@/lib/api/client";
import type { ProblemListItem, Rankings, TopicListItem } from "@/lib/api/models";
import { avatarColor } from "@/lib/avatar";
import { COURSE, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { POINTS } from "@/lib/points";
import { useAuth } from "@/lib/useUser";

/** Local day number: the challenge changes at the learner's midnight. */
function dayIndex(): number {
  const d = new Date();
  return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86_400_000);
}

export function CatalogSpotlight({ topics }: { topics: TopicListItem[] | null }) {
  const { t } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  const [problems, setProblems] = useState<ProblemListItem[] | null>(null);
  const [ranks, setRanks] = useState<Rankings | null | undefined>(undefined); // undefined = loading, null = unavailable

  useEffect(() => {
    api.problems().then(setProblems).catch(() => setProblems([]));
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    api
      .rankings("week", tz)
      // An empty week shows the all-time top instead (same rule as /rankings), labelled as such.
      .then((r) => (r.entries.length ? r : api.rankings("all", tz)))
      .then(setRanks)
      .catch(() => setRanks(null));
  }, [user?.id]);

  // Same free problem for everyone today (sorted by slug so the pick does not depend on API order).
  const challenge = useMemo(() => {
    const free = (problems ?? []).filter((p) => p.access === "free").sort((a, b) => a.slug.localeCompare(b.slug));
    return free.length ? free[dayIndex() % free.length] : null;
  }, [problems]);
  const topic = challenge && topics?.find((tp) => tp.slug === challenge.topic_slug);
  const href = challenge ? `/problems/${challenge.topic_slug}/${challenge.slug}` : "#";

  if (problems && !challenge && ranks === null) return null;

  return (
    <section className="catalog-rise mt-4 grid gap-4 lg:grid-cols-[3fr_2fr]">
      {/* ---------------------------------------------------------- today's challenge */}
      <div className="relative flex flex-col gap-3 overflow-hidden rounded-2xl border border-stone-200 bg-white p-5">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-[0.18em] text-brand-600">
          <CalendarDays className="h-4 w-4" aria-hidden="true" /> {t("spot.daily")}
        </div>
        {!problems ? (
          <div className="space-y-2" aria-hidden="true">
            <div className="catalog-soft h-6 w-2/3 animate-pulse rounded-md" />
            <div className="catalog-soft h-4 w-1/3 animate-pulse rounded-md" />
          </div>
        ) : challenge ? (
          <>
            <h3 className="text-lg font-extrabold leading-snug text-stone-900">{challenge.title}</h3>
            <div className="flex flex-wrap items-center gap-2 text-xs text-stone-500">
              <DifficultyBadge difficulty={challenge.difficulty} />
              <span className="flex items-center gap-1 rounded-full bg-amber-50 px-2 py-0.5 font-semibold text-amber-700">
                <Flame className="h-3 w-3" aria-hidden="true" /> +{POINTS[challenge.difficulty]} {t("spot.points")}
              </span>
              {topic && (
                <span>
                  {courseText(t, COURSE[topic.course]).title} · {topic.title}
                </span>
              )}
              {challenge.status === "solved" && <span className="font-semibold text-emerald-600">✓ {t("spot.solved")}</span>}
            </div>
            <Link
              href={href}
              onClick={(e) => {
                // Free problems open for guests too (they sign in on Run / Submit); Premium ones ask first.
                if (user || challenge.access !== "premium") return;
                e.preventDefault();
                openGate("login", href);
              }}
              className="group mt-auto inline-flex w-fit items-center gap-2 rounded-xl bg-brand-gradient px-4 py-2.5 text-sm font-bold text-white shadow-sm hover:brightness-110"
            >
              {t(challenge.status === "solved" ? "spot.again" : "spot.solve")}
              <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" />
            </Link>
          </>
        ) : (
          <p className="text-sm text-stone-500">{t("spot.none")}</p>
        )}
      </div>

      {/* ---------------------------------------------------------- weekly top 5 */}
      <div className="flex flex-col gap-3 rounded-2xl border border-stone-200 bg-white p-5">
        <div className="flex items-center justify-between">
          <span className="flex items-center gap-2 text-xs font-bold uppercase tracking-[0.18em] text-brand-600">
            <Trophy className="h-4 w-4" aria-hidden="true" /> {t(ranks && ranks.period === "all" ? "spot.topAll" : "spot.top")}
          </span>
          <Link href="/rankings" className="text-xs font-semibold text-stone-500 hover:text-brand-700">
            {t("spot.allRanks")} →
          </Link>
        </div>
        {ranks === undefined ? (
          <div className="space-y-2" aria-hidden="true">
            {[0, 1, 2].map((i) => (
              <div key={i} className="catalog-soft h-7 animate-pulse rounded-lg" />
            ))}
          </div>
        ) : !ranks || ranks.entries.length === 0 ? (
          <p className="text-sm text-stone-500">{t("spot.emptyTop")}</p>
        ) : (
          <ol className="space-y-1.5">
            {ranks.entries.slice(0, 5).map((e) => (
              <li
                key={`${e.rank}-${e.name}`}
                className={clsx("flex items-center gap-3 rounded-lg px-2 py-1.5 text-sm", e.is_me ? "bg-brand-50" : "catalog-soft")}
              >
                <span
                  className={clsx(
                    "grid h-6 w-6 flex-none place-items-center rounded-full text-[11px] font-extrabold",
                    e.rank === 1 ? "bg-amber-400 text-white" : e.rank === 2 ? "bg-stone-400 text-white" : e.rank === 3 ? "bg-orange-400 text-white" : "text-stone-500",
                  )}
                >
                  {e.rank}
                </span>
                <span className="grid h-6 w-6 flex-none place-items-center rounded-full text-[10px] font-bold text-white" style={{ background: avatarColor(e.name) }} aria-hidden="true">
                  {e.name.charAt(0).toUpperCase()}
                </span>
                <span className="min-w-0 flex-1 truncate font-semibold text-stone-800">{e.name}</span>
                <span className="flex items-center gap-1 text-xs font-bold tabular-nums text-amber-700">
                  <Flame className="h-3 w-3" aria-hidden="true" /> {e.points}
                </span>
              </li>
            ))}
          </ol>
        )}
        {ranks?.me && ranks.me.rank > 5 && (
          <p className="text-xs text-stone-500">
            {t("spot.you")} #{ranks.me.rank} · {ranks.me.points} {t("spot.points")}
          </p>
        )}
      </div>
    </section>
  );
}
