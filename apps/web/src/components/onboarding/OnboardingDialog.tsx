// apps/web/src/components/onboarding/OnboardingDialog.tsx
// First-run onboarding (UI review 2026-12-07): goal → level → suggested first course. Shown once to a signed-in
// learner who has not started any course yet. The choice is kept in localStorage per user (no DB column), so
// /courses can suggest that course in its hero; it does not change access or ranking.
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ArrowLeft, ArrowRight, Briefcase, GraduationCap, Sparkles, Target, X } from "lucide-react";
import clsx from "clsx";
import type { CourseKey } from "@/lib/api/models";
import { COURSE, courseHref, courseText } from "@/lib/courses";
import { useI18n, type Key } from "@/lib/i18n";

export type Goal = "job" | "upskill" | "interview";
export type Level = "new" | "excel" | "code";
export interface OnboardingChoice {
  goal: Goal | null;
  level: Level | null;
  course: CourseKey | null; // null = skipped
}

const storageKey = (userId: string | number) => `lydata.onboarding.${userId}`;

export function readOnboarding(userId: string | number): OnboardingChoice | null {
  try {
    const raw = window.localStorage.getItem(storageKey(userId));
    return raw ? (JSON.parse(raw) as OnboardingChoice) : null;
  } catch {
    return null;
  }
}

function saveOnboarding(userId: string | number, choice: OnboardingChoice): void {
  try {
    window.localStorage.setItem(storageKey(userId), JSON.stringify(choice));
  } catch {
    /* storage unavailable: the dialog may show again next visit */
  }
}

export function clearOnboarding(userId: string | number): void {
  try {
    window.localStorage.removeItem(storageKey(userId));
  } catch {
    /* ignore */
  }
}

/** Beginners start with the free foundations, Excel users with SQL, coders with Python (SQL for interview prep). */
export function suggestCourse(goal: Goal, level: Level): CourseKey {
  if (level === "new") return "foundations";
  if (level === "excel") return "sql";
  return goal === "interview" ? "sql" : "python";
}

const WHY: Partial<Record<CourseKey, Key>> = { foundations: "onb.why.foundations", sql: "onb.why.sql", python: "onb.why.python" };

const GOALS: { id: Goal; icon: typeof Target; label: Key }[] = [
  { id: "job", icon: Briefcase, label: "onb.goal.job" },
  { id: "upskill", icon: Sparkles, label: "onb.goal.upskill" },
  { id: "interview", icon: Target, label: "onb.goal.interview" },
];
const LEVELS: { id: Level; label: Key }[] = [
  { id: "new", label: "onb.level.new" },
  { id: "excel", label: "onb.level.excel" },
  { id: "code", label: "onb.level.code" },
];

