// apps/web/src/components/workspace/OutputPanel.tsx
"use client";

import { Terminal } from "lucide-react";
import type { Submission, SubmissionMode, SubmissionStatus, TableData } from "@/lib/api/models";
import { SubmissionResult } from "../SubmissionResult";
import { ErrorBox, Spinner } from "../ui/States";

export interface RunState {
  mode: SubmissionMode;
  status: SubmissionStatus | "sending";
  result: Submission | null;
  error: string | null;
}

export function OutputPanel({ state, expected }: { state: RunState | null; expected: TableData | null }) {
  if (!state) {
    return (
      <div className="flex h-full flex-col items-center justify-center gap-2 text-center text-sm text-slate-500">
        <Terminal className="h-6 w-6 text-slate-300" />
        <p>
          Press <b>Run Code</b> to see your output on the sample data.
        </p>
        <p className="text-xs text-slate-400">Ctrl + Enter to run · Ctrl + Shift + Enter to submit</p>
      </div>
    );
  }
  if (state.error) return <ErrorBox message={state.error} />;
  if (!state.result || state.status === "sending" || state.status === "queued" || state.status === "running") {
    const label =
      state.status === "running" ? (state.mode === "submit" ? "Grading all tests…" : "Running…") : "Waiting in queue…";
    return (
      <div className="flex items-center gap-2 text-sm text-slate-600">
        <Spinner /> {state.status === "sending" ? "Sending…" : label}
      </div>
    );
  }
  return <SubmissionResult sub={state.result} expected={expected} />;
}
