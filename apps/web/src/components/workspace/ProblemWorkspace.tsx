// apps/web/src/components/workspace/ProblemWorkspace.tsx
// Two resizable panes: statement / tabs on the left, editor + output on the right (>= 1024px).
// Below 1024px (audit B2): one column with Statement / Code / Result tabs and a sticky Run / Submit bar.
// Audit B1: the editor starts from the draft / accepted code synchronously (never overwritten later), Run / Submit
// stay locked until the editor is ready. Audit B4: Reset asks in an in-app dialog. Guests can read free problems;
// Run / Submit, the tutor and the personal tabs ask them to sign in (the draft is kept in the browser).
"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { Panel, PanelGroup, PanelResizeHandle } from "react-resizable-panels";
import {
  Bot,
  ChevronDown,
  ChevronUp,
  CircleHelp,
  History,
  Lightbulb,
  MessagesSquare,
  NotebookPen,
  Sparkles,
  Play,
  RotateCcw,
  Send,
} from "lucide-react";
import clsx from "clsx";
import type { ImperativePanelHandle } from "react-resizable-panels";
import { notifyCourseProgress } from "@/lib/courseProgress";
import { api, ApiError, waitForSubmission } from "@/lib/api/client";
import type { ProblemDetail, SubmissionMode, VisibleData } from "@/lib/api/models";
import { DIALECT_LABEL, TYPE_LABEL } from "@/lib/format";
import { FEATURES } from "@/lib/features";
import { useI18n, type Key } from "@/lib/i18n";
import { loadDraft, saveDraft } from "@/lib/storage";
import { DifficultyBadge, StatusIcon } from "../Badges";
import { CodeEditor } from "../editor/CodeEditor";
import dynamic from "next/dynamic";
import { Spinner } from "../ui/States";
import { ConfirmDialog } from "../ui/ConfirmDialog";
import { useGate } from "../AccessGate";
import { useUser } from "@/lib/useUser";
import { useMediaQuery } from "@/lib/useMediaQuery";
import { DiscussionTab, InsightTab, NotesTab, SolutionTab } from "./OtherTabs";
import { NO_TUTOR, topicHref } from "@/lib/courses";
import { OutputPanel, OutputTabs, type OutputView, type RunState } from "./OutputPanel";
import { PqBuilder } from "./PqBuilder";
import { QuestionTab } from "./QuestionTab";
import { TutorDrawer, TutorTab } from "./TutorTab";
import { SubmissionsTab } from "./SubmissionsTab";
import { WorkspaceBar } from "./WorkspaceBar";
import { useProblemTimer } from "@/lib/useProblemTimer";

// Univer is browser-only and large: load it only when an Excel problem opens.
const UniverSheet = dynamic(() => import("../sheet/UniverSheet"), {
  ssr: false,
  loading: () => (
    <div className="flex h-full items-center justify-center bg-white">
      <Spinner />
    </div>
  ),
});

const EMPTY_ANSWER = "{}";

type Tab = "question" | "insight" | "solution" | "notes" | "discussion" | "submissions";
const TABS: { id: Tab; label: Key; icon: typeof CircleHelp }[] = [
  { id: "question", label: "ws.tab.question", icon: CircleHelp },
  ...(FEATURES.insight ? [{ id: "insight" as const, label: "ws.tab.insight" as Key, icon: Sparkles }] : []),
  { id: "solution", label: "ws.tab.solution", icon: Lightbulb },
  { id: "notes", label: "ws.tab.notes", icon: NotebookPen },
  { id: "discussion", label: "ws.tab.discussion", icon: MessagesSquare },
  { id: "submissions", label: "ws.tab.submissions", icon: History },
];

type MobileView = "statement" | "code" | "result";
const GUEST_LOCKED: Tab[] = ["insight", "solution", "notes", "submissions"];

