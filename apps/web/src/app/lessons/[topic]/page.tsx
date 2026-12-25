// apps/web/src/app/lessons/[topic]/page.tsx
// Theory lesson of a topic: lesson (learner's language), "mark as learned", quizzes, comments.
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import { BookOpen, CheckCircle2, ChevronRight, Circle, ListChecks, Lock, PlayCircle, Sparkles } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { useGate } from "@/components/AccessGate";
import { Markdown } from "@/components/Markdown";
import { LessonComments } from "@/components/lessons/LessonComments";
import { LessonToc, ReadingTime } from "@/components/lessons/LessonToc";
import { QuizPanel, type QuizNext } from "@/components/lessons/QuizPanel";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { Lesson, QuizAttemptResult } from "@/lib/api/models";
import { COURSE, THEORY_ONLY, courseHref, courseText, topicHref } from "@/lib/courses";
import { notifyCourseProgress } from "@/lib/courseProgress";
import { useI18n } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";
import { usePageTitle } from "@/lib/usePageTitle";

export default function LessonPage() {
  const { topic } = useParams<{ topic: string }>();
  const { t, lang } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [openQuiz, setOpenQuiz] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  usePageTitle(lesson?.topic_title);

  const load = useCallback(() => {
    api
      .lesson(topic)
      .then(setLesson)
      .catch((e: Error) => setError(e.message));
  }, [topic]);

  useEffect(() => {
    setLesson(null);
    setError(null);
    load();
  }, [load, lang, user?.id]);

  const next = `/lessons/${topic}`;

  // Theory-only course (Data Foundations), or a lesson-only topic of KPI / Storytelling: the footer link goes to
  // the next lesson, not to problems.
  const [noProblems, setNoProblems] = useState(false);
  const theory = lesson ? THEORY_ONLY.has(lesson.course) || noProblems : false;
  const [nextLesson, setNextLesson] = useState<string | null>(null);
  useEffect(() => {
    if (!lesson) return setNextLesson(null);
    api
      .topics(lesson.course)
      .then((list) => {
        const i = list.findIndex((x) => x.slug === lesson.topic_slug);
        setNoProblems(i >= 0 && list[i].problem_count === 0);
        setNextLesson(i >= 0 && i + 1 < list.length ? list[i + 1].slug : null);
      })
      .catch(() => setNextLesson(null));
  }, [lesson?.course, lesson?.topic_slug]); // eslint-disable-line react-hooks/exhaustive-deps

  async function toggleLearned() {
    if (!lesson) return;
    if (!user) return openGate("login", next);
    setSaving(true);
    try {
      const r = await api.setLearned(topic, !lesson.learned);
      setLesson({ ...lesson, learned: r.learned, learned_at: r.learned ? new Date().toISOString() : null });
    } finally {
      setSaving(false);
    }
  }

  const locked = lesson?.access === "locked";

  function startQuiz(slug: string) {
    if (!user) return openGate("login", next);
    if (locked) return; // locked: the button links to /pricing instead
    setOpenQuiz(slug);
    // Opening a quiz means the lesson has been read (owner rule 2026-12-17): mark it as learned once.
    if (lesson && !lesson.learned) {
      setLesson((l) => (l ? { ...l, learned: true, learned_at: new Date().toISOString() } : l));
      api
        .setLearned(topic, true)
        .catch(() => setLesson((l) => (l ? { ...l, learned: false, learned_at: null } : l)));
    }
  }

  function graded(slug: string, r: QuizAttemptResult) {
    if (lesson) {
      // Every quiz of this lesson attempted: if this is the course's last topic, the certificate pop-up may open.
      const quizzesDone = lesson.quizzes.every((q) => q.slug === slug || q.attempts > 0);
      notifyCourseProgress({ course: lesson.course, topic: lesson.topic_slug, kind: "quiz", quizzesDone });
    }
    setLesson((l) =>
      l
        ? {
            ...l,
            quizzes: l.quizzes.map((q) => (q.slug === slug ? { ...q, best_score: r.best_score, attempts: r.attempts } : q)),
          }
        : l,
    );
  }

  const course = lesson ? courseText(t, COURSE[lesson.course]) : null;

  /** After a quiz: the next quiz of this lesson, else the topic's problems, else the next lesson / back to the course. */
  function quizNext(slug: string): QuizNext | null {
    if (!lesson) return null;
    const i = lesson.quizzes.findIndex((q) => q.slug === slug);
    const after = i >= 0 ? lesson.quizzes[i + 1] : undefined;
    if (after) return { label: t("quiz.nextQuiz"), onClick: () => setOpenQuiz(after.slug) };
    if (!theory) return { label: t("lesson.practice"), href: topicHref(lesson.course, lesson.topic_slug) };
    return nextLesson
      ? { label: t("lesson.nextLesson"), href: `/lessons/${nextLesson}` }
      : { label: t("lesson.backCourse"), href: courseHref(COURSE[lesson.course]) };
  }

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        {error && <ErrorBox message={error} />}
        {!lesson && !error && <PageLoading />}
        {lesson && course && (
          <>
            <nav className="mb-3 flex items-center gap-1 text-xs text-stone-500">
              <Link href={topicHref(lesson.course, lesson.topic_slug).split("?")[0]} className="hover:text-brand-700">
                {course.title}
              </Link>
              <ChevronRight className="h-3 w-3" />
              <span>{lesson.topic_title}</span>
            </nav>
            <p className="mb-1 flex items-center gap-1.5 text-xs font-semibold uppercase tracking-[0.2em] text-brand-600">
              <BookOpen className="h-3.5 w-3.5" /> {t("lesson.eyebrow")}
            </p>
            <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{lesson.topic_title}</h1>
            {!locked && lesson.lesson_md && (
              <p className="mt-2 flex flex-wrap items-center gap-x-4 gap-y-1 text-[13px] text-stone-500">
                <ReadingTime md={lesson.lesson_md} />
                {lesson.quizzes.length > 0 && (
                  <span className="inline-flex items-center gap-1.5">
                    <ListChecks className="h-3.5 w-3.5" /> {lesson.quizzes.length} {t("lesson.quizzes").toLowerCase()}
                  </span>
                )}
              </p>
            )}

            <div className="mt-6 grid gap-x-10 gap-y-4 lg:grid-cols-[minmax(0,1fr)_230px]">
            <aside className="min-w-0 lg:order-2">
              {!locked && lesson.lesson_md && <LessonToc md={lesson.lesson_md} quiz={lesson.quizzes.length > 0} />}
            </aside>
            <div className="min-w-0">
            <article className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm sm:p-8">
              {locked ? null : lesson.lesson_md ? (
                <Markdown lesson>{withoutLeadingTitle(lesson.lesson_md)}</Markdown>
              ) : (
                <p className="text-sm text-stone-500">{t("lesson.empty")}</p>
              )}

              {locked && (
                <div className="rounded-2xl border border-amber-200 bg-amber-50 p-5">
                  <p className="flex items-center gap-2 font-bold text-amber-900">
                    <Lock className="h-4 w-4" /> {t("lesson.lockedTitle")}
                  </p>
                  <p className="mt-1 text-sm text-amber-900/80">{t("lesson.lockedBody")}</p>
                  <div className="mt-3 flex flex-wrap gap-2">
                    <Link
                      href="/pricing"
                      className="inline-flex items-center gap-1.5 rounded-xl bg-brand-gradient px-4 py-2 text-sm font-bold text-white shadow-sm hover:brightness-110"
                    >
                      <Sparkles className="h-4 w-4" /> {t("lesson.lockedCta")}
                    </Link>
                    {!user && (
                      <button
                        onClick={() => openGate("login", next)}
                        className="rounded-xl bg-white px-4 py-2 text-sm font-semibold text-stone-800 ring-1 ring-stone-200"
                      >
                        {t("lesson.lockedLogin")}
                      </button>
                    )}
                  </div>
                </div>
              )}

              {!locked && (
              <div className="mt-8 flex flex-wrap items-center justify-between gap-3 border-t border-stone-100 pt-5">
                <button
                  onClick={toggleLearned}
                  disabled={saving}
                  title={lesson.learned ? t("lesson.unmark") : undefined}
                  className={clsx(
                    "flex items-center gap-2 rounded-xl px-4 py-2 text-sm font-semibold transition",
                    lesson.learned
                      ? "bg-emerald-50 text-emerald-700 ring-1 ring-emerald-200 hover:bg-emerald-100"
                      : "bg-brand-gradient text-white shadow-sm hover:opacity-95",
                  )}
                >
                  {lesson.learned ? <CheckCircle2 className="h-4 w-4" /> : <Circle className="h-4 w-4" />}
                  {lesson.learned ? t("lesson.learned") : t("lesson.markLearned")}
                </button>
                {theory ? (
                  <Link
                    href={nextLesson ? `/lessons/${nextLesson}` : courseHref(COURSE[lesson.course])}
                    className="flex items-center gap-1.5 text-sm font-semibold text-brand-700 hover:underline"
                  >
                    {nextLesson ? t("lesson.nextLesson") : t("lesson.backCourse")} <ChevronRight className="h-4 w-4" />
                  </Link>
                ) : (
                  <Link
                    href={topicHref(lesson.course, lesson.topic_slug)}
                    className="flex items-center gap-1.5 text-sm font-semibold text-brand-700 hover:underline"
                  >
                    <PlayCircle className="h-4 w-4" /> {t("lesson.practice")}
                  </Link>
                )}
              </div>
              )}
            </article>

            {lesson.quizzes.length > 0 && (
              <section id="lesson-quiz" className="mt-10 scroll-mt-20">
                <h2 className="flex items-center gap-2 text-lg font-bold text-stone-900">
                  <ListChecks className="h-5 w-5 text-brand-600" /> {t("lesson.quizzes")}
                </h2>
                <p className="mb-4 text-xs text-stone-500">{t("lesson.quizHint")}</p>
                <div className="space-y-3">
                  {lesson.quizzes.map((q) =>
                    openQuiz === q.slug ? (
                      <QuizPanel
                        key={q.slug}
                        slug={q.slug}
                        onClose={() => setOpenQuiz(null)}
                        onGraded={(r) => graded(q.slug, r)}
                        next={quizNext(q.slug)}
                      />
                    ) : (
                      <div
                        key={q.slug}
                        className="flex items-center gap-4 rounded-2xl border border-stone-200 bg-white px-5 py-4 shadow-sm"
                      >
                        <div className="min-w-0 flex-1">
                          <div className="font-semibold text-stone-900">{q.title}</div>
                          <div className="text-xs text-stone-500">
                            {t("lesson.questions", { n: q.question_count })} ·{" "}
                            {q.best_score === null ? t("lesson.notTaken") : t("lesson.best", { score: q.best_score })}
                          </div>
                        </div>
                        {q.best_score === 100 && <CheckCircle2 className="h-5 w-5 text-emerald-500" />}
                        {locked ? (
                          <Link
                            href="/pricing"
                            className="flex items-center gap-1.5 rounded-xl border border-amber-200 bg-amber-50 px-3.5 py-1.5 text-sm font-semibold text-amber-800"
                          >
                            <Lock className="h-3.5 w-3.5" /> {t("lesson.quizLocked")}
                          </Link>
                        ) : (
                          <button
                            onClick={() => startQuiz(q.slug)}
                            className="rounded-xl border border-brand-200 px-3.5 py-1.5 text-sm font-semibold text-brand-700 hover:bg-brand-50"
                          >
                            {q.attempts > 0 ? t("lesson.retakeQuiz") : t("lesson.startQuiz")}
                          </button>
                        )}
                      </div>
                    ),
                  )}
                </div>
              </section>
            )}

            {!locked && (
            <LessonComments
              topicSlug={lesson.topic_slug}
              comments={lesson.comments}
              signedIn={!!user}
              onSignIn={() => openGate("login", next)}
              onChange={(fresh, removedId) =>
                setLesson((l) =>
                  fresh
                    ? { ...fresh, quizzes: l?.quizzes ?? fresh.quizzes }
                    : l && { ...l, comments: l.comments.filter((c) => c.id !== removedId && c.parent_id !== removedId) },
                )
              }
            />
            )}
            </div>
            </div>
          </>
        )}
      </main>
    </>
  );
}

/** The page already shows the topic title as <h1>; a leading "# ..." in the lesson body would repeat it (or show an
 * older title when the lesson was written before the topic was renamed). */
function withoutLeadingTitle(md: string): string {
  return md.replace(/^\s*#\s+[^\n]*\n+/, "");
}
