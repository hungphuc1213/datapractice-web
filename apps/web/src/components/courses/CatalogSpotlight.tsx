// apps/web/src/components/courses/CatalogSpotlight.tsx
// /courses row under the hero: today's challenge (one free problem, same for everyone on a given day) and the weekly top 5.
// Both come from real data (GET /problems, GET /rankings); nothing is invented when the data is missing.
// UI review 2026-12-07: the challenge rotates over the entry courses (Excel → SQL → Python Fundamentals, easy free
// problems), and a week with fewer than 5 scorers shows an invitation instead of a near-empty list.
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
import type { CourseKey } from "@/lib/api/models";
import { COURSE, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { POINTS } from "@/lib/points";
import { useAuth } from "@/lib/useUser";

/** Entry courses the daily challenge rotates over, in path order. */
const INTRO_COURSES: CourseKey[] = ["excel", "sql", "pyb"];
/** Below this many scorers the top list looks empty: show an invitation instead. */
const TOP_MIN = 5;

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
  const [weekCount, setWeekCount] = useState(0);

  useEffect(() => {
    api.problems().then(setProblems).catch(() => setProblems([]));
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    api
      .rankings("week", tz)
      // A thin week shows the all-time top instead (labelled as such) when that one is full enough;
      // otherwise the week is kept and the invitation below quotes its count.
      .then(async (week) => {
        setWeekCount(week.entries.length);
        if (week.entries.length >= TOP_MIN) return week;
        const all = await api.rankings("all", tz).catch(() => null);
        return all && all.entries.length >= TOP_MIN ? all : week;
      })
      .then(setRanks)
      .catch(() => setRanks(null));
  }, [user?.id]);

  // Same problem for everyone today (sorted by slug so the pick does not depend on API order): an easy free
  // problem of one entry course, the course changing every day; any free problem if none qualifies.
  const challenge = useMemo(() => {
    if (!problems || !topics) return null;
    const courseOf = new Map(topics.map((tp) => [tp.slug, tp.course]));
    const free = problems.filter((p) => p.access === "free").sort((a, b) => a.slug.localeCompare(b.slug));
    const pools = INTRO_COURSES.map((c) => free.filter((p) => p.difficulty === "easy" && courseOf.get(p.topic_slug) === c)).filter((pool) => pool.length);
    const day = dayIndex();
    if (pools.length) {
      const pool = pools[day % pools.length];
      return pool[Math.floor(day / pools.length) % pool.length];
    }
    return free.length ? free[day % free.length] : null;
  }, [problems, topics]);
  const topic = challenge && topics?.find((tp) => tp.slug === challenge.topic_slug);
  const href = challenge ? `/problems/${challenge.topic_slug}/${challenge.slug}` : "#";

  if (problems && !challenge && ranks === null) return null;

  // Same columns as the hero row above: the challenge lines up with "Học tiếp", the top list with the two stat columns.
  return (
    <section className="catalog-rise mt-4 grid gap-4 lg:grid-cols-[2fr_1fr]">
      {/* ---------------------------------------------------------- today's challenge */}
      <div className="relative flex flex-col gap-3 overflow-hidden rounded-2xl border border-stone-200 bg-white p-5">
        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-[0.18em] text-brand-600">
          <CalendarDays className="h-4 w-4" aria-hidden="true" /> {t("spot.daily")}
        </div>
        {!problems || !topics ? (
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
            {/* UX review 2026-12-15: the card was half empty next to the taller top-5 list. */}
            {challenge.tags.length > 0 && (
              <div className="flex flex-wrap gap-1.5">
                {challenge.tags.slice(0, 4).map((tag) => (
                  <span key={tag} className="rounded-md bg-stone-100 px-2 py-0.5 font-mono text-[11px] text-stone-600">
                    {tag}
                  </span>
                ))}
              </div>
            )}
            <p className="text-sm leading-relaxed text-stone-500">{t("spot.dailyNote")}</p>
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
        ) : !ranks || ranks.entries.length < TOP_MIN ? (
          // A board with 0-4 names reads as an empty site: invite instead (UI review 2026-12-07).
          <div className="flex flex-1 flex-col justify-between gap-3 rounded-xl bg-brand-50/60 p-4">
            <div>
              <p className="text-sm font-bold text-stone-900">{t("spot.invite.title")}</p>
              <p className="mt-1 text-[13px] leading-snug text-stone-600">
                {weekCount > 0 ? t("spot.invite.body", { n: weekCount }) : t("spot.invite.bodyZero")}
              </p>
            </div>
            <Link href="/rankings" className="inline-flex w-fit items-center gap-1.5 text-sm font-bold text-brand-700 hover:text-brand-900">
              {t("spot.invite.cta")} <ArrowRight className="h-4 w-4" aria-hidden="true" />
            </Link>
          </div>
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
        {ranks?.me && ranks.entries.length >= TOP_MIN && ranks.me.rank > 5 && (
          <p className="text-xs text-stone-500">
            {t("spot.you")} #{ranks.me.rank} · {ranks.me.points} {t("spot.points")}
          </p>
        )}
      </div>
    </section>
  );
}
