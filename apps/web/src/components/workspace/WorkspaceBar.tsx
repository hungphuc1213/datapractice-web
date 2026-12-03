// apps/web/src/components/workspace/WorkspaceBar.tsx
"use client";

import Link from "next/link";
import { BookOpen, Bookmark, ChevronLeft, ChevronRight, LayoutList } from "lucide-react";
import clsx from "clsx";
import type { ProblemDetail } from "@/lib/api/models";
import { topicHref } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { Logo } from "../Logo";
import { HeaderActions } from "../header/HeaderActions";
import type { SolveTimer } from "@/lib/useProblemTimer";
import { lessonHref } from "./TheoryLink";
import { Timer } from "./Timer";

interface Props {
  problem: ProblemDetail;
  timer: SolveTimer;
  onToggleBookmark: () => void;
}

export function WorkspaceBar({ problem, timer, onToggleBookmark }: Props) {
  const { t } = useI18n();
  const topic = problem.topic.slug;
  const nav = (slug: string | null, children: React.ReactNode, title: string) =>
    slug ? (
      <Link href={`/problems/${topic}/${slug}`} className="nav-link grid h-7 w-7 place-items-center !px-0 after:!left-1.5 after:!right-1.5" title={title}>
        {children}
      </Link>
    ) : (
      <span className="grid h-7 w-7 cursor-not-allowed place-items-center text-white/35" title={title}>
        {children}
      </span>
    );

  return (
    <header className="relative z-10 flex h-14 shrink-0 items-center justify-between bg-brand-gradient px-4 text-white shadow-md shadow-brand-900/20">
      <div className="flex items-center gap-5">
        <Logo dark />
        <span className="h-5 w-px bg-white/25" />
        <div className="flex items-center gap-1 text-sm font-medium">
          <Link href={topicHref(problem.topic.course, topic)} className="nav-link flex items-center gap-1.5 px-3 py-1">
            <LayoutList className="h-4 w-4" /> {t("ws.problemList")}
          </Link>
          <a href={lessonHref(problem)} target="_blank" rel="noopener" className="nav-link flex items-center gap-1.5 px-3 py-1" title={t("ws.theoryNewTab")}>
            <BookOpen className="h-4 w-4" /> <span className="hidden lg:inline">{t("ws.theory")}</span>
          </a>
          {nav(problem.prev_slug, <ChevronLeft className="h-4 w-4" />, t("ws.prev"))}
          {nav(problem.next_slug, <ChevronRight className="h-4 w-4" />, t("ws.next"))}
        </div>
      </div>

      <div className="absolute left-1/2 -translate-x-1/2">
        <Timer timer={timer} solved={problem.status === "solved"} />
      </div>

      <div className="flex items-center gap-2">
        <button
          onClick={onToggleBookmark}
          data-active={problem.bookmarked}
          className="nav-link flex items-center gap-1.5 px-3 py-1.5 text-sm font-medium"
          title={problem.bookmarked ? t("ws.unbookmark") : t("ws.bookmark")}
        >
          <Bookmark className={clsx("h-4 w-4", problem.bookmarked && "fill-white")} />
          <span className="hidden xl:inline">{problem.bookmarked ? t("ws.saved") : t("ws.save")}</span>
        </button>
        <HeaderActions inlineSearch={false} />
      </div>
    </header>
  );
}
