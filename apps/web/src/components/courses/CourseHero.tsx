// apps/web/src/components/courses/CourseHero.tsx
// Hero at the top of a course hub (CourseHub, FoundationsHub): same visual language as the /courses catalog cards.
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ArrowRight, Check, ChevronRight, Link2, UserPlus } from "lucide-react";
import { useGate } from "@/components/AccessGate";
import { useEnrollments } from "@/lib/useEnrollments";
import { useUser } from "@/lib/useUser";
import type { CourseKey, TopicListItem } from "@/lib/api/models";
import { COURSE, COURSE_META, TYPE_COLOR, courseText } from "@/lib/courses";
import { useI18n, type Key } from "@/lib/i18n";
import { courseAccess, formatPositions } from "@/lib/access";
import { useCountUp } from "@/lib/motion";
import { CourseArt } from "./CourseArt";
import { courseTransitionName } from "@/lib/viewTransition";
import { usePageTitle } from "@/lib/usePageTitle";

export type HeroCta = { label: string; sub?: string; href?: string; onClick?: () => void };

function Fact({ value, label }: { value: number | null; label: string }) {
  const shown = useCountUp(value);
  return (
    <div className="min-w-0">
      <div className="text-2xl font-extrabold tabular-nums">{shown ?? "–"}</div>
      <div className="text-xs text-white/65">{label}</div>
    </div>
  );
}

