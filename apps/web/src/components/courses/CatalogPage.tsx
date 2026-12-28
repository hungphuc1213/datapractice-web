// apps/web/src/components/courses/CatalogPage.tsx
// Home page "/" (owner request 2026-12-15: the catalog lives at the site root; /courses redirects here).
// Course catalog: "continue learning" + personal stats (signed in) or one CTA + "Why LYDATA" (guest), a
// recommendation, then every course as the learning path (3 tracks). UI review 2026-12-07: the search box and
// the Roadmap / Grid toggle were removed (12 courses: the type chips are enough), guests get a single primary
// CTA, and a first-run onboarding (components/onboarding) picks the suggested first course. The type filter is
// kept in the URL and in localStorage (lib/useCatalogPrefs.ts). Light and dark themes come from globals.css.
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight, Database, RefreshCw, Route, ShieldCheck, Sparkles, Users } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { CatalogSpotlight } from "@/components/courses/CatalogSpotlight";
import { OnboardingDialog, clearOnboarding, readOnboarding, type OnboardingChoice } from "@/components/onboarding/OnboardingDialog";
import { AppFooter } from "@/components/AppFooter";
import { CourseCard, CourseCardSkeleton, type CourseProgress, courseStatus } from "@/components/courses/CourseCard";
import { api } from "@/lib/api/client";
import type { CourseKey, TopicListItem } from "@/lib/api/models";
import {
  COURSE,
  COURSE_META,
  COURSE_TYPES,
  isCourseType,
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
import { SOCIAL_PROOF_MIN, TESTIMONIALS } from "@/lib/testimonials";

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

/** Guest column next to the hero: three reasons, the catalog size and (when large enough) the learner count. */
function WhyCard({ courses, problems, free, learners }: { courses: number; problems: number | null; free: number | null; learners: number | null }) {
  const { t } = useI18n();
  const items: { icon: typeof Database; title: Key; body: Key }[] = [
    { icon: Database, title: "why.data.t", body: "why.data.b" },
    { icon: ShieldCheck, title: "why.grade.t", body: "why.grade.b" },
    { icon: Route, title: "why.path.t", body: "why.path.b" },
  ];
  return (
    <div className="flex flex-col gap-4 rounded-[26px] border border-stone-200 bg-white p-5 sm:p-6">
      <p className="text-xs font-bold uppercase tracking-[0.18em] text-brand-600">{t("why.title")}</p>
      <ul className="space-y-3.5">
        {items.map((it) => (
          <li key={it.title} className="flex gap-3">
            <span className="grid h-9 w-9 flex-none place-items-center rounded-xl bg-brand-50 text-brand-700">
              <it.icon className="h-[18px] w-[18px]" aria-hidden="true" />
            </span>
            <span>
              <span className="block text-sm font-bold text-stone-900">{t(it.title)}</span>
              <span className="block text-[13px] leading-snug text-stone-500">{t(it.body)}</span>
            </span>
          </li>
        ))}
      </ul>
      <div className="mt-auto space-y-1.5 border-t border-stone-100 pt-3 text-xs font-semibold text-stone-500">
        {problems !== null && free !== null && <p>{t("why.stats", { courses, problems, free })}</p>}
        {learners !== null && learners >= SOCIAL_PROOF_MIN && (
          <p className="flex items-center gap-1.5 text-brand-700">
            <Users className="h-3.5 w-3.5" aria-hidden="true" /> {t("why.learners", { n: learners.toLocaleString("vi-VN") })}
          </p>
        )}
      </div>
    </div>
  );
}

export default function CoursesPage() {
  const { t, lang } = useI18n();
  const { user, ready } = useAuth();
  const [prefs, setPrefsRaw] = useCatalogPrefs();
  // Filter / view changes animate the cards to their new place; typing in the search box does not.
  const setPrefs = (patch: Partial<CatalogPrefs>) => withViewTransition(() => setPrefsRaw(patch));
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [loadError, setLoadError] = useState(false);
  const [reload, setReload] = useState(0);
  const [statsLoaded, setStatsLoaded] = useState(false);
  const [streak, setStreak] = useState<number | null>(null);
  const [solvedAll, setSolvedAll] = useState<number | null>(null);
  const [rank, setRank] = useState<number | null>(null);
  const [learners, setLearners] = useState<number | null>(null);
  const [onboarding, setOnboarding] = useState<OnboardingChoice | null | undefined>(undefined); // undefined = not read yet

  useEffect(() => {
    setLoadError(false);
    setTopics(null);
    api
      .topics()
      .then(setTopics)
      .catch(() => setLoadError(true));
  }, [user?.id, reload]);

  // Guests: learner count for the "Why LYDATA" card (shown only above SOCIAL_PROOF_MIN).
  useEffect(() => {
    if (!ready || user) return;
    api
      .rankings("all", Intl.DateTimeFormat().resolvedOptions().timeZone)
      .then((r) => setLearners(r.total_learners))
      .catch(() => setLearners(null));
  }, [ready, user]);

  useEffect(() => {
    setOnboarding(user ? readOnboarding(user.id) : null);
  }, [user]);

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
  const started = topics ? PATH_ORDER.some((k) => courseStatus(progress[k]) !== "next") : true;
  // Nothing started yet: the course picked in the onboarding wins over the path order.
  const recommended = topics ? (!started && onboarding?.course ? onboarding.course : recommend(progress)) : null;
  // First sign-in (name already confirmed, so the two dialogs never stack) and no progress: ask goal + level.
  const showOnboarding = Boolean(user?.name_confirmed) && !user?.consent_required && topics !== null && !started && onboarding === null;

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

  // One filter per course (COURSE_META.category); a stale saved filter (e.g. the removed "theory") shows all.
  const activeType: CourseType | "all" = prefs.type !== "all" && isCourseType(prefs.type) && PATH_ORDER.some((k) => COURSE_META[k].category === prefs.type) ? prefs.type : "all";
  const matches = (key: CourseKey) => activeType === "all" || COURSE_META[key].category === activeType;
  const shown = PATH_ORDER.filter(matches);
  const countOf = (type: CourseType | "all") => (type === "all" ? PATH_ORDER.length : PATH_ORDER.filter((k) => COURSE_META[k].category === type).length);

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
                {user && onboarding?.course && recommended ? (
                  <>
                    <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#d8c6f0]">{t("catalog.suggestEyebrow")}</p>
                    <h1 className="max-w-xl text-2xl font-extrabold leading-tight sm:text-3xl">
                      {t("catalog.suggestTitle", { course: courseText(t, COURSE[recommended]).title })}
                    </h1>
                  </>
                ) : (
                  <>
                    <p className="text-xs font-bold uppercase tracking-[0.2em] text-[#d8c6f0]">{t("courses.eyebrow")}</p>
                    <h1 className="max-w-xl text-2xl font-extrabold leading-tight sm:text-3xl">{t("catalog.guestTitle")}</h1>
                  </>
                )}
                <p className="max-w-xl text-sm text-white/75">{t("courses.subtitle")}</p>
                {/* One primary action; signing in is a quiet text link (UI review 2026-12-07). */}
                <div className="relative flex flex-wrap items-center gap-x-5 gap-y-3">
                  <Link href={courseHref(COURSE[recommended ?? "foundations"])} className="inline-flex items-center gap-2 catalog-cta rounded-xl px-5 py-3 text-sm font-bold">
                    {t("courses.start")} <ArrowRight className="h-4 w-4" aria-hidden="true" />
                  </Link>
                  {ready && !user && (
                    <span className="text-sm text-white/70">
                      {t("catalog.haveAccount")}{" "}
                      <Link href="/login" className="font-bold text-white underline-offset-4 hover:underline">
                        {t("catalog.signInLink")}
                      </Link>
                    </span>
                  )}
                  {user && onboarding && (
                    <button
                      onClick={() => {
                        clearOnboarding(user.id);
                        setOnboarding(null);
                      }}
                      className="text-sm font-semibold text-white/70 underline-offset-4 hover:text-white hover:underline"
                    >
                      {t("catalog.redoOnboarding")}
                    </button>
                  )}
                </div>
              </>
            )}
          </div>
          {user ? (
            <div className="grid grid-cols-2 gap-3">
              <StatTile label={t("catalog.streak")} value={streak} suffix={` ${t("catalog.days")}`} loading={!statsLoaded} />
              <StatTile label={t("catalog.solvedAll")} value={solvedAll} loading={!statsLoaded} />
              <StatTile label={t("catalog.rank")} value={rank} prefix="#" loading={!statsLoaded} />
              <StatTile label={t("catalog.certs")} value={topics ? certificates : null} loading={!topics && !loadError} />
            </div>
          ) : (
            // Guests: why this platform + its size in one line, instead of four big number tiles (UI review 2026-12-07).
            <WhyCard courses={PATH_ORDER.length} problems={topics ? totals.problems : null} free={topics ? totals.free : null} learners={learners} />
          )}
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

        {/* Real, consented quotes only (lib/testimonials.ts); hidden while the list is empty. */}
        {TESTIMONIALS.length > 0 && (
          <section className="mt-10">
            <p className="text-xs font-bold uppercase tracking-[0.2em] text-brand-600">{t("testi.eyebrow")}</p>
            <h2 className="mt-1 text-2xl font-extrabold tracking-tight text-stone-900">{t("testi.title")}</h2>
            <div className="mt-4 grid gap-4 md:grid-cols-3">
              {TESTIMONIALS.slice(0, 3).map((q) => (
                <figure key={q.name} className="flex flex-col gap-3 rounded-2xl border border-stone-200 bg-white p-5">
                  <blockquote className="text-sm leading-relaxed text-stone-700">“{q.quote[lang]}”</blockquote>
                  <figcaption className="mt-auto text-xs">
                    <span className="font-bold text-stone-900">{q.name}</span>
                    <span className="text-stone-500"> · {q.role[lang]}</span>
                  </figcaption>
                </figure>
              ))}
            </div>
          </section>
        )}

        {/* ---------------------------------------------------------- controls */}
        <section className="mt-10">
          <div>
            <p className="text-xs font-bold uppercase tracking-[0.2em] text-brand-600">{t("catalog.pathEyebrow")}</p>
            <h2 className="mt-1 text-2xl font-extrabold tracking-tight text-stone-900 sm:text-3xl">{t("catalog.pathTitle")}</h2>
          </div>
        </section>

        {/* type chips: one scrollable row on phones, wrapped on larger screens */}
        <div role="group" aria-label={t("catalog.filterLabel")} className="catalog-chips -mx-4 mt-4 flex gap-2 overflow-x-auto px-4 pb-1 sm:mx-0 sm:flex-wrap sm:px-0">
          {([{ key: "all", color: "#b99bdc" }, ...COURSE_TYPES.filter((ct) => countOf(ct.key) > 0)] as { key: CourseType | "all"; color: string }[]).map((ty) => {
            const on = activeType === ty.key;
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
            <button onClick={() => setPrefs({ type: "all" })} className="font-semibold text-brand-600 hover:underline">
              {t("catalog.reset")}
            </button>
          </div>
        )}

        {/* ---------------------------------------------------------- courses */}
        {topics &&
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
          })}
      </main>
      {showOnboarding && user && <OnboardingDialog userId={user.id} onDone={setOnboarding} />}
      <AppFooter />
    </>
  );
}
