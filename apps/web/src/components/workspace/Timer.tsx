// apps/web/src/components/workspace/Timer.tsx
"use client";

import { useEffect, useState } from "react";
import { Clock, Pause, Play, RotateCcw } from "lucide-react";
import { formatClock } from "@/lib/format";

/** Practice stopwatch (client only, starts when the problem opens). */
export function Timer({ resetKey }: { resetKey: string }) {
  const [seconds, setSeconds] = useState(0);
  const [running, setRunning] = useState(true);

  useEffect(() => {
    setSeconds(0);
    setRunning(true);
  }, [resetKey]);

  useEffect(() => {
    if (!running) return;
    const t = setInterval(() => setSeconds((s) => s + 1), 1000);
    return () => clearInterval(t);
  }, [running]);

  return (
    <div className="flex items-center rounded-lg border border-slate-200">
      <span className="flex items-center gap-1.5 px-3 py-1.5 text-sm font-semibold tabular-nums">
        <Clock className="h-4 w-4" /> {formatClock(seconds)}
      </span>
      <button
        onClick={() => setRunning((r) => !r)}
        className="border-l border-slate-200 px-2.5 py-1.5 hover:bg-slate-50"
        title={running ? "Pause" : "Resume"}
      >
        {running ? <Pause className="h-4 w-4" /> : <Play className="h-4 w-4" />}
      </button>
      <button
        onClick={() => {
          setSeconds(0);
          setRunning(false);
        }}
        className="border-l border-slate-200 px-2.5 py-1.5 hover:bg-slate-50"
        title="Reset"
      >
        <RotateCcw className="h-4 w-4" />
      </button>
    </div>
  );
}
