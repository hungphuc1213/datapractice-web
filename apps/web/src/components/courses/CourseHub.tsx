// apps/web/src/components/courses/CourseHub.tsx
// Course hub (SQL, Python, Excel, Statistics, Python Fundamentals / Intermediate Python, KPI, Storytelling): filters (left), topics as expandable lists (center),
// practice calendar (right, ≥ 1280px only: UI review 2026-12-07).
"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useMemo, useState } from "react";
import { BookOpen, Bookmark, CheckCircle2, ChevronDown, ChevronRight, Crown, Flame, Lock, Sigma } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { CourseGuide } from "@/components/courses/CourseGuide";
import { CourseHero, type HeroCta } from "@/components/courses/CourseHero";
import { EnrollToast } from "@/components/courses/EnrollToast";
import { DifficultyBadge, StatusIcon } from "@/components/Badges";
import { EMPTY_FILTERS, FilterSidebar, type Filters } from "@/components/problems/FilterSidebar";
import { PracticeCalendar } from "@/components/problems/PracticeCalendar";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { CourseKey, Difficulty, ProblemListItem, TopicListItem } from "@/lib/api/models";
import { useGate } from "@/components/AccessGate";
import { useI18n } from "@/lib/i18n";
import { courseAccess } from "@/lib/access";
import { DAX_FORMULAS_HREF } from "@/lib/courses";
import { POINTS } from "@/lib/points";
import { useAuth } from "@/lib/useUser";

function matches(p: ProblemListItem, f: Filters, ignoreDifficulty = false): boolean {
  const q = f.q.trim().toLowerCase();
  return (
    (ignoreDifficulty || f.difficulties.length === 0 || f.difficulties.includes(p.difficulty)) &&
    (f.status === "all" || p.status === f.status) &&
    (!q || p.title.toLowerCase().includes(q) || p.slug.includes(q) || p.tags.some((t) => t.includes(q)))
  );
}

/** Reads ?topic=. Alone in its Suspense boundary (useSearchParams needs one): when the whole hub was inside, it hydrated
 *  after the sign-in data had arrived and did not match the server HTML (hydration errors, fixed 2026-12-24). */
function TopicParam({ onChange }: { onChange: (topic: string | null) => void }) {
  const topic = useSearchParams().get("topic");
  useEffect(() => onChange(topic), [topic, onChange]);
  return null;
}

