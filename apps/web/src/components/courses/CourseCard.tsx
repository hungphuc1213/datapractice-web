// apps/web/src/components/courses/CourseCard.tsx
// Uniform course card of the /courses catalog (roadmap and grid views): every card has the same height,
// title and tagline are clamped to two lines, skills to one row, progress and CTA pinned to the bottom.
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useRef } from "react";
import { ArrowRight, Check, Crown, Lock, LockOpen } from "lucide-react";
import clsx from "clsx";
import { COURSE_META, TYPE_COLOR, type Course, courseHref, courseText } from "@/lib/courses";
import { useI18n, type Key } from "@/lib/i18n";
import { type CourseAccessInfo, formatPositions } from "@/lib/access";
import { useInView } from "@/lib/motion";
import { CourseArt } from "./CourseArt";
import { courseTransitionName, navigateWithTransition } from "@/lib/viewTransition";

export type CourseProgress = {
  done: number; // solved problems, or learned lessons for theory-only courses
  total: number;
  theory: boolean;
  units: number; // topics / lessons
  quizzes: number;
  premiumTopics: number;
  access: CourseAccessInfo;
};

export type CourseStatus = "done" | "now" | "next";

export function courseStatus(p: CourseProgress | null): CourseStatus {
  if (!p || p.done === 0) return "next";
  return p.total > 0 && p.done >= p.total ? "done" : "now";
}

