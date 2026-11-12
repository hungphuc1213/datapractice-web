// apps/web/src/components/workspace/ProblemWorkspace.tsx
// Two resizable panes: statement / tabs on the left, editor + output on the right.
"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Panel, PanelGroup, PanelResizeHandle } from "react-resizable-panels";
import { ChevronDown, ChevronUp, CircleHelp, History, Lightbulb, MessagesSquare, RotateCcw } from "lucide-react";
import clsx from "clsx";
import type { ImperativePanelHandle } from "react-resizable-panels";
import { api, ApiError, waitForSubmission } from "@/lib/api/client";
import type { ProblemDetail, SubmissionMode, VisibleData } from "@/lib/api/models";
import { DIALECT_LABEL, TYPE_LABEL } from "@/lib/format";
import { loadDraft, saveDraft } from "@/lib/storage";
import { DifficultyBadge, StatusIcon } from "../Badges";
import { CodeEditor } from "../editor/CodeEditor";
import { Spinner } from "../ui/States";
import { DiscussionTab, SolutionTab } from "./OtherTabs";
import { OutputPanel, type RunState } from "./OutputPanel";
import { QuestionTab } from "./QuestionTab";
import { SubmissionsTab } from "./SubmissionsTab";
import { WorkspaceBar } from "./WorkspaceBar";

type Tab = "question" | "solution" | "discussion" | "submissions";
const TABS: { id: Tab; label: string; icon: typeof CircleHelp }[] = [
  { id: "question", label: "Question", icon: CircleHelp },
  { id: "solution", label: "Solution", icon: Lightbulb },
  { id: "discussion", label: "Discussion", icon: MessagesSquare },
  { id: "submissions", label: "Submissions", icon: History },
];

