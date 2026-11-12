// apps/web/src/components/workspace/WorkspaceBar.tsx
"use client";

import Link from "next/link";
import { ArrowLeft, Bookmark, ChevronLeft, ChevronRight } from "lucide-react";
import clsx from "clsx";
import type { ProblemDetail } from "@/lib/api/models";
import { Logo } from "../Logo";
import { UserMenu } from "../UserMenu";
import { Timer } from "./Timer";

interface Props {
  problem: ProblemDetail;
  onToggleBookmark: () => void;
}

export function WorkspaceBar({ problem, onToggleBookmark }: Props) {
  const topic = problem.topic.slug;
  const nav = (slug: string | null, children: React.ReactNode, title: string) =>
    slug ? (
      <Link href={`/problems/${topic}/${slug}`} className="px-2.5 py-1.5 hover:bg-slate-50" title={title}>
        {children}
      </Link>
    ) : (
      <span className="cursor-not-allowed px-2.5 py-1.5 text-slate-300" title={title}>
        {children}
      </span>
    );

  return (
    <header className="flex h-14 shrink-0 items-center justify-between border-b border-slate-200 bg-white px-5">
      <div className="flex items-center gap-4">
        <Logo />
        <div className="flex items-center rounded-lg border border-slate-200 text-sm font-semibold">
          <Link href={`/problems/${topic}`} className="flex items-center gap-1.5 px-3 py-1.5 hover:bg-slate-50">
            <ArrowLeft className="h-4 w-4" /> All questions
          </Link>
          <span className="flex border-l border-slate-200">{nav(problem.prev_slug, <ChevronLeft className="h-4 w-4" />, "Previous problem")}</span>
          <span className="flex border-l border-slate-200">{nav(problem.next_slug, <ChevronRight className="h-4 w-4" />, "Next problem")}</span>
        </div>
        <Timer resetKey={problem.slug} />
      </div>
      <div className="flex items-center gap-3">
        <button
          onClick={onToggleBookmark}
          className="flex items-center gap-1.5 rounded-lg px-2.5 py-1.5 text-sm font-medium text-slate-700 hover:bg-slate-100"
          title={problem.bookmarked ? "Remove bookmark" : "Bookmark"}
        >
          <Bookmark className={clsx("h-4 w-4", problem.bookmarked && "fill-amber-400 text-amber-400")} />
          {problem.bookmarked ? "Saved" : "Save"}
        </button>
        <UserMenu />
      </div>
    </header>
  );
}
