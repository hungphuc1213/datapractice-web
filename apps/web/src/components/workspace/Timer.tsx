// apps/web/src/components/workspace/Timer.tsx
"use client";

import { CheckCircle2, Timer as TimerIcon } from "lucide-react";
import clsx from "clsx";
import { formatClock } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import type { SolveTimer } from "@/lib/useProblemTimer";

/**
 * Display-only solve timer (no pause / reset: the time counts in the rankings).
 * State lives in useProblemTimer (ProblemWorkspace).
 */
export function Timer({ timer, solved }: { timer: SolveTimer; solved: boolean }) {
  const { t } = useI18n();
  const clock = formatClock(Math.floor(timer.ms / 1000));
  const noTime = solved && !timer.frozen; // solved before the timer existed
  const title = timer.frozen
    ? t("timer.frozen", { time: clock })
    : !timer.tracked
      ? t("timer.guest")
      : timer.running
        ? t("timer.running")
        : t("timer.paused");

  return (
    <div
      className={clsx(
        "flex items-center gap-1.5 rounded-full px-3 py-1 text-[13px] font-semibold tabular-nums ring-1",
        timer.frozen ? "bg-emerald-500/25 text-white ring-emerald-300/50" : "bg-white/15 text-white ring-white/20",
      )}
      title={title}
    >
      {timer.frozen || noTime ? (
        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-200" />
      ) : (
        <TimerIcon className={clsx("h-3.5 w-3.5", timer.running ? "animate-pulse text-white" : "text-white/50")} />
      )}
      {noTime ? t("ws.solved") : clock}
    </div>
  );
}
