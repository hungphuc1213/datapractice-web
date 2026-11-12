// apps/web/src/components/Badges.tsx
import clsx from "clsx";
import { CheckCircle2, CircleDashed, CircleDot } from "lucide-react";
import type { Difficulty, ProblemStatus, Verdict } from "@/lib/api/models";
import { DIFFICULTY_LABEL, VERDICT_LABEL } from "@/lib/format";

export function DifficultyBadge({ difficulty, plain = false }: { difficulty: Difficulty; plain?: boolean }) {
  const color = { easy: "text-emerald-600", medium: "text-amber-600", hard: "text-rose-600" }[difficulty];
  if (plain) return <span className={clsx("font-medium", color)}>{DIFFICULTY_LABEL[difficulty]}</span>;
  const bg = { easy: "bg-emerald-50", medium: "bg-amber-50", hard: "bg-rose-50" }[difficulty];
  return (
    <span className={clsx("rounded-full px-2 py-0.5 text-xs font-medium", color, bg)}>
      {DIFFICULTY_LABEL[difficulty]}
    </span>
  );
}

export function VerdictBadge({ verdict, short = false }: { verdict: Verdict; short?: boolean }) {
  const ok = verdict === "AC";
  return (
    <span
      className={clsx(
        "inline-flex items-center rounded px-1.5 py-0.5 text-xs font-semibold",
        ok ? "bg-emerald-50 text-emerald-700" : verdict === "SE" ? "bg-slate-100 text-slate-600" : "bg-rose-50 text-rose-700",
      )}
      title={VERDICT_LABEL[verdict]}
    >
      {short ? verdict : VERDICT_LABEL[verdict]}
    </span>
  );
}

export function StatusIcon({ status }: { status: ProblemStatus }) {
  if (status === "solved") return <CheckCircle2 className="h-4 w-4 text-emerald-500" aria-label="Solved" />;
  if (status === "attempted") return <CircleDot className="h-4 w-4 text-amber-500" aria-label="Attempted" />;
  return <CircleDashed className="h-4 w-4 text-slate-300" aria-label="To do" />;
}
