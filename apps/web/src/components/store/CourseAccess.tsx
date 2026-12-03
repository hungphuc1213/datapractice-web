// apps/web/src/components/store/CourseAccess.tsx
// Store section: which courses are Free, Premium or partly free (then which topics are open). Tabs All / Free / Premium.
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { BookOpen, Crown, Lock, Unlock } from "lucide-react";
import { CourseArt } from "@/components/courses/CourseArt";
import { type CourseAccessMode, courseAccess, formatPositions } from "@/lib/access";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { Access, TopicListItem } from "@/lib/api/models";
import { AVAILABLE_COURSES, COMING_SOON, THEORY_ONLY, courseHref, courseText } from "@/lib/courses";
import { useI18n, type Key } from "@/lib/i18n";

type Tab = "all" | Access;

function AccessBadge({ access }: { access: Access }) {
  const { t } = useI18n();
  return access === "free" ? (
    <span className="flex items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-700">
      <Unlock className="h-3 w-3" /> {t("store.access.free")}
    </span>
  ) : (
    <span className="flex items-center gap-1 rounded-full bg-amber-100 px-2.5 py-0.5 text-[11px] font-bold text-amber-700">
      <Crown className="h-3 w-3" /> {t("store.access.premium")}
    </span>
  );
}

export function CourseAccess() {
  const { t } = useI18n();
  const [tab, setTab] = useState<Tab>("all");
  const [topics, setTopics] = useState<TopicListItem[]>([]);
  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]));
  }, []);

  // One entry per course: whole-course Free / Premium, or "partial" with the topics that are free.
  const courses = useMemo(
    () =>
      AVAILABLE_COURSES.map((course) => {
        const items = topics.filter((tp) => tp.course === course.key);
        return { course, items, info: courseAccess(items) };
      }).filter((c) => c.items.length > 0),
    [topics],
  );
  const inTab = (mode: CourseAccessMode, x: Tab) => x === "all" || mode === x || mode === "partial";
  const counts = useMemo(
    () => ({
      all: courses.length + COMING_SOON.length,
      free: courses.filter((c) => inTab(c.info.mode, "free")).length,
      premium: courses.filter((c) => inTab(c.info.mode, "premium")).length + COMING_SOON.length,
    }),
    [courses],
  );
  const tabs: { id: Tab; label: Key }[] = [
    { id: "all", label: "store.access.all" },
    { id: "free", label: "store.access.free" },
    { id: "premium", label: "store.access.premium" },
  ];

  return (
    <section className="mt-12">
      <div className="mb-4 flex flex-wrap items-end justify-between gap-3">
        <div>
          <h2 className="text-xl font-extrabold tracking-tight text-stone-900">{t("store.access.title")}</h2>
          <p className="mt-1 text-sm text-stone-500">{t("store.access.subtitle")}</p>
        </div>
        <div className="inline-flex rounded-xl bg-stone-100 p-1">
          {tabs.map((x) => (
            <button
              key={x.id}
              onClick={() => setTab(x.id)}
              className={clsx(
                "flex items-center gap-1.5 rounded-lg px-4 py-1.5 text-sm font-medium transition",
                tab === x.id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500 hover:text-stone-800",
              )}
            >
              {t(x.label)}
              <span className="rounded-full bg-stone-200 px-1.5 text-[10px] text-stone-600">{counts[x.id]}</span>
            </button>
          ))}
        </div>
      </div>

      <div className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
        {courses
          .filter((c) => inTab(c.info.mode, tab))
          .map(({ course, items, info }, ci) => {
            const text = courseText(t, course);
            // Topic rows only for partly free courses (which topics are open); whole-course access is one badge.
            const rows = info.mode === "partial" ? items.filter((tp) => tab === "all" || tp.access === tab) : [];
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
                    <span className="block truncate text-xs text-stone-500">
                      {info.mode === "partial"
                        ? t("catalog.freeTopics", { list: formatPositions(info.freePositions) })
                        : `${info.total} ${t(THEORY_ONLY.has(course.key) ? "courses.lessons" : "courses.topics").toLowerCase()} · ${text.tagline}`}
                    </span>
                  </span>
                  {info.mode === "partial" ? (
                    <span className="flex items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-700">
                      <Unlock className="h-3 w-3" /> {t("catalog.freeOf", { n: info.freePositions.length, total: info.total })}
                    </span>
                  ) : info.mode === "free" ? (
                    <span className="flex items-center gap-1 rounded-full bg-emerald-100 px-2.5 py-0.5 text-[11px] font-bold text-emerald-700">
                      <Unlock className="h-3 w-3" /> {t("catalog.freeWhole")}
                    </span>
                  ) : (
                    <AccessBadge access="premium" />
                  )}
                </Link>
                {rows.length > 0 && (
                  <ul className="divide-y divide-stone-100">
                    {rows.map((tp) => (
                      <li key={tp.slug}>
                        <Link href={courseHref(course, tp.slug)} className="flex items-center gap-3 px-5 py-3 pl-24 text-sm hover:bg-stone-50">
                          {tp.access === "free" ? <Unlock className="h-4 w-4 text-emerald-500" /> : <Lock className="h-4 w-4 text-amber-500" />}
                          <span className="min-w-0 flex-1">
                            <span className="block font-medium text-stone-800">
                              {items.indexOf(tp) + 1}. {tp.title}
                            </span>
                            <span className="block truncate text-xs text-stone-500">{tp.description}</span>
                          </span>
                          <span className="hidden text-xs text-stone-400 sm:block">
                            {THEORY_ONLY.has(course.key) || tp.problem_count === 0
                              ? `${tp.quiz_count} ${t("lesson.quizzes").toLowerCase()}`
                              : `${tp.problem_count} ${t("store.access.problems")}`}
                          </span>
                          <AccessBadge access={tp.access} />
                        </Link>
                      </li>
                    ))}
                  </ul>
                )}
              </div>
            );
          })}
        {tab !== "free" &&
          COMING_SOON.map((c) => (
            <div key={c.slug} className="flex items-center gap-3 border-t border-stone-100 px-5 py-3">
              <span className="grid h-8 w-8 place-items-center rounded-lg bg-stone-200 text-stone-500">
                <BookOpen className="h-4 w-4" />
              </span>
              <span className="min-w-0 flex-1">
                <span className="block font-bold text-stone-700">{courseText(t, c).title}</span>
                <span className="block text-xs text-stone-500">{t("store.access.soonCourse")}</span>
              </span>
              <AccessBadge access="premium" />
            </div>
          ))}
      </div>
    </section>
  );
}
