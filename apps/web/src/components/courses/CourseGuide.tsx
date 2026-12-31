// apps/web/src/components/courses/CourseGuide.tsx
// "How this course works": goal and four steps, above the topics of courses whose exercises are not self-explanatory
// (owner request 2026-12-24). Open for new learners, folded once they have started.
"use client";

import { ChevronDown, Compass } from "lucide-react";
import Link from "next/link";
import type { CourseKey } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";
import { COURSE, COURSE_META, courseHref } from "@/lib/courses";

export function CourseGuide({ courseKey, started }: { courseKey: CourseKey; started: boolean }) {
  const { t } = useI18n();
  const kind = courseKey === "ai" ? "ai" : courseKey === "pbi" || courseKey === "pbii" ? courseKey : COURSE_META[courseKey]?.category === "domain" ? "domain" : null;
  if (!kind) return null;
  const k = (s: string) => t(`guide.${kind}.${s}` as Parameters<typeof t>[0]);
  return (
    <details open={!started} className="group mb-3 rounded-2xl border border-brand-200 bg-white shadow-sm">
      <summary className="flex cursor-pointer list-none items-center gap-2.5 px-5 py-3.5 text-sm font-semibold text-stone-900 [&::-webkit-details-marker]:hidden">
        <Compass className="h-4 w-4 text-brand-600" /> {t("guide.title")}
        <ChevronDown className="ml-auto h-4 w-4 text-stone-400 transition group-open:rotate-180" />
      </summary>
      <div className="border-t border-stone-100 px-5 pb-5 pt-4">
        <p className="text-sm leading-relaxed text-stone-700">{k("goal")}</p>
        <ol className="mt-4 grid gap-3 sm:grid-cols-2">
          {[1, 2, 3, 4].map((n) => (
            <li key={n} className="flex gap-3 rounded-xl bg-stone-50 p-3.5">
              <span className="grid h-6 w-6 shrink-0 place-items-center rounded-lg bg-brand-100 text-xs font-bold text-brand-700">{n}</span>
              <span>
                <span className="block text-[13.5px] font-semibold text-stone-900">{k(`${n}.title`)}</span>
                <span className="mt-0.5 block text-[13px] leading-snug text-stone-600">{k(`${n}.text`)}</span>
              </span>
            </li>
          ))}
        </ol>
        {kind === "ai" && (
          <p className="mt-4 text-[13.5px] leading-relaxed text-stone-700">
            <b className="text-stone-900">{t("guide.ai.need.title")}</b> {t("guide.ai.need.text")}{" "}
            <Link href={courseHref(COURSE.sql)} className="font-semibold text-brand-700 hover:underline">
              {t("guide.ai.need.link")}
            </Link>
          </p>
        )}
        <p className="mt-3 text-xs text-stone-500">{k("note")}</p>
      </div>
    </details>
  );
}