export function CourseCard({
  course,
  progress,
  hasPremium,
  recommended = false,
}: {
  course: Course;
  progress: CourseProgress | null;
  hasPremium: boolean;
  recommended?: boolean;
}) {
  const { t } = useI18n();
  const router = useRouter();
  const text = courseText(t, course);
  const meta = COURSE_META[course.key];
  const status = courseStatus(progress);
  const pct = progress && progress.total ? Math.round((100 * progress.done) / progress.total) : 0;
  const href = courseHref(course);
  const mode = progress?.access.mode ?? null;
  const freeList = progress ? formatPositions(progress.access.freePositions) : "";
  const ref = useRef<HTMLAnchorElement>(null);
  const inView = useInView(ref); // the progress bar fills once the card scrolls into view

  return (
    <Link
      ref={ref}
      href={href}
      style={{ viewTransitionName: `course-card-${course.key}` }}
      onClick={(e) => {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return; // keep "open in new tab"
        e.preventDefault();
        navigateWithTransition(router.push, href);
      }}
      className={clsx(
        "catalog-card group relative flex h-full min-h-[320px] flex-col gap-2 rounded-[22px] border bg-white p-5 transition duration-300",
        "hover:-translate-y-1 hover:shadow-xl hover:shadow-brand-900/15 focus-visible:outline-none focus-visible:ring-4 focus-visible:ring-brand-200",
        recommended ? "border-brand-400" : "border-stone-200 hover:border-brand-400",
      )}
    >
      {/* Banner illustration for the course, access badge and progress state on top of it. */}
      <div className="relative -mx-5 -mt-5 h-[118px] overflow-hidden rounded-t-[21px]">
        <CourseArt courseKey={course.key} className="h-full w-full transition duration-500 group-hover:scale-[1.04]" />
        <div className="absolute inset-x-3 top-3 flex items-start justify-between gap-2">
          <span>
            {status === "done" && (
              <span className="flex items-center gap-1 rounded-full bg-emerald-600 px-2.5 py-1 text-[11px] font-semibold text-white shadow">
                <Check className="h-3 w-3" aria-hidden="true" /> {t("catalog.completed")}
              </span>
            )}
          </span>
        </div>
      </div>

      {/* Course types: always one line, right above the title, primary type first. */}
      <div className="mt-1 flex min-w-0 items-center gap-3 overflow-hidden whitespace-nowrap text-[11px] font-semibold text-stone-500">
        {meta.types.slice(0, 2).map((ty) => (
          <span key={ty} className="flex flex-none items-center gap-1.5">
            <span className="h-[7px] w-[7px] rounded-full" style={{ background: TYPE_COLOR[ty] }} aria-hidden="true" />
            {t(`catalog.type.${ty}` as Key)}
          </span>
        ))}
        {meta.types.length > 2 && (
          <span
            className="catalog-soft flex-none rounded-full px-1.5 py-0.5 text-[10px]"
            title={meta.types.slice(2).map((ty) => t(`catalog.type.${ty}` as Key)).join(", ")}
          >
            +{meta.types.length - 2}
          </span>
        )}
          <span className="catalog-art-badge ml-auto flex-none">
        {/* One access badge only. Moved off the illustration (UI audit: it covered part of the art).
                Whole-course access: just "Free" / "Premium". Partly free: how many topics are open. */}
            {mode === "free" ? (
              <span className="rounded-full bg-emerald-50 px-2.5 py-1 text-[11px] font-semibold text-emerald-700">{t("catalog.free")}</span>
            ) : mode === "partial" && progress ? (
              <span className="flex items-center gap-1 rounded-full bg-emerald-50 px-2.5 py-1 text-[11px] font-semibold text-emerald-700">
                <LockOpen className="h-3 w-3" aria-hidden="true" />
                {t("catalog.freeOf", { n: progress.access.freePositions.length, total: progress.access.total })}
              </span>
            ) : mode === "premium" ? (
              <span className="flex items-center gap-1 rounded-full bg-amber-50 px-2.5 py-1 text-[11px] font-semibold text-amber-700">
                {hasPremium ? <Crown className="h-3 w-3" aria-hidden="true" /> : <Lock className="h-3 w-3" aria-hidden="true" />}
                {t("catalog.premium")}
              </span>
            ) : null}
          </span>
      </div>

      <h3
        className="line-clamp-2 text-[17px] font-extrabold leading-[1.3] text-stone-900 group-hover:text-brand-700"
        style={{ viewTransitionName: courseTransitionName(course.key) }}
      >
        {text.title}
      </h3>
      <p className="line-clamp-2 text-[13px] leading-[1.5] text-stone-500">{text.tagline}</p>
      <div className="mt-1 flex h-[22px] flex-wrap gap-1.5 overflow-hidden">
        {text.skills.slice(0, 4).map((s) => (
          <span key={s} className="whitespace-nowrap rounded-lg border border-stone-200 px-2 py-0.5 text-[11px] text-stone-500">
            {s}
          </span>
        ))}
      </div>

      <div className="mt-auto space-y-2 pt-2">
        {status === "next" ? (
          // Not started: an empty bar says nothing, so tell the learner how to start (and that it is free when it is).
          <p className="text-[12.5px] font-bold text-brand-600">
            {mode === "free"
              ? t("catalog.startFree")
              : mode === "partial"
                ? t("catalog.freeTopics", { list: freeList })
                : hasPremium
                  ? t("catalog.start")
                  : t("catalog.needPremium")}
          </p>
        ) : (
          <div className="catalog-soft h-1.5 overflow-hidden rounded-full" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
            <div className="h-full rounded-full bg-brand-gradient transition-[width] duration-700" style={{ width: `${inView ? pct : 0}%` }} />
          </div>
        )}
        <div className="flex items-center justify-between text-xs text-stone-500">
          <span>
            {progress
              ? `${progress.units} ${t(progress.theory ? "courses.lessons" : "courses.topics")} · ${
                  progress.theory ? `${progress.quizzes} ${t("catalog.quizzes")}` : `${progress.total} ${t("courses.problems")}`
                }`
              : "–"}
            {status !== "next" && ` · ${status === "done" ? t("catalog.completed") : `${pct}%`}`}
          </span>
          {/* Enrollment counts are hidden on purpose (decision 2026-12-02). */}
          <ArrowRight className="h-4 w-4 text-brand-600 transition group-hover:translate-x-1" aria-hidden="true" />
        </div>
      </div>
    </Link>
  );
}

/** Placeholder with the card's exact shape while the catalog loads (no layout jump when data arrives). */
export function CourseCardSkeleton() {
  return (
    <div className="flex h-full min-h-[320px] flex-col gap-2 rounded-[22px] border border-stone-200 bg-white p-5" aria-hidden="true">
      <div className="catalog-soft -mx-5 -mt-5 h-[118px] animate-pulse rounded-t-[21px]" />
      <div className="catalog-soft h-5 w-4/5 animate-pulse rounded-md" />
      <div className="catalog-soft h-4 w-full animate-pulse rounded-md" />
      <div className="catalog-soft h-4 w-2/3 animate-pulse rounded-md" />
      <div className="mt-auto space-y-2">
        <div className="catalog-soft h-1.5 animate-pulse rounded-full" />
        <div className="catalog-soft h-3 w-1/2 animate-pulse rounded-md" />
      </div>
    </div>
  );
}
