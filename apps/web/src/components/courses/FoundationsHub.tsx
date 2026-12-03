// apps/web/src/components/courses/FoundationsHub.tsx
// Hub of a theory-only course (Data Foundations, Data Visualization, Critical Thinking): ordered lessons with quiz count and "learned" progress.
// No problems, so no difficulty filters; the last topic holds the final exam quiz.
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { BookOpen, CheckCircle2, ChevronRight, Crown, GraduationCap, ListChecks, Lock } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { CourseHero, type HeroCta } from "@/components/courses/CourseHero";
import { EnrollToast } from "@/components/courses/EnrollToast";
import { PracticeCalendar } from "@/components/problems/PracticeCalendar";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { CourseKey, TopicListItem } from "@/lib/api/models";
import { useGate } from "@/components/AccessGate";
import { useI18n } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";

export function FoundationsHub({ course: courseKey }: { course: CourseKey }) {
  const { t, lang } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  // Premium topics stay hidden (title only, padlock) for guests and Free learners (owner decision 2026-12-03).
  const isLocked = (tp: TopicListItem) => tp.access === "premium" && !user?.has_premium;
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api
      .topics(courseKey)
      .then(setTopics)
      .catch((e: Error) => setError(e.message));
  }, [courseKey, lang]);

  const learned = topics?.filter((tp) => tp.lesson_learned).length ?? 0;
  const nextLesson = topics?.find((tp) => !tp.lesson_learned && !isLocked(tp)) ?? topics?.[0];
  const cta: HeroCta | null = nextLesson
    ? { label: t(learned > 0 ? "catalog.resume" : "catalog.start"), sub: nextLesson.title, href: `/lessons/${nextLesson.slug}` }
    : null;

  return (
    <>
      <AppHeader />
      <main className="page-container py-6 sm:py-8">
        <CourseHero courseKey={courseKey} topics={topics} theory cta={cta} />
        <EnrollToast courseKey={courseKey} />
        <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_300px]">
        <section className="min-w-0">
          {error && <ErrorBox message={error} />}
          {!topics && !error && <PageLoading />}

          <ol className="space-y-3">
            {topics?.map((tp, i) => {
              const exam = i === topics.length - 1 && tp.slug.endsWith("final-exam");
              const lockedTopic = isLocked(tp);
              return (
                <li key={tp.slug}>
                  <Link
                    href={`/lessons/${tp.slug}`}
                    onClick={(e) => {
                      if (!lockedTopic) return;
                      e.preventDefault();
                      openGate(user ? "premium" : "login", `/lessons/${tp.slug}`);
                    }}
                    aria-disabled={lockedTopic || undefined}
                    className={clsx(
                      lockedTopic && "opacity-75",
                      "group flex items-center gap-4 rounded-2xl border bg-white px-5 py-4 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md",
                      exam ? "hub-theory-row border-brand-200" : "border-stone-200",
                    )}
                  >
                    <span className="grid h-9 w-9 shrink-0 place-items-center rounded-xl bg-brand-gradient-diag text-sm font-bold text-white">
                      {lockedTopic ? <Lock className="h-4 w-4" /> : exam ? <GraduationCap className="h-4 w-4" /> : i + 1}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className="flex items-center gap-2 font-semibold text-stone-900 group-hover:text-brand-700">
                        {tp.title}
                        {tp.access === "premium" && (
                          <span className="flex items-center gap-1 rounded-full bg-amber-100 px-2 py-0.5 text-[10px] font-bold uppercase text-amber-700">
                            <Crown className="h-3 w-3" /> {t("hub.premium")}
                          </span>
                        )}
                        {tp.lesson_learned && (
                          <span className="flex items-center gap-1 rounded-full bg-brand-100 px-2 py-0.5 text-[10px] font-bold uppercase text-brand-700">
                            <CheckCircle2 className="h-3 w-3" /> {t("lesson.badge")}
                          </span>
                        )}
                      </span>
                      <span className="block truncate text-xs text-stone-500">
                        {lockedTopic ? t("lesson.lockedTitle") : tp.description}
                      </span>
                    </span>
                    <span className="hidden shrink-0 items-center gap-3 text-xs text-stone-500 sm:flex">
                      {tp.has_lesson && !exam && (
                        <span className="flex items-center gap-1">
                          <BookOpen className="h-3.5 w-3.5" /> {t("lesson.theory")}
                        </span>
                      )}
                      {tp.quiz_count > 0 && (
                        <span className="flex items-center gap-1">
                          <ListChecks className="h-3.5 w-3.5" /> {tp.quiz_count} {t("lesson.quizzes").toLowerCase()}
                        </span>
                      )}
                    </span>
                    <ChevronRight className="h-5 w-5 shrink-0 text-stone-400 transition group-hover:translate-x-0.5" />
                  </Link>
                </li>
              );
            })}
          </ol>
        </section>

        <aside className="space-y-4 lg:sticky lg:top-20 lg:self-start">
          <div className="rounded-2xl border border-stone-200 bg-white p-5 text-sm text-stone-600 shadow-sm">
            <h3 className="mb-2 font-bold text-stone-900">{t("fnd.howTitle")}</h3>
            <p>{t(courseKey === "foundations" ? "fnd.howBody" : "fnd.howBodyTheory")}</p>
          </div>
          <PracticeCalendar courseKey={courseKey} />
        </aside>
        </div>
      </main>
      <AppFooter />
    </>
  );
}