export function OnboardingDialog({ userId, onDone }: { userId: string | number; onDone: (choice: OnboardingChoice) => void }) {
  const { t } = useI18n();
  const [step, setStep] = useState<1 | 2 | 3>(1);
  const [goal, setGoal] = useState<Goal | null>(null);
  const [level, setLevel] = useState<Level | null>(null);
  const course = goal && level ? suggestCourse(goal, level) : null;

  const finish = (choice: OnboardingChoice) => {
    saveOnboarding(userId, choice);
    onDone(choice);
  };
  const skip = () => finish({ goal, level, course: null });

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && skip();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
    // eslint-disable-next-line react-hooks/exhaustive-deps -- skip only reads the latest choice
  }, [goal, level]);

  const option = (on: boolean) =>
    clsx(
      "flex w-full items-center gap-3 rounded-2xl border px-4 py-3.5 text-left text-sm font-semibold transition",
      on ? "border-brand-500 bg-brand-50 text-brand-900 ring-2 ring-brand-200" : "border-stone-200 bg-white text-stone-800 hover:border-brand-300",
    );

  return (
    <div className="fixed inset-0 z-50 grid place-items-center bg-stone-900/50 p-4 backdrop-blur-sm" role="dialog" aria-modal="true" aria-labelledby="onb-title">
      <div className="relative w-full max-w-lg overflow-hidden rounded-3xl bg-white shadow-2xl">
        <div className="bg-brand-gradient-diag px-6 pb-5 pt-6 text-white">
          <button onClick={skip} className="absolute right-4 top-4 grid h-8 w-8 place-items-center rounded-full bg-white/15 hover:bg-white/25" aria-label={t("onb.skip")}>
            <X className="h-4 w-4" />
          </button>
          <p className="text-xs font-bold uppercase tracking-[0.18em] text-white/80">{t("onb.eyebrow")}</p>
          <h2 id="onb-title" className="mt-2 text-xl font-extrabold">
            {t(step === 1 ? "onb.goalTitle" : step === 2 ? "onb.levelTitle" : "onb.resultTitle")}
          </h2>
          <div className="mt-4 flex items-center gap-2">
            {[1, 2, 3].map((n) => (
              <span key={n} className={clsx("h-1.5 flex-1 rounded-full", n <= step ? "bg-white" : "bg-white/25")} />
            ))}
            <span className="ml-2 text-xs font-semibold text-white/80">{t("onb.step", { n: step })}</span>
          </div>
        </div>

        <div className="space-y-2.5 p-6">
          {step === 1 &&
            GOALS.map((g) => (
              <button
                key={g.id}
                className={option(goal === g.id)}
                onClick={() => {
                  setGoal(g.id);
                  setStep(2);
                }}
              >
                <span className="grid h-9 w-9 flex-none place-items-center rounded-xl bg-brand-50 text-brand-700">
                  <g.icon className="h-4 w-4" aria-hidden="true" />
                </span>
                {t(g.label)}
              </button>
            ))}

          {step === 2 &&
            LEVELS.map((l) => (
              <button
                key={l.id}
                className={option(level === l.id)}
                onClick={() => {
                  setLevel(l.id);
                  setStep(3);
                }}
              >
                <span className="grid h-9 w-9 flex-none place-items-center rounded-xl bg-brand-50 text-brand-700">
                  <GraduationCap className="h-4 w-4" aria-hidden="true" />
                </span>
                {t(l.label)}
              </button>
            ))}

          {step === 3 && course && (
            <div className="rounded-2xl border border-brand-200 bg-brand-50/60 p-5">
              <p className="text-lg font-extrabold text-stone-900">{courseText(t, COURSE[course]).title}</p>
              <p className="mt-1.5 text-sm leading-relaxed text-stone-600">{WHY[course] ? t(WHY[course]!) : courseText(t, COURSE[course]).tagline}</p>
            </div>
          )}
        </div>

        <div className="flex items-center justify-between gap-3 border-t border-stone-100 px-6 py-4">
          {step > 1 ? (
            <button onClick={() => setStep((s) => (s === 3 ? 2 : 1))} className="inline-flex items-center gap-1.5 text-sm font-semibold text-stone-500 hover:text-stone-800">
              <ArrowLeft className="h-4 w-4" /> {t("onb.back")}
            </button>
          ) : (
            <button onClick={skip} className="text-sm font-semibold text-stone-500 hover:text-stone-800">
              {t("onb.skip")}
            </button>
          )}
          {step === 3 && course && (
            <div className="flex items-center gap-2">
              <button onClick={() => finish({ goal, level, course })} className="rounded-xl px-4 py-2.5 text-sm font-semibold text-stone-600 hover:bg-stone-100">
                {t("onb.later")}
              </button>
              <Link
                href={courseHref(COURSE[course])}
                onClick={() => finish({ goal, level, course })}
                className="inline-flex items-center gap-2 rounded-xl bg-brand-gradient px-5 py-2.5 text-sm font-bold text-white shadow-sm hover:brightness-110"
              >
                {t("onb.start")} <ArrowRight className="h-4 w-4" />
              </Link>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
