// apps/web/src/components/Badges.tsx
"use client";

import clsx from "clsx";
import { CheckCircle2, CircleDashed, CircleDot } from "lucide-react";
import type { Difficulty, ProblemStatus, Verdict } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";

export function DifficultyBadge({ difficulty, plain = false }: { difficulty: Difficulty; plain?: boolean }) {
  const { t } = useI18n();
  const label = t(`diff.${difficulty}` as Key);
  const color = { easy: "text-emerald-600", medium: "text-amber-600", hard: "text-rose-600" }[difficulty];
  if (plain) return <span className={clsx("font-medium", color)}>{label}</span>;
  const bg = { easy: "bg-emerald-50", medium: "bg-amber-50", hard: "bg-rose-50" }[difficulty];
  return (
    <span className={clsx("rounded-full px-2 py-0.5 text-xs font-medium", color, bg)}>
      {label}
    </span>
  );
}

export function VerdictBadge({ verdict, short = false }: { verdict: Verdict; short?: boolean }) {
  const { t } = useI18n();
  const label = t(`verdict.${verdict}` as Key);
  const ok = verdict === "AC";
  return (
    <span
      className={clsx(
        "inline-flex items-center rounded px-1.5 py-0.5 text-xs font-semibold",
        ok ? "bg-emerald-50 text-emerald-700" : verdict === "SE" ? "bg-stone-100 text-stone-600" : "bg-rose-50 text-rose-700",
      )}
      title={label}
    >
      {short ? verdict : label}
    </span>
  );
}

export function StatusIcon({ status }: { status: ProblemStatus }) {
  const { t } = useI18n();
  const label = t(`status.${status}` as Key);
  if (status === "solved") return <CheckCircle2 className="h-4 w-4 text-emerald-500" aria-label={label} />;
  if (status === "attempted") return <CircleDot className="h-4 w-4 text-amber-500" aria-label={label} />;
  return <CircleDashed className="h-4 w-4 text-stone-300" aria-label={label} />;
}
