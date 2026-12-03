// apps/web/src/components/workspace/OutputPanel.tsx
// Bottom panel of the workspace: "Result" tab (what Run / Submit returned) and "Test cases" tab beside it
// (what each visible test checks, then pass / fail per test after a Submit).
"use client";

import { CheckCircle2, ChevronDown, ChevronUp, ListChecks, Terminal, XCircle } from "lucide-react";
import clsx from "clsx";
import type { ProblemType, Submission, SubmissionMode, SubmissionStatus, TestCaseInfo } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";
import { SubmissionResult, TestCaseList, type PublicTests } from "../SubmissionResult";
import { ErrorBox, Spinner } from "../ui/States";

export interface RunState {
  mode: SubmissionMode;
  status: SubmissionStatus | "sending";
  result: Submission | null;
  error: string | null;
}

export type OutputView = "result" | "tests";

const finished = (s: RunState | null): s is RunState & { result: Submission } =>
  !!s && !s.error && !!s.result && s.status !== "sending" && s.status !== "queued" && s.status !== "running";

/** Tab bar + collapse toggle at the top of the panel. */
export function OutputTabs({
  view,
  onView,
  state,
  testCases,
  open,
  onToggle,
}: {
  view: OutputView;
  onView: (v: OutputView) => void;
  state: RunState | null;
  testCases: TestCaseInfo[];
  open: boolean;
  onToggle: () => void;
}) {
  const { t } = useI18n();
  const visibleCases = testCases.filter((c) => !c.hidden).length;
  const graded = finished(state) && state.result.mode === "submit" ? state.result.tests.filter((x) => !x.hidden) : null;
  const passed = graded?.filter((x) => x.verdict === "AC").length ?? 0;
  const busy = !!state && !state.error && !finished(state);

  const tab = (v: OutputView, icon: React.ReactNode, label: string, badge?: React.ReactNode) => (
    <button
      role="tab"
      aria-selected={view === v}
      onClick={() => {
        onView(v);
        if (!open) onToggle();
      }}
      className={clsx(
        "relative flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-[13px] font-semibold transition",
        view === v && open ? "bg-white text-stone-900 shadow-sm ring-1 ring-stone-200" : "text-stone-500 hover:text-stone-800",
      )}
    >
      {icon}
      {label}
      {badge}
    </button>
  );

  return (
    <div className="flex shrink-0 items-center gap-1 border-b border-stone-100 bg-stone-50/80 px-2 py-1.5">
      <div role="tablist" className="flex items-center gap-1">
        {tab(
          "result",
          busy ? <Spinner /> : <Terminal className="h-3.5 w-3.5" />,
          t("out.tabResult"),
          finished(state) && state.result.mode === "submit" ? (
            state.result.verdict === "AC" ? (
              <CheckCircle2 className="h-3.5 w-3.5 text-emerald-600" />
            ) : (
              <XCircle className="h-3.5 w-3.5 text-rose-600" />
            )
          ) : null,
        )}
        {tab(
          "tests",
          <ListChecks className="h-3.5 w-3.5" />,
          t("out.tabTests"),
          graded ? (
            <span
              className={clsx(
                "rounded-full px-1.5 py-px text-[10.5px] font-bold tabular-nums",
                passed === graded.length ? "bg-emerald-100 text-emerald-700" : "bg-rose-100 text-rose-700",
              )}
            >
              {passed}/{graded.length}
            </span>
          ) : visibleCases > 0 ? (
            <span className="rounded-full bg-stone-200/80 px-1.5 py-px text-[10.5px] font-bold tabular-nums text-stone-600">{visibleCases}</span>
          ) : null,
        )}
      </div>
      <button
        onClick={onToggle}
        className="ml-auto grid h-7 w-7 place-items-center rounded-lg text-stone-400 hover:bg-white hover:text-stone-700"
        aria-label={t("ws.output")}
        aria-expanded={open}
      >
        {open ? <ChevronDown className="h-4 w-4" /> : <ChevronUp className="h-4 w-4" />}
      </button>
    </div>
  );
}

export function OutputPanel({
  view,
  onView,
  state,
  publicTests,
  problemType,
  pyfunc = false,
  testCases = [],
  onInsight,
  next,
}: {
  view: OutputView;
  onView: (v: OutputView) => void;
  state: RunState | null;
  publicTests: PublicTests | null;
  problemType: ProblemType;
  pyfunc?: boolean;
  testCases?: TestCaseInfo[];
  onInsight?: () => void;
  next?: { href: string; label: string } | null;
}) {
  const { t } = useI18n();

  if (view === "tests") {
    if (finished(state) && state.result.mode === "submit") {
      return <SubmissionResult sub={state.result} publicTests={publicTests} problemType={problemType} pyfunc={pyfunc} section="tests" />;
    }
    return testCases.some((c) => !c.hidden) ? (
      <TestCaseList cases={testCases} />
    ) : (
      <p className="pt-6 text-center text-sm text-stone-400">{t("out.noTests")}</p>
    );
  }

  if (!state) {
    return (
      <div className="flex h-full min-h-[120px] flex-col items-center justify-center gap-2 text-center text-sm text-stone-500">
        <span className="grid h-10 w-10 place-items-center rounded-xl bg-stone-100 text-stone-400">
          <Terminal className="h-5 w-5" />
        </span>
        <p>
          <b>{t("ws.run")}</b> {t("out.idleRun")}
          <br />
          <b>{t("ws.submit")}</b> {t("out.idleSubmit")}
        </p>
        <p className="text-xs text-stone-400">{t("out.shortcuts")}</p>
      </div>
    );
  }
  if (state.error) return <ErrorBox message={state.error} />;
  if (!finished(state)) {
    const label =
      state.status === "running" ? (state.mode === "submit" ? t("out.grading") : t("out.running")) : t("out.queue");
    return (
      <div className="flex items-center gap-2 text-sm text-stone-600">
        <Spinner /> {state.status === "sending" ? t("out.sending") : label}
      </div>
    );
  }
  return (
    <SubmissionResult
      sub={state.result}
      publicTests={publicTests}
      problemType={problemType}
      pyfunc={pyfunc}
      onInsight={onInsight}
      section="summary"
      next={next}
      onShowTests={() => onView("tests")}
    />
  );
}
