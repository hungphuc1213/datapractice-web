// apps/web/src/components/lessons/LessonToc.tsx
// "In this lesson": links to the sections, the current one highlighted. Sticky column from 1024px, folded box below that.
"use client";

import { useEffect, useMemo, useState } from "react";
import { ChevronDown, Clock, List } from "lucide-react";
import clsx from "clsx";
import { headingId } from "@/lib/headingId";
import { useI18n } from "@/lib/i18n";

const noFences = (md: string) => md.replace(/```[\s\S]*?```/g, "");
const plain = (s: string) => s.replace(/[`*_]/g, "").trim();

/** Reading time at 200 words a minute, plus 12 seconds for each picture or table. */
export function readingMinutes(md: string): number {
  const words = md.split(/\s+/).length;
  const visuals = (md.match(/^!\[|^\|\s*:?-/gm) ?? []).length;
  return Math.max(1, Math.round(words / 200 + visuals * 0.2));
}

export function LessonToc({ md, quiz }: { md: string; quiz: boolean }) {
  const { t } = useI18n();
  const items = useMemo(() => {
    const list = [...noFences(md).matchAll(/^##\s+(.+)$/gm)].map((m) => ({ id: headingId(plain(m[1])), label: plain(m[1]) }));
    return quiz ? [...list, { id: "lesson-quiz", label: t("lesson.quizzes") }] : list;
  }, [md, quiz, t]);
  const [active, setActive] = useState<string | null>(null);

  useEffect(() => {
    const read = () => {
      let now: string | null = null;
      for (const it of items) {
        const el = document.getElementById(it.id);
        if (el && el.getBoundingClientRect().top < 140) now = it.id;
      }
      setActive(now ?? items[0]?.id ?? null);
    };
    read();
    window.addEventListener("scroll", read, { passive: true });
    return () => window.removeEventListener("scroll", read);
  }, [items]);

  if (items.length < 3) return null;
  const links = (
    <ol className="space-y-0.5 border-l border-stone-200">
      {items.map((it) => (
        <li key={it.id}>
          <a
            href={`#${it.id}`}
            aria-current={active === it.id ? "location" : undefined}
            className={clsx(
              "-ml-px block border-l-2 py-1.5 pl-3 pr-1 text-[13px] leading-snug transition",
              active === it.id ? "border-brand-500 font-semibold text-brand-700" : "border-transparent text-stone-500 hover:text-stone-900",
            )}
          >
            {it.label}
          </a>
        </li>
      ))}
    </ol>
  );
  return (
    <>
      <details className="group rounded-2xl border border-stone-200 bg-white px-4 py-3 shadow-sm lg:hidden">
        <summary className="flex cursor-pointer list-none items-center gap-2 text-sm font-semibold text-stone-800 [&::-webkit-details-marker]:hidden">
          <List className="h-4 w-4 text-brand-600" /> {t("lesson.toc")}
          <ChevronDown className="ml-auto h-4 w-4 text-stone-400 transition group-open:rotate-180" />
        </summary>
        <div className="mt-3">{links}</div>
      </details>
      <nav aria-label={t("lesson.toc")} className="hidden max-h-[calc(100vh-7rem)] overflow-y-auto lg:sticky lg:top-20 lg:block">
        <p className="mb-2.5 flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-stone-500">
          <List className="h-3.5 w-3.5" /> {t("lesson.toc")}
        </p>
        {links}
      </nav>
    </>
  );
}

export function ReadingTime({ md }: { md: string }) {
  const { t } = useI18n();
  return (
    <span className="inline-flex items-center gap-1.5">
      <Clock className="h-3.5 w-3.5" /> {t("lesson.minutes", { n: readingMinutes(md) })}
    </span>
  );
}