export function CourseHero({
  courseKey,
  topics,
  theory,
  cta,
}: {
  courseKey: CourseKey;
  topics: TopicListItem[] | null;
  theory: boolean;
  cta: HeroCta | null;
}) {
  const { t } = useI18n();
  const text = courseText(t, COURSE[courseKey]);
  const meta = COURSE_META[courseKey];
  usePageTitle(text.title);
  // The server renders the signed-out hero. The session can be known before this Suspense boundary hydrates, so wait
  // for the first effect: otherwise React reports a mismatch and builds the whole page again.
  const [mounted, setMounted] = useState(false);
  useEffect(() => setMounted(true), []);
  const session = useUser();
  const user = mounted ? session : null;
  const openGate = useGate();
  const enrollments = useEnrollments();
  const enrolled = enrollments.isEnrolled(courseKey);
  const [busy, setBusy] = useState(false);
  const [copied, setCopied] = useState(false);

  // Opening the course already enrolls a signed-in learner (EnrollToast); the button covers the guest case
  // and the moment before that request returns. There is no "leave": the next visit would enroll again.
  async function enroll() {
    if (!user) return openGate("login", window.location.pathname);
    if (enrolled) return;
    setBusy(true);
    try {
      await enrollments.setEnrolled(courseKey, true);
    } finally {
      setBusy(false);
    }
  }

  async function share() {
    const url = window.location.origin + window.location.pathname; // course link without filters / anchors
    try {
      await navigator.clipboard.writeText(url);
    } catch {
      // Older browsers / insecure context: fall back to a hidden textarea.
      const ta = document.createElement("textarea");
      ta.value = url;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    setCopied(true);
    window.setTimeout(() => setCopied(false), 2200);
  }
  const list = topics ?? [];
  const access = topics && topics.length ? courseAccess(topics) : null;
  const units = topics ? list.length : null;
  const problems = topics ? list.reduce((n, tp) => n + tp.problem_count, 0) : null;
  const quizzes = topics ? list.reduce((n, tp) => n + tp.quiz_count, 0) : null;
  const done = theory ? list.filter((tp) => tp.lesson_learned).length : list.reduce((n, tp) => n + tp.solved_count, 0);
  const total = theory ? list.length : (problems ?? 0);
  const pct = total ? Math.round((100 * done) / total) : 0;

  const ctaClass = "catalog-cta group inline-flex items-center gap-3 rounded-xl px-5 py-3 text-left text-sm font-bold";
  const ctaBody = cta && (
    <>
      <span>
        {cta.label}
        {cta.sub && <span className="block max-w-[260px] truncate text-xs font-medium opacity-60">{cta.sub}</span>}
      </span>
      <ArrowRight className="h-4 w-4 flex-none transition group-hover:translate-x-1" aria-hidden="true" />
    </>
  );

  return (
    <section className="catalog-hero catalog-rise relative mb-6 overflow-hidden rounded-[26px] p-6 text-white sm:p-8">
      <nav className="flex items-center gap-1 text-xs font-bold uppercase tracking-[0.2em] text-white/60">
        <Link href="/" className="hover:text-white">
          {t("hub.courses")}
        </Link>
        <ChevronRight className="h-3.5 w-3.5" aria-hidden="true" />
        <span className="text-white/85">{text.short}</span>
      </nav>

      <div className="mt-5 flex flex-col gap-6 lg:flex-row lg:items-end lg:justify-between">
        <div className="min-w-0 max-w-2xl">
          <div className="flex items-center gap-3">
            <span className="h-14 w-[104px] flex-none overflow-hidden rounded-2xl ring-1 ring-white/25">
              <CourseArt courseKey={courseKey} className="h-full w-full" />
            </span>
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1.5 text-xs font-semibold text-white/75">
              {access && (
                <span
                  className={`rounded-full px-2.5 py-0.5 text-[11px] font-bold ${access.mode === "premium" || (access.mode === "partial" && user?.has_premium) ? "bg-amber-300 text-amber-950" : "bg-emerald-300 text-emerald-950"}`}
                >
                  {access.mode === "free"
                    ? t("catalog.freeWhole")
                    : access.mode === "premium" || user?.has_premium // Premium: every topic is open
                      ? t("catalog.premium")
                      : t("catalog.freeTopics", { list: formatPositions(access.freePositions) })}
                </span>
              )}
              {meta.types.map((ty) => (
                <span key={ty} className="flex items-center gap-1.5">
                  <span className="h-[7px] w-[7px] rounded-full" style={{ background: TYPE_COLOR[ty] }} aria-hidden="true" />
                  {t(`catalog.type.${ty}` as Key)}
                </span>
              ))}
            </div>
          </div>
          <h1 className="mt-4 text-3xl font-extrabold tracking-tight sm:text-4xl" style={{ viewTransitionName: courseTransitionName(courseKey) }}>
            {text.title}
          </h1>
          <p className="mt-2 text-[15px] leading-relaxed text-white/75">{text.tagline}</p>
          {text.skills.length > 0 && (
            <div className="mt-4 hidden flex-wrap gap-1.5 sm:flex">
              {text.skills.slice(0, 6).map((s) => (
                <span key={s} className="rounded-lg bg-white/10 px-2 py-0.5 text-[11.5px] text-white/80 ring-1 ring-white/15">
                  {s}
                </span>
              ))}
            </div>
          )}
        </div>

        <div className="flex flex-none flex-col gap-5 lg:items-end">
          <div className="flex gap-5 sm:gap-8">
            <Fact value={units} label={t(theory ? "courses.lessons" : "courses.topics")} />
            {theory ? <Fact value={quizzes} label={t("catalog.quizzes")} /> : <Fact value={problems} label={t("courses.problems")} />}
            {/* Progress means nothing to a guest (always 0 %): only signed-in learners see it. */}
            {user && <Fact value={topics ? pct : null} label={`% ${t("catalog.completed").toLowerCase()}`} />}
          </div>
          {user && (
            <div className="h-1.5 w-full overflow-hidden rounded-full bg-white/15 lg:w-64" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
              <div className="h-full rounded-full bg-white transition-[width] duration-700" style={{ width: `${pct}%` }} />
            </div>
          )}
          <div className="flex flex-wrap items-center gap-2 lg:justify-end">
            <button
              onClick={enroll}
              disabled={busy || enrolled}
              aria-pressed={enrolled}
              className={
                enrolled
                  ? "inline-flex items-center gap-1.5 rounded-xl bg-emerald-400/20 px-3.5 py-2 text-sm font-bold text-emerald-100 ring-1 ring-emerald-300/50 cursor-default"
                  : "inline-flex items-center gap-1.5 rounded-xl bg-white/15 px-3.5 py-2 text-sm font-bold text-white ring-1 ring-white/30 transition hover:bg-white/25 disabled:opacity-60"
              }
            >
              {enrolled ? <Check className="h-4 w-4" aria-hidden="true" /> : <UserPlus className="h-4 w-4" aria-hidden="true" />}
              {enrolled ? t("enroll.enrolled") : t("enroll.enroll")}
            </button>
            <button
              onClick={share}
              className="inline-flex items-center gap-1.5 rounded-xl bg-white/15 px-3.5 py-2 text-sm font-bold text-white ring-1 ring-white/30 transition hover:bg-white/25"
              aria-live="polite"
            >
              {copied ? <Check className="h-4 w-4" aria-hidden="true" /> : <Link2 className="h-4 w-4" aria-hidden="true" />}
              {copied ? t("enroll.copied") : t("enroll.share")}
            </button>
          </div>
          {cta &&
            (cta.href ? (
              <Link href={cta.href} className={ctaClass}>
                {ctaBody}
              </Link>
            ) : (
              <button onClick={cta.onClick} className={ctaClass}>
                {ctaBody}
              </button>
            ))}
        </div>
      </div>
    </section>
  );
}