export function ProblemWorkspace({ initial }: { initial: ProblemDetail }) {
  const { t } = useI18n();
  const user = useUser();
  const openGate = useGate();
  const wide = useMediaQuery("(min-width: 1024px)");
  const [mobileView, setMobileView] = useState<MobileView>("statement");
  const [confirmReset, setConfirmReset] = useState(false);
  const [problem, setProblem] = useState(initial);
  const [tab, setTab] = useState<Tab>("question");
  const [tutorOpen, setTutorOpen] = useState(false);
  const [data, setData] = useState<VisibleData | null>(null);
  const [dataError, setDataError] = useState<string | null>(null);
  const draftKey = `draft:${initial.slug}`;
  // Excel: `starter` is the Answer sheet template; the code is the answer {"B2": "=..."}, empty at first.
  const isExcel = initial.type === "excel";
  // Power BI (2026-12-16): "pq" problems are built with the step builder (JSON code), "dax" ones typed in Monaco.
  const isPq = initial.type === "pbi" && initial.checker_public?.pbi?.mode === "pq";
  const blank = isExcel ? EMPTY_ANSWER : initial.starter;
  // Unsaved draft first, then the learner's accepted solution, then the starter: decided once, before the first
  // render, so nothing replaces what the learner types afterwards (audit B1).
  const [startCode] = useState(() => loadDraft(draftKey) ?? initial.accepted_code ?? blank);
  const [code, setCodeState] = useState(startCode);
  // Latest code, updated synchronously: Run / Submit right after an edit (blur, Ctrl+Enter) must send it.
  const codeRef = useRef(startCode);
  // Excel has its own sheet (ready when shown); Monaco reports when it mounted.
  const [editorReady, setEditorReady] = useState(isExcel || isPq);
  // Set by UniverSheet: commits the cell being edited before Run / Submit read the answer.
  const flushSheet = useRef<(() => Promise<void>) | null>(null);
  const setCode = useCallback((value: string) => {
    codeRef.current = value;
    setCodeState(value);
  }, []);
  const [run, setRun] = useState<RunState | null>(null);
  const [historyKey, setHistoryKey] = useState(0);
  const [outputOpen, setOutputOpen] = useState(true);
  const [outView, setOutView] = useState<OutputView>("result");
  const outputRef = useRef<ImperativePanelHandle>(null);
  const busy = run !== null && run.error === null && run.result === null;
  // Stops for good at the first AC: problems already solved when opened do not tick.
  const timer = useProblemTimer(initial.slug, initial.timer, initial.status === "solved");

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
      if (busy || !editorReady) return;
      if (!user) {
        saveDraft(draftKey, codeRef.current); // kept after signing in
        openGate("login", window.location.pathname);
        return;
      }
      if (isExcel) await flushSheet.current?.();
      const current = codeRef.current;
      if (!current.trim() || (isExcel && current.trim() === EMPTY_ANSWER)) {
        outputRef.current?.expand();
        setRun({ mode, status: "failed", result: null, error: t(isExcel ? "sheet.emptyAnswer" : "ws.emptyCode") });
        return;
      }
      outputRef.current?.expand();
      setOutView("result");
      setMobileView("result");
      setRun({ mode, status: "sending", result: null, error: null });
      try {
        // The solve time must include everything until this submit: saved in parallel (it lands long before
        // grading ends), so the submission itself is not delayed by an extra round trip.
        const flushed = mode === "submit" ? timer.flush() : null;
        const accepted = await api.submit(problem.slug, current, mode);
        await flushed;
        setRun({ mode, status: accepted.status, result: null, error: null });
        const done = await waitForSubmission(accepted.id, accepted.poll_after_ms, (s) =>
          setRun((r) => (r && !r.result ? { ...r, status: s.status } : r)),
        );
        setRun({ mode, status: done.status, result: done, error: null });
        setHistoryKey((k) => k + 1);
        if (mode === "submit" && done.verdict && done.verdict !== "SE") {
          setProblem((p) => ({
            ...p,
            ...(done.verdict === "AC" ? { accepted_code: done.code, accepted_at: done.finished_at } : {}),
            status: done.verdict === "AC" || p.status === "solved" ? "solved" : "attempted",
            best_score: Math.max(p.best_score ?? 0, done.score ?? 0),
          }));
          if (done.verdict === "AC") {
            void timer.refresh(); // comes back frozen (solve_ms)
            notifyCourseProgress({ course: problem.topic?.course, topic: problem.topic?.slug, kind: "solve" }); // last topic done: certificate pop-up
          }
        }
      } catch (e) {
        const message = e instanceof ApiError ? e.message : t("ws.error");
        setRun({ mode, status: "failed", result: null, error: message });
      }
    },
    [busy, editorReady, user, draftKey, openGate, isExcel, problem.slug, problem.topic?.course, problem.topic?.slug, t, timer],
  );

  async function toggleBookmark() {
    if (!user) return openGate("login", window.location.pathname);
    const next = !problem.bookmarked;
    setProblem((p) => ({ ...p, bookmarked: next }));
    await api.bookmark(problem.slug, next).catch(() => setProblem((p) => ({ ...p, bookmarked: !next })));
  }

  function resetCode() {
    if (code === blank) return;
    setConfirmReset(true); // in-app dialog (audit B4); resets to the starter code
  }

  const language =
    problem.type === "python" ? "python" : problem.type === "excel" ? "excel" : problem.type === "git" ? "git" : problem.type === "pbi" ? "pbi" : "sql";
  const fileName =
    language === "pbi"
      ? isPq
        ? "query.pq"
        : "measures.dax"
      : { python: "solution.py", excel: "answer.xlsx", sql: "solution.sql", git: "commands.sh" }[language];

  const leftPane = (
          <div className="flex h-full flex-col overflow-hidden rounded-2xl bg-white shadow-sm ring-1 ring-stone-200">
            <div className="shrink-0 border-b border-stone-100 bg-gradient-to-b from-brand-50/70 to-white px-6 pb-4 pt-5">
              <div className="mb-2 flex flex-wrap items-center gap-2 text-xs font-medium">
                <span className="rounded-full bg-brand-100 px-2.5 py-0.5 text-brand-700">{problem.topic.title}</span>
                <span className="rounded-full bg-stone-100 px-2.5 py-0.5 text-stone-600">{TYPE_LABEL[problem.type]}</span>
                <DifficultyBadge difficulty={problem.difficulty} />
                {problem.status !== "todo" && (
                  <span className="ml-auto flex items-center gap-1 text-stone-500">
                    <StatusIcon status={problem.status} />
                    {problem.status === "solved" ? t("ws.solved") : t("ws.attempted")}
                    {problem.best_score !== null && ` · ${t("ws.best", { score: Math.round(problem.best_score) })}`}
                  </span>
                )}
              </div>
              <h1 className="text-[22px] font-bold leading-tight tracking-tight text-stone-900">{problem.title}</h1>
              <nav className="scroll-thin mt-4 inline-flex max-w-full gap-1 overflow-x-auto rounded-xl bg-stone-100 p-1">
                {TABS.map(({ id, label, icon: Icon }) => (
                  <button
                    key={id}
                    onClick={() => setTab(id)}
                    title={t(label)}
                    aria-label={t(label)}
                    className={clsx(
                      "flex shrink-0 items-center gap-1.5 rounded-lg px-3 py-1.5 text-sm font-medium transition",
                      tab === id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500 hover:text-stone-800",
                    )}
                  >
                    <Icon className="h-4 w-4" />
                    {/* UX review 2026-12-15: in a half-width pane the 5 labels overflowed (cut tab + scrollbar).
                        Below 2xl only the open tab keeps its label; the others show the icon (name on hover). */}
                    <span className={tab === id ? undefined : "hidden 2xl:inline"}>{t(label)}</span>
                  </button>
                ))}
              </nav>
            </div>
            <div className="scroll-thin flex-1 overflow-y-auto px-6 pt-5">
              {tab === "question" && <QuestionTab problem={problem} data={data} dataError={dataError} />}
              {!user && GUEST_LOCKED.includes(tab) && (
                <div className="rounded-xl border border-stone-200 bg-stone-50 p-5 text-center text-sm text-stone-600">
                  <p>{t("ws.guestTab")}</p>
                  <button onClick={() => openGate("login", window.location.pathname)} className="mt-3 rounded-lg bg-brand-gradient px-4 py-2 font-semibold text-white">
                    {t("ws.signIn")}
                  </button>
                </div>
              )}
              {user && tab === "solution" && (
                <SolutionTab
                  slug={problem.slug}
                  language={language}
                  acceptedCode={problem.accepted_code}
                  acceptedAt={problem.accepted_at}
                  difficulty={problem.difficulty}
                  solved={problem.status === "solved"}
                  revealedBefore={!!problem.solution_revealed}
                  onLoad={(c) => {
                    changeCode(c);
                  }}
                />
              )}
              {user && FEATURES.insight && tab === "insight" && <InsightTab slug={problem.slug} solved={problem.status === "solved"} />}
              {user && tab === "notes" && <NotesTab slug={problem.slug} language={language} />}
              {tab === "discussion" && <DiscussionTab slug={problem.slug} />}
              {user && tab === "submissions" && (
                <SubmissionsTab
                  slug={problem.slug}
                  problemType={problem.type}
                  pyfunc={!!problem.checker_public?.function}
                  refreshKey={historyKey}
                  onLoadCode={(c) => {
                    changeCode(c);
                    setTab("question");
                  }}
                />
              )}
            </div>
          </div>
  );

  const editorPane = (
              <div className="relative flex h-full flex-col overflow-hidden rounded-2xl bg-ink-800 shadow-sm ring-1 ring-ink-700">
                <div className="flex shrink-0 items-center gap-3 border-b border-white/5 px-4 py-2.5 text-sm">
                  <span className="flex gap-1.5">
                    <span className="h-2.5 w-2.5 rounded-full bg-rose-400/80" />
                    <span className="h-2.5 w-2.5 rounded-full bg-amber-400/80" />
                    <span className="h-2.5 w-2.5 rounded-full bg-emerald-400/80" />
                  </span>
                  <span className="font-semibold text-stone-200">{fileName}</span>
                  <span className="rounded-md bg-white/5 px-2 py-0.5 text-xs text-brand-200">{DIALECT_LABEL[problem.type]}</span>
                  {!NO_TUTOR.has(problem.topic.course ?? "sql") && (
                    <button
                      onClick={() => (user ? setTutorOpen((o) => !o) : openGate("login", window.location.pathname))}
                      aria-expanded={tutorOpen}
                      className={clsx(
                        "flex items-center gap-1.5 rounded-md px-2.5 py-1 text-xs font-semibold transition",
                        tutorOpen ? "bg-brand-gradient text-white" : "bg-brand-500/20 text-brand-100 ring-1 ring-brand-400/50 hover:bg-brand-500/35 hover:text-white",
                      )}
                      title={t("tutor.open")}
                    >
                      <Bot className="h-3.5 w-3.5" /> {t("ws.tab.tutor")}
                    </button>
                  )}
                  <button
                    onClick={resetCode}
                    className="ml-auto flex items-center gap-1 rounded-md px-2 py-1 text-xs text-stone-400 hover:bg-white/5 hover:text-white"
                    title={t(isExcel ? "sheet.resetTitle" : "ws.resetTitle")}
                  >
                    <RotateCcw className="h-3.5 w-3.5" /> {t("ws.reset")}
                  </button>
                </div>
                {tutorOpen && (
                  <TutorDrawer onClose={() => setTutorOpen(false)}>
                    <TutorTab slug={problem.slug} getCode={() => codeRef.current} />
                  </TutorDrawer>
                )}
                <div className="min-h-0 flex-1">
                  {isPq ? (
                    <PqBuilder code={code} onChange={changeCode} schema={problem.tables_schema} />
                  ) : isExcel ? (
                    <UniverSheet
                      template={problem.starter}
                      code={code}
                      onChange={changeCode}
                      data={data}
                      tablesSchema={problem.tables_schema}
                      flushRef={flushSheet}
                      onRun={() => execute("run")}
                      onSubmit={() => execute("submit")}
                    />
                  ) : (
                    <CodeEditor
                      value={code}
                      onChange={changeCode}
                      language={language === "python" ? "python" : language === "git" ? "shell" : language === "pbi" ? "dax" : "sql"}
                      onRun={() => execute("run")}
                      onSubmit={() => execute("submit")}
                      onReady={() => setEditorReady(true)}
                    />
                  )}
                </div>
              </div>
  );

  const runButtons = (
                <div className="flex shrink-0 items-center justify-end gap-2 border-t border-stone-100 bg-stone-50/70 px-4 py-2.5">
                  <button
                    onClick={() => execute("run")}
                    disabled={busy || !editorReady}
                    className="flex items-center gap-1.5 rounded-lg border border-stone-300 bg-white px-4 py-1.5 text-sm font-semibold text-stone-700 hover:border-brand-400 hover:text-brand-700 disabled:opacity-50"
                  >
                    {busy && run?.mode === "run" ? <Spinner /> : <Play className="h-3.5 w-3.5" />} {t("ws.run")}
                  </button>
                  <button
                    onClick={() => execute("submit")}
                    disabled={busy || !editorReady}
                    className="flex items-center gap-1.5 rounded-lg bg-brand-gradient px-4 py-1.5 text-sm font-semibold text-white shadow-sm shadow-brand-900/20 hover:brightness-110 disabled:opacity-50"
                  >
                    {busy && run?.mode === "submit" ? <Spinner /> : <Send className="h-3.5 w-3.5" />} {t("ws.submit")}
                  </button>
                </div>
  );

  const outputPane = (
              <>
                <OutputTabs
                  view={outView}
                  onView={setOutView}
                  state={run}
                  testCases={problem.test_cases ?? []}
                  open={outputOpen}
                  onToggle={() => (outputOpen ? outputRef.current?.collapse() : outputRef.current?.expand())}
                />
                {outputOpen && (
                  <div className="scroll-thin min-h-0 flex-1 overflow-auto px-4 py-3">
                    <OutputPanel
                      view={outView}
                      onView={setOutView}
                      state={run}
                      publicTests={data ? { expected: data.expected, samples: data.samples ?? [] } : null}
                      problemType={problem.type}
                      pyfunc={!!problem.checker_public?.function}
                      testCases={problem.test_cases ?? []}
                      onInsight={FEATURES.insight ? () => setTab("insight") : undefined}
                      next={
                        problem.next_slug
                          ? { href: `/problems/${problem.topic.slug}/${problem.next_slug}`, label: t("res.nextProblem") }
                          : { href: topicHref(problem.topic.course, problem.topic.slug), label: t("res.backToList") }
                      }
                    />
                  </div>
                )}
              </>
  );

  const resetDialog = confirmReset && (
    <ConfirmDialog
      title={t(isExcel ? "sheet.resetConfirm" : "ws.resetConfirm")}
      body={t("ws.resetBody")}
      confirmLabel={t("ws.reset")}
      cancelLabel={t("ws.cancel")}
      danger
      onCancel={() => setConfirmReset(false)}
      onConfirm={() => {
        setConfirmReset(false);
        changeCode(blank);
      }}
    />
  );

  if (!wide) {
    // Phones / tablets: one column, tabs, sticky Run / Submit at the bottom.
    const views: { id: MobileView; label: Key }[] = [
      { id: "statement", label: "ws.m.statement" },
      { id: "code", label: "ws.m.code" },
      { id: "result", label: "ws.m.result" },
    ];
    return (
      <div className="flex h-[100dvh] flex-col bg-stone-100">
        <WorkspaceBar problem={problem} timer={timer} onToggleBookmark={toggleBookmark} />
        <nav className="grid shrink-0 grid-cols-3 gap-1 border-b border-stone-200 bg-white p-1.5" aria-label={t("ws.m.views")}>
          {views.map((v) => (
            <button
              key={v.id}
              onClick={() => setMobileView(v.id)}
              aria-pressed={mobileView === v.id}
              className={clsx(
                "rounded-lg py-2 text-sm font-semibold transition",
                mobileView === v.id ? "bg-brand-50 text-brand-700" : "text-stone-500",
              )}
            >
              {t(v.label)}
            </button>
          ))}
        </nav>
        <div className="min-h-0 flex-1 p-2">
          {/* Every pane stays mounted (editor state, drafts); only the selected one is visible. */}
          <div className={clsx("h-full", mobileView !== "statement" && "hidden")}>{leftPane}</div>
          <div className={clsx("h-full", mobileView !== "code" && "hidden")}>{editorPane}</div>
          <div className={clsx("h-full flex-col overflow-hidden rounded-2xl bg-white shadow-sm ring-1 ring-stone-200", mobileView === "result" ? "flex" : "hidden")}>
            {outputPane}
          </div>
        </div>
        <div className="sticky bottom-0 z-10 shrink-0 border-t border-stone-200 bg-white pb-[env(safe-area-inset-bottom)]">{runButtons}</div>
        {resetDialog}
      </div>
    );
  }

  return (
    <div className="flex h-screen flex-col bg-stone-100">
      <WorkspaceBar problem={problem} timer={timer} onToggleBookmark={toggleBookmark} />

      <PanelGroup direction="horizontal" autoSaveId="workspace-h" className="flex-1 p-3">
        {/* Left: statement + tabs */}
        <Panel defaultSize={48} minSize={28}>
          {leftPane}
        </Panel>

        <PanelResizeHandle className="group flex w-3 items-center justify-center">
          <span className="h-10 w-1 rounded-full bg-stone-300 transition group-hover:bg-brand-500 group-data-[resize-handle-state=drag]:bg-brand-600" />
        </PanelResizeHandle>

        {/* Right: editor + output */}
        <Panel defaultSize={52} minSize={30}>
          <PanelGroup direction="vertical" autoSaveId="workspace-v">
            <Panel defaultSize={62} minSize={20}>
              {editorPane}
            </Panel>

            <PanelResizeHandle className="group flex h-3 items-center justify-center">
              <span className="h-1 w-10 rounded-full bg-stone-300 transition group-hover:bg-brand-500" />
            </PanelResizeHandle>

            <Panel
              ref={outputRef}
              defaultSize={38}
              minSize={14}
              collapsible
              collapsedSize={16}
              onCollapse={() => setOutputOpen(false)}
              onExpand={() => setOutputOpen(true)}
            >
              <div className="flex h-full flex-col overflow-hidden rounded-2xl bg-white shadow-sm ring-1 ring-stone-200">
                {outputPane}
                {runButtons}
              </div>
            </Panel>
          </PanelGroup>
        </Panel>
      </PanelGroup>
      {resetDialog}
    </div>
  );
}
