// apps/web/src/app/courses/page.tsx
// Course catalog: "continue learning" + personal stats, a recommendation, then every course either as the
// learning path (3 tracks) or as a uniform grid. Type filter, view and search are kept in the URL and in
// localStorage (lib/useCatalogPrefs.ts). Light and dark themes come from globals.css (html.dark).
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight, LayoutGrid, RefreshCw, Route, Search, Sparkles, X } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { CatalogSpotlight } from "@/components/courses/CatalogSpotlight";
import { AppFooter } from "@/components/AppFooter";
import { CourseCard, CourseCardSkeleton, type CourseProgress, courseStatus } from "@/components/courses/CourseCard";
import { api } from "@/lib/api/client";
import type { CourseKey, TopicListItem } from "@/lib/api/models";
import {
  COURSE,
  COURSE_META,
  COURSE_TYPES,
  PATH_ORDER,
  THEORY_ONLY,
  TRACKS,
  type CourseType,
  AVAILABLE_COURSES,
  courseHref,
  courseText,
} from "@/lib/courses";
import { useI18n, type Key } from "@/lib/i18n";
import { courseAccess } from "@/lib/access";
import { useCountUp, withViewTransition } from "@/lib/motion";
import { type CatalogPrefs, useCatalogPrefs } from "@/lib/useCatalogPrefs";
import { useAuth } from "@/lib/useUser";

const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");

function progressOf(key: CourseKey, topics: TopicListItem[] | null): CourseProgress | null {
  if (!topics) return null;
  const mine = topics.filter((tp) => tp.course === key);
  const theory = THEORY_ONLY.has(key);
  return {
    theory,
    units: mine.length,
    done: theory ? mine.filter((tp) => tp.lesson_learned).length : mine.reduce((n, tp) => n + tp.solved_count, 0),
    total: theory ? mine.length : mine.reduce((n, tp) => n + tp.problem_count, 0),
    quizzes: mine.reduce((n, tp) => n + tp.quiz_count, 0),
    premiumTopics: mine.filter((tp) => tp.access === "premium").length,
    access: courseAccess(mine),
  };
}

/** Next course on the path: the first not-started course after the furthest one the learner has touched. */
function recommend(progress: Record<CourseKey, CourseProgress | null>): CourseKey {
  const touched = PATH_ORDER.map((k) => courseStatus(progress[k]) !== "next");
  const last = touched.lastIndexOf(true);
  const after = PATH_ORDER.slice(last + 1).find((k) => courseStatus(progress[k]) === "next");
  return after ?? PATH_ORDER.find((k) => courseStatus(progress[k]) !== "done") ?? PATH_ORDER[0];
}

/** Personal stat; the number counts up when it arrives. `loading` shows a pulse, `null` value shows "–". */
function StatTile({ label, value, prefix = "", suffix = "", loading }: { label: string; value: number | null; prefix?: string; suffix?: string; loading: boolean }) {
  const shown = useCountUp(value);
  return (
    <div className="flex flex-col justify-between gap-2 rounded-2xl border border-stone-200 bg-white p-4">
      <span className="text-xs text-stone-500">{label}</span>
      {loading ? (
        <span className="catalog-soft h-8 w-16 animate-pulse rounded-md" aria-hidden="true" />
      ) : (
        <span className="text-2xl font-extrabold tabular-nums text-stone-900">{shown === null ? "–" : `${prefix}${shown}${suffix}`}</span>
      )}
    </div>
  );
}