function ProblemsHub({ courseKey }: { courseKey: CourseKey }) {
  const [wanted, setWanted] = useState<string | null>(null); // ?topic= of the URL (TopicParam)
  const { t: tr } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  // Guests may open free problems (read the statement, sign in on Run / Submit); Premium ones ask first.
  const locked = (p: ProblemListItem) => (p.access === "premium" && !user?.has_premium ? (user ? "premium" : "login") : null);
  const openProblem = (e: React.MouseEvent, p: ProblemListItem) => {
    const reason = locked(p);
    if (!reason) return; // normal navigation
    e.preventDefault();
    openGate(reason, `/problems/${p.topic_slug}/${p.slug}`);
  };
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [problems, setProblems] = useState<ProblemListItem[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [filters, setFilters] = useState<Filters>(EMPTY_FILTERS);
  const [open, setOpen] = useState<Set<string>>(new Set());

  useEffect(() => {
    Promise.all([api.topics(courseKey), api.problems({ course: courseKey })])
      .then(([t, p]) => {
        setTopics(t);
        setProblems(p);
      })
      .catch((e: Error) => setError(e.message));
  }, [courseKey]);

  // Open the topic from ?topic=, else the first topic that still has unsolved problems.
  useEffect(() => {
    if (!topics) return;
    const first = topics.find((x) => x.slug === wanted) ?? topics.find((x) => !topicDone(x)) ?? topics[0];
    if (first) setOpen(new Set([first.slug]));
  }, [topics, wanted]);

  const visible = useMemo(() => (problems ?? []).filter((p) => matches(p, filters)), [problems, filters]);
  const counts = useMemo(() => {
    const c: Record<Difficulty, number> = { easy: 0, medium: 0, hard: 0 };
    (problems ?? []).filter((p) => matches(p, filters, true)).forEach((p) => c[p.difficulty]++);
    return c;
  }, [problems, filters]);
  const filtering = filters.difficulties.length > 0 || filters.status !== "all" || filters.q.trim() !== "";

  const solved = topics?.reduce((n, t) => n + t.solved_count, 0) ?? 0;
  const accessMode = topics ? courseAccess(topics).mode : null;
  // Hero CTA: jump to (and open) the first unfinished topic. A theory-only topic (no problems, e.g. KPI 1-3)
  // counts as finished once its lesson is learned, so the course starts at topic 1 instead of skipping to the
  // first topic with problems. Everything finished: "Review the course" from topic 1.
  const firstOpen = topics?.find((x) => !topicDone(x));
  const nextTopic = firstOpen ?? topics?.[0];
  const started = solved > 0 || (topics ?? []).some((x) => x.lesson_learned);
  const cta: HeroCta | null = nextTopic
    ? {
        label: tr(!firstOpen ? "catalog.review" : started ? "catalog.resume" : "catalog.start"),
        sub: nextTopic.title,
        onClick: () => {
          setOpen((o) => new Set(o).add(nextTopic.slug));
          requestAnimationFrame(() => document.getElementById(`topic-${nextTopic.slug}`)?.scrollIntoView({ behavior: "smooth", block: "start" }));
        },
      }
    : null;

  const toggle = (slug: string) =>
    setOpen((s) => {
      const next = new Set(s);
      if (next.has(slug)) next.delete(slug);
      else next.add(slug);
      return next;
    });

  return (
    <>
      <Suspense>
        <TopicParam onChange={setWanted} />
      </Suspense>
      <main className="page-container py-6 sm:py-8">
        <CourseHero courseKey={courseKey} topics={topics} theory={false} cta={cta} />
        <EnrollToast courseKey={courseKey} />
        {/* The right column (calendar / "what you will learn") needs ≥ 1280px; below that the topic list keeps its width. */}
        <div className="grid gap-6 lg:grid-cols-[220px_minmax(0,1fr)] xl:grid-cols-[220px_minmax(0,1fr)_300px]">
        <FilterSidebar filters={filters} onChange={setFilters} counts={counts} />

        <section className="min-w-0">
          {error && <ErrorBox message={error} />}
          {!topics && !error && <PageLoading />}
          {topics && <CourseGuide courseKey={courseKey} started={started} />}
          {topics && courseKey === "pbii" && (
            <Link
              href={DAX_FORMULAS_HREF}
              className="group mb-3 flex items-center gap-3 rounded-2xl border border-stone-200 bg-white px-5 py-3.5 shadow-sm transition hover:border-brand-300"
            >
              <Sigma className="h-5 w-5 shrink-0 text-brand-600" aria-hidden="true" />
              <span className="min-w-0 flex-1">
                <span className="block text-sm font-semibold text-stone-900 group-hover:text-brand-700">{tr("dax.cta")}</span>
                <span className="block text-[13px] text-stone-500">{tr("dax.ctaText")}</span>
              </span>
              {!user?.has_premium && <Lock className="h-3.5 w-3.5 text-amber-500" />}
              <ChevronRight className="h-4 w-4 text-brand-400" />
            </Link>
          )}

          <div className="space-y-3">
            {topics?.map((t, i) => {
              const items = visible.filter((p) => p.topic_slug === t.slug);
              const isOpen = open.has(t.slug) || (filtering && items.length > 0);
              const tpct = t.problem_count ? Math.round((100 * t.solved_count) / t.problem_count) : 0;
              return (
                <div key={t.slug} id={`topic-${t.slug}`} className="scroll-mt-20 overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
                  <button
                    onClick={() => toggle(t.slug)}
                    className="flex w-full items-center gap-4 px-5 py-4 text-left transition hover:bg-stone-50"
                    aria-expanded={isOpen}
                  >
                    <span className="grid h-9 w-9 shrink-0 place-items-center rounded-xl bg-brand-gradient-diag text-sm font-bold text-white">
                      {i + 1}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className="flex items-center gap-2 font-semibold text-stone-900">
                        {t.title}
                        {/* Per-topic access only when the course is partly free; a fully free / Premium course says it once in the hero. */}
                        {accessMode === "partial" &&
                          (t.access === "free" ? (
                            <span className="rounded-full bg-emerald-100 px-2 py-0.5 text-[10px] font-bold uppercase text-emerald-700">
                              {tr("hub.free")}
                            </span>
                          ) : (
                            <span className="flex items-center gap-1 rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-bold uppercase text-amber-700">
                              <Crown className="h-3 w-3" /> {tr("hub.premium")}
                            </span>
                          ))}
                        {t.lesson_learned && (
                          <span className="flex items-center gap-1 rounded-full bg-brand-100 px-2 py-0.5 text-[10px] font-bold uppercase text-brand-700">
                            <CheckCircle2 className="h-3 w-3" /> {tr("lesson.badge")}
                          </span>
                        )}
                      </span>
                      <span className="block truncate text-xs text-stone-500">{t.description}</span>
                    </span>
                    <span className="hidden w-28 shrink-0 sm:block">
                      <span className="block text-right text-xs text-stone-500">
                        {filtering
                          ? `${items.length} ${tr("hub.match")}`
                          : t.problem_count === 0
                            ? `${t.quiz_count} ${tr("lesson.quizzes").toLowerCase()}`
                            : `${t.solved_count}/${t.problem_count} ${tr("hub.solved")}`}
                      </span>
                      <span className="mt-1 block h-1 overflow-hidden rounded-full bg-stone-100">
                        <span className="block h-full rounded-full bg-brand-gradient" style={{ width: `${tpct}%` }} />
                      </span>
                    </span>
                    <ChevronDown
                      className={clsx("h-5 w-5 shrink-0 text-stone-400 transition-transform", isOpen && "rotate-180")}
                    />
                  </button>

                  {isOpen && (
                    <ul className="divide-y divide-stone-100 border-t border-stone-100">
                      {(t.has_lesson || t.quiz_count > 0) && !filtering && (
                        <li>
                          <Link
                            href={`/lessons/${t.slug}`}
                            onClick={(e) => {
                              // Premium theory + quizzes are locked for guests / Free learners (audit A1).
                              if (t.access !== "premium" || user?.has_premium) return;
                              e.preventDefault();
                              openGate(user ? "premium" : "login", `/lessons/${t.slug}`);
                            }}
                            className="hub-theory-row group flex items-center gap-3 px-5 py-3 transition hover:bg-brand-50"
                          >
                            <BookOpen className="h-4 w-4 text-brand-600" />
                            <span className="flex-1 text-sm font-semibold text-brand-800 group-hover:text-brand-900">
                              {tr("lesson.theory")}
                              {t.quiz_count > 0 && (
                                <span className="ml-2 font-normal text-stone-500">
                                  · {t.quiz_count} {tr("lesson.quizzes").toLowerCase()}
                                </span>
                              )}
                            </span>
                            {t.lesson_learned && <CheckCircle2 className="h-4 w-4 text-emerald-500" />}
                            {t.access === "premium" && !user?.has_premium && <Lock className="h-3.5 w-3.5 text-amber-500" />}
                            <ChevronRight className="h-4 w-4 text-brand-400" />
                          </Link>
                        </li>
                      )}
                      {/* Theory-only topics (no problems at all) show just the theory row, not "no match". */}
                      {items.length === 0 && t.problem_count > 0 && (
                        <li className="px-5 py-4 text-sm text-stone-500">{tr("hub.noMatch")}</li>
                      )}
                      {items.map((p) => (
                        <li key={p.slug}>
                          <Link
                            href={`/problems/${t.slug}/${p.slug}`}
                            onClick={(e) => openProblem(e, p)}
                            className="group flex items-center gap-3 px-5 py-3 transition hover:bg-brand-50/50"
                          >
                            <StatusIcon status={p.status} />
                            <span className="min-w-0 flex-1">
                              <span className="line-clamp-2 text-sm font-medium text-stone-800 group-hover:text-brand-700 sm:line-clamp-none sm:block sm:truncate">
                                {p.title}
                                {p.bookmarked && (
                                  <Bookmark className="ml-1.5 inline h-3.5 w-3.5 fill-amber-400 text-amber-400" />
                                )}
                              </span>
                              <span className="mt-0.5 hidden gap-1 sm:flex">
                                {p.tags.slice(0, 3).map((tag) => (
                                  <span key={tag} className="rounded bg-stone-100 px-1.5 py-0.5 text-[10px] text-stone-500">
                                    {tag}
                                  </span>
                                ))}
                              </span>
                            </span>
                            {p.best_score !== null && (
                              <span className="hidden text-xs text-stone-500 md:block">{Math.round(p.best_score)}%</span>
                            )}
                            {locked(p) === "premium" && <Lock className="h-3.5 w-3.5 text-amber-500" />}
                            <span className="hidden items-center gap-0.5 text-[11px] font-bold tabular-nums text-amber-600 sm:flex" title={tr("spot.pointsHint")}>
                              <Flame className="h-3 w-3" aria-hidden="true" />
                              {POINTS[p.difficulty]}
                            </span>
                            <DifficultyBadge difficulty={p.difficulty} />
                          </Link>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              );
            })}
          </div>
        </section>

        <aside className="hidden space-y-4 xl:sticky xl:top-20 xl:block xl:self-start">
          <PracticeCalendar courseKey={courseKey} />
        </aside>
        </div>
      </main>
      <AppFooter />
    </>
  );
}

export function CourseHub({ course }: { course: CourseKey }) {
  return (
    <>
      <AppHeader />
      <ProblemsHub courseKey={course} />
    </>
  );
}

/** A topic with problems is done when every problem is solved; a theory-only topic when its lesson is learned. */
function topicDone(x: { problem_count: number; solved_count: number; has_lesson: boolean; lesson_learned: boolean }): boolean {
  return x.problem_count > 0 ? x.solved_count >= x.problem_count : !x.has_lesson || x.lesson_learned;
}
