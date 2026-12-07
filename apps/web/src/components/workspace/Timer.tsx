// apps/web/src/components/workspace/Timer.tsx
"use client";

import { useEffect, useState } from "react";
import { CheckCircle2, Eye, Timer as TimerIcon } from "lucide-react";
import clsx from "clsx";
import { formatClock } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import type { SolveTimer } from "@/lib/useProblemTimer";

const HIDDEN_KEY = "lydata.timer.hidden";

/**
 * Display-only solve timer (no pause / reset: the time counts in the rankings).
 * State lives in useProblemTimer (ProblemWorkspace).
 * UI review 2026-12-07: guests see no timer (their time is not saved or ranked), and a signed-in learner can
 * hide the clock by clicking it; the time keeps counting, only the display is hidden (remembered per browser).
 */
export function Timer({ timer, solved }: { timer: SolveTimer; solved: boolean }) {
  const { t } = useI18n();
  const [hidden, setHidden] = useState(false);
  useEffect(() => {
    try {
      setHidden(window.localStorage.getItem(HIDDEN_KEY) === "1");
    } catch {
      /* storage unavailable */
    }
  }, []);
  const toggle = () =>
    setHidden((h) => {
      try {
        window.localStorage.setItem(HIDDEN_KEY, h ? "0" : "1");
      } catch {
        /* storage unavailable */
      }
      return !h;
    });

  if (!timer.tracked) return null;

  const clock = formatClock(Math.floor(timer.ms / 1000));
  const noTime = solved && !timer.frozen; // solved before the timer existed
  const status = timer.frozen ? t("timer.frozen", { time: clock }) : timer.running ? t("timer.running") : t("timer.paused");
  const canHide = !timer.frozen && !noTime;

  if (hidden && canHide) {
    return (
      <button
        type="button"
        onClick={toggle}
        className="flex items-center gap-1.5 rounded-full bg-white/10 px-2.5 py-1 text-[12px] font-semibold text-white/80 ring-1 ring-white/15 hover:bg-white/20"
        title={t("timer.show")}
        aria-label={t("timer.show")}
      >
        <Eye className="h-3.5 w-3.5" />
        <TimerIcon className={clsx("h-3.5 w-3.5", timer.running && "animate-pulse")} />
      </button>
    );
  }

  return (
    <button
      type="button"
      onClick={canHide ? toggle : undefined}
      className={clsx(
        "flex items-center gap-1.5 rounded-full px-3 py-1 text-[13px] font-semibold tabular-nums ring-1",
        timer.frozen ? "bg-emerald-500/25 text-white ring-emerald-300/50" : "bg-white/15 text-white ring-white/20",
        canHide ? "cursor-pointer hover:bg-white/25" : "cursor-default",
      )}
      title={canHide ? `${status} · ${t("timer.hide")}` : status}
    >
      {timer.frozen || noTime ? (
        <CheckCircle2 className="h-3.5 w-3.5 text-emerald-200" />
      ) : (
        <TimerIcon className={clsx("h-3.5 w-3.5", timer.running ? "animate-pulse text-white" : "text-white/50")} />
      )}
      {noTime ? t("ws.solved") : clock}
    </button>
  );
}