export default function CoursesPage() {
  const { t } = useI18n();
  const { user, ready } = useAuth();
  const [prefs, setPrefsRaw] = useCatalogPrefs();
  // Filter / view changes animate the cards to their new place; typing in the search box does not.
  const setPrefs = (patch: Partial<CatalogPrefs>) => ("q" in patch ? setPrefsRaw(patch) : withViewTransition(() => setPrefsRaw(patch)));
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [loadError, setLoadError] = useState(false);
  const [reload, setReload] = useState(0);
  const [statsLoaded, setStatsLoaded] = useState(false);
  const [streak, setStreak] = useState<number | null>(null);
  const [solvedAll, setSolvedAll] = useState<number | null>(null);
  const [rank, setRank] = useState<number | null>(null);

  useEffect(() => {
    setLoadError(false);
    setTopics(null);
    api
      .topics()
      .then(setTopics)
      .catch(() => setLoadError(true));
  }, [user?.id, reload]);

  useEffect(() => {
    if (!user) return;
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
    const today = new Date();
    const iso = (d: Date) => d.toLocaleDateString("en-CA");
    Promise.allSettled([
      api.activity({ from: iso(new Date(today.getTime() - 6 * 86_400_000)), to: iso(today), tz }).then((a) => {
        setStreak(a.current_streak);
        setSolvedAll(a.total_solved);
      }),
      api.rankings("week", tz).then((r) => setRank(r.me?.rank ?? null)),
    ]).finally(() => setStatsLoaded(true));
  }, [user]);

  const progress = useMemo(
    () => Object.fromEntries(AVAILABLE_COURSES.map((c) => [c.key, progressOf(c.key, topics)])) as Record<CourseKey, CourseProgress | null>,
    [topics],
  );
  const hasPremium = Boolean(user?.has_premium);
  const recommended = topics ? recommend(progress) : null;

  // "Continue learning": the started course with the most progress, at its first unfinished topic.
  const current = useMemo(() => {
    if (!topics) return null;
    const started = PATH_ORDER.filter((k) => courseStatus(progress[k]) === "now");
    if (!started.length) return null;
    const key = started.sort((a, b) => {
      const pa = progress[a]!, pb = progress[b]!;
      return pb.done / Math.max(pb.total, 1) - pa.done / Math.max(pa.total, 1);
    })[0];
    const p = progress[key]!;
    const topic = topics.find((tp) => tp.course === key && (p.theory ? !tp.lesson_learned : tp.solved_count < tp.problem_count));
    return { key, p, topic };
  }, [topics, progress]);
  const totals = useMemo(
    () => ({
      problems: (topics ?? []).reduce((n, tp) => n + tp.problem_count, 0),
      quizzes: (topics ?? []).reduce((n, tp) => n + tp.quiz_count, 0),
      free: (topics ?? []).filter((tp) => tp.access !== "premium").length,
    }),
    [topics],
  );
  const certificates = PATH_ORDER.filter((k) => courseStatus(progress[k]) === "done").length;

  const q = norm(prefs.q.trim());
  const matches = (key: CourseKey) => {
    if (prefs.type !== "all" && !COURSE_META[key].types.includes(prefs.type)) return false;
    if (!q) return true;
    const text = courseText(t, COURSE[key]);
    return norm(`${text.title} ${text.tagline} ${text.skills.join(" ")}`).includes(q);
  };
  const shown = PATH_ORDER.filter(matches);
  const countOf = (type: CourseType | "all") => (type === "all" ? PATH_ORDER.length : PATH_ORDER.filter((k) => COURSE_META[k].types.includes(type)).length);

  const card = (key: CourseKey) => (
    <CourseCard key={key} course={COURSE[key]} progress={progress[key]} hasPremium={hasPremium} recommended={key === recommended} />
  );

  return (
    <>
      <AppHeader />
      <main className="page-container py-8 sm:py-10">
        {/* ---------------------------------------------------------- hero: continue + stats */}
        <section className="catalog-rise grid gap-4 lg:grid-cols-[2fr_1fr]">
          <div className="catalog-hero relative flex min-w-0 flex-col gap-4 overflow-hidden rounded-[26px] p-6 text-white sm:p-8">
            <div aria-hidden="true" className="pointer-events-none absolute -right-24 -top-24 h-80 w-80 rounded-full bg-[radial-gradient(circle,#8054b3_0%,transparent_70%)] opacity-70" />
            {current ? (
              <>
                <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#d8c6f0]">{t("catalog.continueEyebrow")}</p>
                <h1 className="max-w-xl text-2xl font-extrabold leading-tight sm:text-3xl">
                  {courseText(t, COURSE[current.key]).title}
                  {current.topic && <span className="font-semibold text-white/75"> · {current.topic.title}</span>}
                </h1>
                <div className="flex flex-wrap items-center gap-3">
                  <div className="h-2 min-w-[180px] flex-1 overflow-hidden rounded-full bg-white/15">
                    <div className="h-full rounded-full bg-brand-gradient" style={{ width: `${Math.round((100 * current.p.done) / Math.max(current.p.total, 1))}%` }} />
                  </div>
                  <span className="text-sm text-[#d8c6f0]">
                    {current.p.done} / {current.p.total} {t(current.p.theory ? "courses.learned" : "courses.solved")}
                  </span>
                </div>
                <Link
                  href={courseHref(COURSE[current.key], current.topic?.slug)}
                  className="group relative inline-flex w-fit items-center gap-2 catalog-cta rounded-xl px-5 py-3 text-sm font-bold transition hover:shadow-lg"
                >
                  {t("catalog.resume")} <ArrowRight className="h-4 w-4 transition group-hover:translate-x-1" aria-hidden="true" />
                </Link>
              </>
            ) : (
              <>
                <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#d8c6f0]">{t("courses.eyebrow")}</p>
                <h1 className="max-w-xl text-2xl font-extrabold leading-tight sm:text-3xl">{t("catalog.guestTitle")}</h1>
                <p className="max-w-xl text-sm text-white/75">{t("courses.subtitle")}</p>
                <div className="relative flex flex-wrap gap-3">
                  <Link href={courseHref(COURSE[recommended ?? "foundations"])} className="inline-flex items-center gap-2 catalog-cta rounded-xl px-5 py-3 text-sm font-bold">
                    {t("courses.start")} <ArrowRight className="h-4 w-4" aria-hidden="true" />
                  </Link>
                  {ready && !user && (
                    <Link href="/login" className="inline-flex items-center rounded-xl border border-white/30 px-5 py-3 text-sm font-bold text-white hover:bg-white/10">
                      {t("catalog.signIn")}
                    </Link>
                  )}
                </div>
              </>
            )}
          </div>
          <div className="grid grid-cols-2 gap-3">
            {user ? (
              <>
                <StatTile label={t("catalog.streak")} value={streak} suffix={` ${t("catalog.days")}`} loading={!statsLoaded} />
                <StatTile label={t("catalog.solvedAll")} value={solvedAll} loading={!statsLoaded} />
                <StatTile label={t("catalog.rank")} value={rank} prefix="#" loading={!statsLoaded} />
                <StatTile label={t("catalog.certs")} value={topics ? certificates : null} loading={!topics && !loadError} />
              </>
            ) : (
              // Guests have no personal stats yet: show what the platform offers instead of four empty dashes.
              <>
                <StatTile label={t("catalog.g.courses")} value={PATH_ORDER.length} loading={false} />
                <StatTile label={t("catalog.g.problems")} value={topics ? totals.problems : null} loading={!topics && !loadError} />
                <StatTile label={t("catalog.g.quizzes")} value={topics ? totals.quizzes : null} loading={!topics && !loadError} />
                <StatTile label={t("catalog.g.free")} value={topics ? totals.free : null} loading={!topics && !loadError} />
              </>
            )}
          </div>
        </section>

        {/* ---------------------------------------------------------- recommendation */}
        {recommended && current && (
          <Link
            href={courseHref(COURSE[recommended])}
            className="group mt-4 flex items-center gap-3 rounded-2xl border border-brand-200 bg-brand-50 px-4 py-3 text-sm transition hover:border-brand-400"
          >
            <Sparkles className="h-5 w-5 flex-none text-brand-600" aria-hidden="true" />
            <span className="text-stone-700">
              <strong className="text-stone-900">{t("catalog.recommended")}</strong> {courseText(t, COURSE[recommended]).title} — {t("catalog.recommendedWhy")}
            </span>
            <ArrowRight className="ml-auto h-4 w-4 flex-none text-brand-600 transition group-hover:translate-x-1" aria-hidden="true" />
          </Link>
        )}

        <CatalogSpotlight topics={topics} />

        {/* ---------------------------------------------------------- controls */}
        <section className="mt-10 flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-xs font-bold uppercase tracking-[0.2em] text-brand-600">{t("catalog.pathEyebrow")}</p>
            <h2 className="mt-1 text-2xl font-extrabold tracking-tight text-stone-900 sm:text-3xl">{t("catalog.pathTitle")}</h2>
          </div>
          <div className="flex w-full flex-wrap items-center gap-2 sm:w-auto">
            <label className="flex h-11 min-w-0 basis-full items-center gap-2 rounded-xl border border-stone-200 bg-white px-3 sm:w-64 sm:basis-auto sm:flex-none">
              <Search className="h-4 w-4 flex-none text-stone-400" aria-hidden="true" />
              <input
                value={prefs.q}
                onChange={(e) => setPrefs({ q: e.target.value })}
                placeholder={t("catalog.search")}
                aria-label={t("catalog.search")}
                className="w-full bg-transparent text-sm text-stone-800 outline-none placeholder:text-stone-400"
              />
              {prefs.q && (
                <button onClick={() => setPrefs({ q: "" })} aria-label={t("catalog.clear")} className="grid h-7 w-7 place-items-center rounded-md text-stone-400 hover:text-stone-700">
                  <X className="h-4 w-4" />
                </button>
              )}
            </label>
            <div role="group" aria-label={t("catalog.viewLabel")} className="catalog-soft flex rounded-xl p-1">
              {(["roadmap", "grid"] as const).map((v) => (
                <button
                  key={v}
                  onClick={() => setPrefs({ view: v })}
                  aria-pressed={prefs.view === v}
                  className={clsx(
                    "flex h-9 items-center gap-1.5 rounded-lg px-3 text-[13px] font-bold transition",
                    prefs.view === v ? "bg-white text-stone-900 shadow-sm" : "text-stone-500 hover:text-stone-800",
                  )}
                >
                  {v === "roadmap" ? <Route className="h-4 w-4" aria-hidden="true" /> : <LayoutGrid className="h-4 w-4" aria-hidden="true" />}
                  {t(v === "roadmap" ? "catalog.viewRoadmap" : "catalog.viewGrid")}
                </button>
              ))}
            </div>
          </div>
        </section>

        {/* type chips: one scrollable row on phones, wrapped on larger screens */}
        <div role="group" aria-label={t("catalog.filterLabel")} className="catalog-chips -mx-4 mt-4 flex gap-2 overflow-x-auto px-4 pb-1 sm:mx-0 sm:flex-wrap sm:px-0">
          {([{ key: "all", color: "#b99bdc" }, ...COURSE_TYPES] as { key: CourseType | "all"; color: string }[]).map((ty) => {
            const on = prefs.type === ty.key;
            return (
              <button
                key={ty.key}
                onClick={() => setPrefs({ type: ty.key })}
                aria-pressed={on}
                className={clsx(
                  "flex h-11 flex-none items-center gap-2 rounded-full border px-4 text-[13px] font-bold transition",
                  on ? "catalog-chip-on" : "border-stone-200 bg-white text-stone-700 hover:border-brand-400",
                )}
              >
                <span className="h-2 w-2 rounded-full" style={{ background: ty.color }} aria-hidden="true" />
                {t(ty.key === "all" ? "catalog.filterAll" : (`catalog.type.${ty.key}` as Key))}
                <span className="font-semibold opacity-60">{countOf(ty.key)}</span>
              </button>
            );
          })}
        </div>

        {loadError && (
          <div className="mt-10 flex flex-col items-center gap-3 rounded-2xl border border-stone-200 bg-white p-8 text-center">
            <p className="text-sm text-stone-600">{t("catalog.loadError")}</p>
            <button
              onClick={() => setReload((n) => n + 1)}
              className="inline-flex h-11 items-center gap-2 rounded-xl bg-brand-gradient px-5 text-sm font-bold text-white shadow-sm"
            >
              <RefreshCw className="h-4 w-4" aria-hidden="true" /> {t("catalog.retry")}
            </button>
          </div>
        )}

        {!topics && !loadError && (
          <div className="mt-9 grid auto-rows-fr gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4" aria-busy="true" aria-label={t("catalog.loading")}>
            {Array.from({ length: 8 }, (_, i) => (
              <CourseCardSkeleton key={i} />
            ))}
          </div>
        )}

        {topics && shown.length === 0 && (
          <div className="mt-12 text-center text-sm text-stone-500">
            {t("catalog.empty")}{" "}
            <button onClick={() => setPrefs({ type: "all", q: "" })} className="font-semibold text-brand-600 hover:underline">
              {t("catalog.reset")}
            </button>
          </div>
        )}

        {/* ---------------------------------------------------------- courses */}
        {!topics ? null : prefs.view === "roadmap" ? (
          TRACKS.map((track, i) => {
            const keys = track.courses.filter(matches);
            if (!keys.length) return null;
            return (
              <section key={track.key} className="mt-9">
                <div className="flex flex-wrap items-baseline gap-3">
                  <span className="catalog-badge rounded-lg px-2 py-1 text-xs font-extrabold">{String(i + 1).padStart(2, "0")}</span>
                  <h3 className="text-xl font-extrabold text-stone-900">{t(`catalog.track.${track.key}` as Key)}</h3>
                  <span className="text-sm text-stone-500">{t(`catalog.track.${track.key}.hint` as Key)}</span>
                </div>
                <div className="mt-4 grid auto-rows-fr gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">{keys.map(card)}</div>
              </section>
            );
          })
        ) : (
          <div className="mt-7 grid auto-rows-fr gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">{shown.map(card)}</div>
        )}
      </main>
      <AppFooter />
    </>
  );
}
