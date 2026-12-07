// apps/web/src/components/store/CoursePlans.tsx
// Pricing section "What's included": every course with its access, filter "Free (whole course) / Partly free /
// Premium only" (audit: the old All / Free / Premium tabs counted partly free courses twice), topic descriptions
// that expand on click instead of being cut with "…". Replaces components/store/CourseAccess.tsx on /pricing.
// `collapsible` (UI review 2026-12-07): only the heading + a "show details" button until the learner opens it.
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { BookOpen, ChevronDown, Crown, Lock, Unlock } from "lucide-react";
import clsx from "clsx";
import { CourseArt } from "@/components/courses/CourseArt";
import { type CourseAccessMode, courseAccess, formatPositions } from "@/lib/access";
import { api } from "@/lib/api/client";
import type { TopicListItem } from "@/lib/api/models";
import { AVAILABLE_COURSES, COMING_SOON, THEORY_ONLY, courseHref, courseText } from "@/lib/courses";
import { useI18n, type Key } from "@/lib/i18n";

type Tab = "all" | CourseAccessMode;

export function CoursePlans({ topics: given, collapsible = false }: { topics?: TopicListItem[] | null; collapsible?: boolean }) {
  const { t } = useI18n();
  const [tab, setTab] = useState<Tab>("all");
  const [expanded, setExpanded] = useState(!collapsible);
  const [own, setOwn] = useState<TopicListItem[]>([]);
  const [openRows, setOpenRows] = useState<Set<string>>(new Set());
  useEffect(() => {
    if (given) return;
    api.topics().then(setOwn).catch(() => setOwn([]));
  }, [given]);
  const topics = given ?? own;

  const courses = useMemo(
    () =>
      AVAILABLE_COURSES.map((course) => {
        const items = topics.filter((tp) => tp.course === course.key);
        return { course, items, info: courseAccess(items) };
      }).filter((c) => c.items.length > 0),
    [topics],
  );
  const counts: Record<Tab, number> = {
    all: courses.length + COMING_SOON.length,
    free: courses.filter((c) => c.info.mode === "free").length,
    partial: courses.filter((c) => c.info.mode === "partial").length,
    premium: courses.filter((c) => c.info.mode === "premium").length + COMING_SOON.length,
  };
  const tabs: { id: Tab; label: Key }[] = [
    { id: "all", label: "store.access.all" },
    { id: "free", label: "plans.tab.free" },
    { id: "partial", label: "plans.tab.partial" },
    { id: "premium", label: "plans.tab.premium" },
  ];
  const toggleRow = (slug: string) =>
    setOpenRows((s) => {
      const n = new Set(s);
      if (n.has(slug)) n.delete(slug);
      else n.add(slug);
      return n;
    });

  return (
    <section className="mt-14">
      <div className="mb-4 flex flex-wrap items-end justify-between gap-3">
        <div>
          <h2 className="text-xl font-extrabold tracking-tight text-stone-900">{t("store.access.title")}</h2>
          <p className="mt-1 text-sm text-stone-500">{t("store.access.subtitle")}</p>
        </div>
        {collapsible && (
          <button
            onClick={() => setExpanded((v) => !v)}
            aria-expanded={expanded}
            className="inline-flex items-center gap-1.5 rounded-xl border border-stone-300 bg-white px-4 py-2 text-sm font-semibold text-stone-700 hover:border-brand-300 hover:text-brand-700"
          >
            {t(expanded ? "plans.includedHide" : "plans.includedShow")}
            <ChevronDown className={clsx("h-4 w-4 transition-transform", expanded && "rotate-180")} aria-hidden="true" />
          </button>
        )}
        {expanded && (
        <div className="flex max-w-full flex-wrap gap-1 rounded-xl bg-stone-100 p-1">
          {tabs.map((x) => (
            <button
              key={x.id}
              onClick={() => setTab(x.id)}
              className={clsx(
                "flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-sm font-medium transition",
                tab === x.id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500 hover:text-stone-800",
              )}
            >
              {t(x.label)}
              <span className="rounded-full bg-stone-200 px-1.5 text-[10px] text-stone-600">{counts[x.id]}</span>
            </button>
          ))}
        </div>
        )}
      </div>

      {expanded && (
      <div className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
        {courses
          .filter((c) => tab === "all" || c.info.mode === tab)
          .map(({ course, items, info }, ci) => {
            const text = courseText(t, course);
            const rows = info.mode === "partial" ? items : [];
            return (
              <div key={course.key} className={clsx(ci > 0 && "border-t border-stone-100")}>
                <Link
                  href={courseHref(course)}
                  className={clsx("flex items-center gap-3 bg-stone-50 px-5 py-3 hover:bg-stone-100", rows.length > 0 && "border-b border-stone-100")}
                >
                  <span className="h-9 w-16 flex-none overflow-hidden rounded-lg">
                    <CourseArt courseKey={course.key} className="h-full w-full" />
                  </span>
                  <span className="min-w-0 flex-1">
                    <span className="block font-bold text-stone-900">{text.title}</span>
                    <span className="block text-xs text-stone-500">
                      {info.mode === "partial"
                        ? t("catalog.freeTopics", { list: formatPositions(info.freePositions) })
                        : `${info.total} ${t(THEORY_ONLY.has(course.key) ? "courses.lessons" : "courses.topics").toLowerCase()} · ${text.tagline}`}
                    </span>
                  </span>
                  {info.mode === "partial" ? (
                    <span className="flex flex-none items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-700">
                      <Unlock className="h-3 w-3" /> {t("catalog.freeOf", { n: info.freePositions.length, total: info.total })}
                    </span>
                  ) : info.mode === "free" ? (
                    <span className="flex flex-none items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-700">
                      <Unlock className="h-3 w-3" /> {t("catalog.freeWhole")}
                    </span>
                  ) : (
                    <span className="flex flex-none items-center gap-1 rounded-full bg-amber-100 px-2.5 py-0.5 text-[11px] font-bold text-amber-700">
                      <Crown className="h-3 w-3" /> {t("plans.tab.premium")}
                    </span>
                  )}
                </Link>
                {rows.length > 0 && (
                  <ul className="divide-y divide-stone-100">
                    {rows.map((tp, i) => {
                      const open = openRows.has(tp.slug);
                      return (
                        <li key={tp.slug} className="flex items-start gap-3 px-5 py-3 text-sm sm:pl-24">
                          {tp.access === "free" ? (
                            <Unlock className="mt-0.5 h-4 w-4 flex-none text-emerald-500" />
                          ) : (
                            <Lock className="mt-0.5 h-4 w-4 flex-none text-amber-500" />
                          )}
                          <button onClick={() => toggleRow(tp.slug)} className="min-w-0 flex-1 text-left" aria-expanded={open}>
                            <span className="flex items-center gap-1 font-medium text-stone-800">
                              {i + 1}. {tp.title}
                              <ChevronDown className={clsx("h-3.5 w-3.5 flex-none text-stone-400 transition-transform", open && "rotate-180")} />
                            </span>
                            <span className={clsx("block text-xs text-stone-500", !open && "line-clamp-1")}>{tp.description}</span>
                          </button>
                          <span className="hidden flex-none text-xs text-stone-400 sm:block">
                            {THEORY_ONLY.has(course.key) || tp.problem_count === 0
                              ? `${tp.quiz_count} ${t("lesson.quizzes").toLowerCase()}`
                              : `${tp.problem_count} ${t("store.access.problems")}`}
                          </span>
                          <span
                            className={clsx(
                              "flex-none rounded-full px-2.5 py-0.5 text-[11px] font-bold",
                              tp.access === "free" ? "bg-emerald-100 text-emerald-700" : "bg-amber-100 text-amber-700",
                            )}
                          >
                            {tp.access === "free" ? t("store.access.free") : "Premium"}
                          </span>
                        </li>
                      );
                    })}
                  </ul>
                )}
              </div>
            );
          })}
        {(tab === "all" || tab === "premium") &&
          COMING_SOON.map((c) => (
            <div key={c.slug} className="flex items-center gap-3 border-t border-stone-100 px-5 py-3">
              <span className="grid h-8 w-8 place-items-center rounded-lg bg-stone-200 text-stone-500">
                <BookOpen className="h-4 w-4" />
              </span>
              <span className="min-w-0 flex-1">
                <span className="block font-bold text-stone-700">{courseText(t, c).title}</span>
                <span className="block text-xs text-stone-500">{t("store.access.soonCourse")}</span>
              </span>
              <span className="flex items-center gap-1 rounded-full bg-amber-100 px-2.5 py-0.5 text-[11px] font-bold text-amber-700">
                <Crown className="h-3 w-3" /> Premium
              </span>
            </div>
          ))}
      </div>
      )}
    </section>
  );
}
