// apps/web/src/components/workspace/TheoryLink.tsx
// "Stuck? Review the theory": opens the topic's lesson in a new tab, so the learner's code stays where it is.
"use client";

import { BookOpen, ExternalLink } from "lucide-react";
import type { ProblemDetail } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";

export const lessonHref = (problem: ProblemDetail) => `/lessons/${problem.topic.slug}`;

export function TheoryLink({ problem }: { problem: ProblemDetail }) {
  const { t } = useI18n();
  return (
    <section className="flex flex-col gap-3 rounded-2xl border border-brand-200 bg-brand-50/60 p-4 sm:flex-row sm:items-center">
      <span className="grid h-10 w-10 flex-none place-items-center rounded-xl bg-brand-gradient text-white shadow-sm" aria-hidden="true">
        <BookOpen className="h-5 w-5" />
      </span>
      <div className="min-w-0 flex-1">
        <p className="text-sm font-bold text-stone-900">{t("ws.stuckTitle")}</p>
        <p className="text-[13px] text-stone-600">
          {t("ws.stuckBody")} <span className="font-semibold text-stone-800">{problem.topic.title}</span>
        </p>
      </div>
      <a
        href={lessonHref(problem)}
        target="_blank"
        rel="noopener"
        className="inline-flex flex-none items-center justify-center gap-2 rounded-xl bg-brand-gradient px-4 py-2.5 text-sm font-bold text-white shadow-sm transition hover:brightness-110 focus-visible:outline-none focus-visible:ring-4 focus-visible:ring-brand-200"
        title={t("ws.theoryNewTab")}
      >
        {t("ws.theory")}
        <ExternalLink className="h-4 w-4" aria-hidden="true" />
      </a>
    </section>
  );
}