export function ProblemWorkspace({ initial }: { initial: ProblemDetail }) {
  const [problem, setProblem] = useState(initial);
  const [tab, setTab] = useState<Tab>("question");
  const [data, setData] = useState<VisibleData | null>(null);
  const [dataError, setDataError] = useState<string | null>(null);
  const draftKey = `draft:${initial.slug}`;
  const [code, setCode] = useState(initial.starter);
  const [run, setRun] = useState<RunState | null>(null);
  const [historyKey, setHistoryKey] = useState(0);
  const [outputOpen, setOutputOpen] = useState(true);
  const outputRef = useRef<ImperativePanelHandle>(null);
  const busy = run !== null && run.error === null && run.result === null;

  useEffect(() => {
    setCode(loadDraft(draftKey) ?? initial.starter);
  }, [draftKey, initial.starter]);

  useEffect(() => {
    api
      .visibleData(initial.slug)
      .then(setData)
      .catch((e: Error) => setDataError(e.message));
  }, [initial.slug]);

  function changeCode(value: string) {
    setCode(value);
    saveDraft(draftKey, value);
  }

  const execute = useCallback(
    async (mode: SubmissionMode) => {
      if (busy || !code.trim()) return;
      outputRef.current?.expand();
      setRun({ mode, status: "sending", result: null, error: null });
      try {
        const accepted = await api.submit(problem.slug, code, mode);
        setRun({ mode, status: accepted.status, result: null, error: null });
        const done = await waitForSubmission(accepted.id, accepted.poll_after_ms, (s) =>
          setRun((r) => (r && !r.result ? { ...r, status: s.status } : r)),
        );
        setRun({ mode, status: done.status, result: done, error: null });
        setHistoryKey((k) => k + 1);
        if (mode === "submit" && done.verdict && done.verdict !== "SE") {
          setProblem((p) => ({
            ...p,
            status: done.verdict === "AC" || p.status === "solved" ? "solved" : "attempted",
            best_score: Math.max(p.best_score ?? 0, done.score ?? 0),
          }));
        }
      } catch (e) {
        const message = e instanceof ApiError ? e.message : "Something went wrong. Please try again.";
        setRun({ mode, status: "failed", result: null, error: message });
      }
    },
    [busy, code, problem.slug],
  );

  async function toggleBookmark() {
    const next = !problem.bookmarked;
    setProblem((p) => ({ ...p, bookmarked: next }));
    await api.bookmark(problem.slug, next).catch(() => setProblem((p) => ({ ...p, bookmarked: !next })));
  }

  function resetCode() {
    if (code !== problem.starter && !window.confirm("Replace your code with the starter code?")) return;
    changeCode(problem.starter);
  }

  const language = problem.type === "python" ? "python" : "sql";

  return (
    <div className="flex h-screen flex-col bg-white">
      <WorkspaceBar problem={problem} onToggleBookmark={toggleBookmark} />

      <PanelGroup direction="horizontal" autoSaveId="workspace-h" className="flex-1">
        {/* Left: statement + tabs */}
        <Panel defaultSize={48} minSize={28}>
          <div className="flex h-full flex-col">
            <div className="shrink-0 px-6 pt-5">
              <div className="flex items-start gap-2">
                <h1 className="text-[22px] font-bold leading-tight tracking-tight text-slate-900">{problem.title}</h1>
                <span className="mt-1.5">
                  <StatusIcon status={problem.status} />
                </span>
              </div>
              <p className="mt-0.5 text-[15px] text-slate-500">
                {problem.topic.title} · {TYPE_LABEL[problem.type]} Practice Question
              </p>
              <nav className="mt-4 flex gap-1 border-b border-slate-200">
                {TABS.map(({ id, label, icon: Icon }) => (
                  <button
                    key={id}
                    onClick={() => setTab(id)}
                    className={clsx(
                      "-mb-px flex items-center gap-1.5 rounded-t-lg border px-3 py-2 text-sm",
                      tab === id
                        ? "border-slate-200 border-b-white bg-white font-medium text-slate-900"
                        : "border-transparent text-slate-500 hover:text-slate-800",
                    )}
                  >
                    <Icon className="h-4 w-4" /> {label}
                  </button>
                ))}
              </nav>
            </div>
            <div className="scroll-thin flex-1 overflow-y-auto px-6 pt-5">
              {tab === "question" && <QuestionTab problem={problem} data={data} dataError={dataError} />}
              {tab === "solution" && <SolutionTab status={problem.status} />}
              {tab === "discussion" && <DiscussionTab />}
              {tab === "submissions" && (
                <SubmissionsTab
                  slug={problem.slug}
                  refreshKey={historyKey}
                  onLoadCode={(c) => {
                    changeCode(c);
                    setTab("question");
                  }}
                />
              )}
            </div>
          </div>
        </Panel>

        <PanelResizeHandle className="group relative w-2 bg-slate-50 transition hover:bg-slate-200">
          <span className="absolute left-1/2 top-1/2 h-8 w-0.5 -translate-x-1/2 -translate-y-1/2 rounded bg-slate-300" />
        </PanelResizeHandle>

        {/* Right: meta + editor + output */}
        <Panel defaultSize={52} minSize={30}>
          <div className="flex h-full flex-col gap-3 px-4 py-4">
            <div className="flex shrink-0 gap-8 text-xs text-slate-500">
              <div>
                <div>Topic</div>
                <div className="mt-0.5 text-sm font-semibold text-slate-800">{problem.topic.title}</div>
              </div>
              <div>
                <div>Difficulty</div>
                <div className="mt-0.5 text-sm">
                  <DifficultyBadge difficulty={problem.difficulty} plain />
                </div>
              </div>
              {problem.best_score !== null && (
                <div>
                  <div>Best score</div>
                  <div className="mt-0.5 text-sm font-semibold text-slate-800">{Math.round(problem.best_score)}/100</div>
                </div>
              )}
            </div>

            <div className="flex min-h-0 flex-1 flex-col overflow-hidden rounded-xl border border-slate-200">
              <PanelGroup direction="vertical" autoSaveId="workspace-v">
                <Panel defaultSize={62} minSize={20}>
                  <div className="flex h-full flex-col">
                    <div className="flex shrink-0 items-center gap-4 border-b border-slate-200 px-4 py-2 text-sm">
                      <span className="font-semibold">Input</span>
                      <span className="text-slate-600">{DIALECT_LABEL[problem.type]}</span>
                      <button
                        onClick={resetCode}
                        className="ml-auto flex items-center gap-1 text-xs text-slate-500 hover:text-slate-900"
                        title="Reset to starter code"
                      >
                        <RotateCcw className="h-3.5 w-3.5" /> Reset
                      </button>
                    </div>
                    <div className="min-h-0 flex-1">
                      <CodeEditor
                        value={code}
                        onChange={changeCode}
                        language={language}
                        onRun={() => execute("run")}
                        onSubmit={() => execute("submit")}
                      />
                    </div>
                  </div>
                </Panel>
                <PanelResizeHandle className="h-1.5 border-y border-slate-200 bg-slate-50 hover:bg-slate-200" />
                <Panel
                  ref={outputRef}
                  defaultSize={38}
                  minSize={12}
                  collapsible
                  collapsedSize={6}
                  onCollapse={() => setOutputOpen(false)}
                  onExpand={() => setOutputOpen(true)}
                >
                  <div className="flex h-full flex-col">
                    <button
                      onClick={() => (outputOpen ? outputRef.current?.collapse() : outputRef.current?.expand())}
                      className="flex shrink-0 items-center justify-between px-4 py-2 text-sm font-semibold"
                    >
                      Output
                      {outputOpen ? <ChevronDown className="h-4 w-4" /> : <ChevronUp className="h-4 w-4" />}
                    </button>
                    {outputOpen && (
                      <div className="scroll-thin min-h-0 flex-1 overflow-auto px-4 pb-3">
                        <OutputPanel state={run} expected={data?.expected ?? null} />
                      </div>
                    )}
                  </div>
                </Panel>
              </PanelGroup>

              <div className="flex shrink-0 items-center justify-end gap-3 border-t border-slate-200 px-4 py-2.5">
                <button
                  onClick={() => execute("run")}
                  disabled={busy}
                  className="flex items-center gap-2 rounded-lg border border-brand-600 px-4 py-1.5 text-sm font-semibold text-brand-600 hover:bg-brand-50 disabled:opacity-50"
                >
                  {busy && run?.mode === "run" && <Spinner />} Run Code
                </button>
                <button
                  onClick={() => execute("submit")}
                  disabled={busy}
                  className="flex items-center gap-2 rounded-lg bg-brand-600 px-4 py-1.5 text-sm font-semibold text-white hover:bg-brand-700 disabled:opacity-50"
                >
                  {busy && run?.mode === "submit" && <Spinner />} Submit
                </button>
              </div>
            </div>
          </div>
        </Panel>
      </PanelGroup>
    </div>
  );
}
