// apps/web/src/components/workspace/OtherTabs.tsx
"use client";

import { formatDateTime } from "@/lib/format";
import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import clsx from "clsx";
import { BookOpen, CheckCircle2, Code2, Eye, Lightbulb, Lock, MessagesSquare, NotebookPen, Plus, Sparkles, MinusCircle } from "lucide-react";
import { Markdown } from "@/components/Markdown";
import { ErrorBox, Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import type { Difficulty, Editorial, Insight } from "@/lib/api/models";
import { POINTS, POINTS_AFTER_REVEAL, REVEAL_PENALTY_PCT } from "@/lib/points";
import { useI18n, type Key } from "@/lib/i18n";
import { parseAnswer } from "@/lib/sheet/workbook";
import { ExcelSolution, FormulaTable } from "./ExcelSolution";
import { PbiCode, PbiSolution } from "./PbiSolution";

type CodeLang = "sql" | "python" | "excel" | "git" | "pbi";

/**
 * Official editorial (step-by-step explanation + reference query, editorial.md), revealed on request,
 * and the learner's own accepted code once solved.
 */
export function SolutionTab({
  slug,
  language,
  acceptedCode,
  acceptedAt,
  onLoad,
  difficulty,
  solved = false,
  revealedBefore = false,
}: {
  slug: string;
  language: CodeLang;
  acceptedCode: string | null;
  acceptedAt: string | null;
  onLoad: (code: string) => void;
  difficulty?: Difficulty;
  solved?: boolean;
  revealedBefore?: boolean; // solution already opened before solving (points already cut)
}) {
  const { t } = useI18n();
  const [revealed, setRevealed] = useState(false);
  const [editorial, setEditorial] = useState<Editorial | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setRevealed(false);
    setEditorial(null);
    setError(null);
  }, [slug]);

  const reveal = async () => {
    setLoading(true);
    setError(null);
    try {
      setEditorial(await api.editorial(slug));
      setRevealed(true);
    } catch (e) {
      setError(e instanceof ApiError ? e.message : t("sol.loadError"));
    } finally {
      setLoading(false);
    }
  };

  // Excel editorials hold the reference answer in a ```json block ({"B2": "=..."}), loadable into the sheet.
  const fenceLang = language === "excel" ? "json" : language;
  const fence = new RegExp("```" + fenceLang + "\\n([\\s\\S]*?)```");
  const referenceQuery = editorial?.editorial_md.match(fence)?.[1]?.trim() ?? null;

  return (
    <div className="space-y-6 pb-10">
      {acceptedCode && (
        <section className="space-y-3">
          <div className="flex flex-wrap items-center gap-3">
            <span className="flex items-center gap-1.5 rounded-full bg-emerald-50 px-3 py-1 text-sm font-semibold text-emerald-700">
              <CheckCircle2 className="h-4 w-4" /> {t("sol.accepted")}
            </span>
            {acceptedAt && (
              <span className="text-xs text-stone-500">{t("sol.acceptedOn", { date: formatDateTime(acceptedAt) })}</span>
            )}
            <button
              onClick={() => onLoad(acceptedCode)}
              className="ml-auto flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-sm font-medium hover:border-brand-400 hover:text-brand-700"
            >
              <Code2 className="h-4 w-4" /> {t("sol.loadEditor")}
            </button>
          </div>
          {language === "excel" ? (
            <FormulaTable answer={parseAnswer(acceptedCode)} />
          ) : language === "pbi" ? (
            <PbiCode code={acceptedCode} />
          ) : (
            <pre className="overflow-x-auto rounded-xl border border-stone-200 bg-ink-800 p-4 font-mono text-[13px] leading-relaxed text-stone-100">
              {acceptedCode}
            </pre>
          )}
        </section>
      )}

      <section>
        <h3 className="mb-3 flex items-center gap-2 text-sm font-semibold uppercase tracking-wider text-stone-500">
          <BookOpen className="h-4 w-4" /> {t("sol.official")}
        </h3>
        {!revealed ? (
          <div className="rounded-2xl border border-amber-200 bg-amber-50/70 p-6 text-center">
            <Lightbulb className="mx-auto mb-2 h-7 w-7 text-amber-500" />
            <h4 className="font-semibold text-stone-900">{t(solved ? "sol.solvedTitle" : "sol.stuckTitle")}</h4>
            <p className="mx-auto mt-1 max-w-md text-sm text-stone-600">{t(solved ? "sol.solvedBody" : "sol.stuckBody")}</p>
            {error && (
              <div className="mx-auto mt-3 max-w-md text-left">
                <ErrorBox message={error} />
              </div>
            )}
            {difficulty && !solved && (
              <p
                className={clsx(
                  "mx-auto mt-3 flex max-w-md items-start gap-2 rounded-lg px-3 py-2 text-left text-[13px]",
                  revealedBefore ? "bg-stone-100 text-stone-600" : "bg-rose-50 text-rose-700 ring-1 ring-rose-200",
                )}
              >
                <MinusCircle className="mt-0.5 h-4 w-4 flex-none" aria-hidden="true" />
                <span>
                  {revealedBefore
                    ? t("sol.penaltyApplied", { after: POINTS_AFTER_REVEAL[difficulty], full: POINTS[difficulty] })
                    : t("sol.penaltyWarn", {
                        pct: REVEAL_PENALTY_PCT[difficulty],
                        full: POINTS[difficulty],
                        after: POINTS_AFTER_REVEAL[difficulty],
                      })}
                </span>
              </p>
            )}
            <button
              onClick={reveal}
              disabled={loading}
              className="mt-4 inline-flex items-center gap-2 rounded-xl bg-brand-gradient px-5 py-2 text-sm font-semibold text-white shadow-sm hover:brightness-110 disabled:opacity-60"
            >
              {loading ? <Spinner /> : <Eye className="h-4 w-4" />} {t("sol.show")}
            </button>
          </div>
        ) : (
          editorial &&
          (language === "excel" ? (
            <div className="rounded-2xl border border-stone-200 bg-white p-5">
              <ExcelSolution markdown={editorial.editorial_md} onLoad={onLoad} />
            </div>
          ) : language === "pbi" ? (
            <div className="rounded-2xl border border-stone-200 bg-white p-5">
              <PbiSolution markdown={editorial.editorial_md} onLoad={onLoad} />
            </div>
          ) : (
            <div className="rounded-2xl border border-stone-200 bg-white p-5">
              {referenceQuery && (
                <div className="mb-3 flex justify-end">
                  <button
                    onClick={() => onLoad(referenceQuery)}
                    className="flex items-center gap-1.5 rounded-lg border border-stone-300 px-3 py-1.5 text-xs font-medium hover:border-brand-400 hover:text-brand-700"
                  >
                    <Code2 className="h-3.5 w-3.5" /> {t("sol.copyRef")}
                  </button>
                </div>
              )}
              <Markdown>{editorial.editorial_md}</Markdown>
            </div>
          ))
        )}
      </section>
    </div>
  );
}

/** Private notes for this problem, saved automatically. */
export function NotesTab({ slug, language }: { slug: string; language: CodeLang }) {
  const { t } = useI18n();
  const [body, setBody] = useState<string | null>(null);
  const [state, setState] = useState<"idle" | "saving" | "saved" | "error">("idle");
  const [updatedAt, setUpdatedAt] = useState<string | null>(null);
  const timer = useRef<number | null>(null);

  useEffect(() => {
    setBody(null);
    api
      .note(slug)
      .then((n) => {
        setBody(n.body);
        setUpdatedAt(n.updated_at);
      })
      .catch(() => setBody(""));
  }, [slug]);

  const save = (text: string) => {
    if (timer.current) window.clearTimeout(timer.current);
    setState("saving");
    timer.current = window.setTimeout(() => {
      api
        .saveNote(slug, text)
        .then((n) => {
          setUpdatedAt(n.updated_at);
          setState("saved");
        })
        .catch(() => setState("error"));
    }, 800);
  };

  if (body === null) return <Spinner className="h-5 w-5" />;
  return (
    <div className="space-y-3 pb-10">
      <div className="flex items-center gap-2 text-sm text-stone-500">
        <NotebookPen className="h-4 w-4 text-brand-600" />
        {t("wsnotes.private")}
      </div>
      <textarea
        value={body}
        onChange={(e) => {
          setBody(e.target.value);
          save(e.target.value);
        }}
        rows={14}
        maxLength={20000}
        placeholder={t(language === "python" ? "wsnotes.placeholderPython" : language === "excel" ? "wsnotes.placeholderExcel" : language === "git" ? "wsnotes.placeholderGit" : language === "pbi" ? "wsnotes.placeholderPbi" : "wsnotes.placeholderSql")}
        className="w-full rounded-xl border border-stone-200 bg-white p-4 font-mono text-[13px] leading-relaxed outline-none focus:border-brand-400 focus:ring-2 focus:ring-brand-100"
      />
      <div className="flex items-center justify-between text-xs text-stone-400">
        <span>
          {state === "saving" && t("wsnotes.saving")}
          {state === "saved" && t("wsnotes.saved")}
          {state === "error" && <span className="text-rose-600">{t("wsnotes.error")}</span>}
          {state === "idle" && updatedAt && t("wsnotes.lastSaved", { date: formatDateTime(updatedAt) })}
        </span>
        <Link href="/notes" className="font-medium text-brand-700 hover:underline">
          {t("wsnotes.all")}
        </Link>
      </div>
    </div>
  );
}

export function DiscussionTab({ slug }: { slug: string }) {
  const { t } = useI18n();
  return (
    <div className="rounded-2xl border border-dashed border-stone-300 p-8 text-center">
      <MessagesSquare className="mx-auto mb-3 h-6 w-6 text-brand-500" />
      <h3 className="font-semibold text-stone-900">{t("wsdisc.title")}</h3>
      <p className="mx-auto mt-1 max-w-sm text-sm text-stone-500">{t("wsdisc.body")}</p>
      <div className="mt-4 flex justify-center gap-2">
        <Link
          href={`/discuss?category=problem&q=${encodeURIComponent(slug)}`}
          className="rounded-xl border border-stone-300 px-4 py-2 text-sm font-medium hover:border-brand-400 hover:text-brand-700"
        >
          {t("wsdisc.view")}
        </Link>
        <Link
          href={`/discuss?new=1&problem=${encodeURIComponent(slug)}`}
          className="inline-flex items-center gap-1.5 rounded-xl bg-brand-gradient px-4 py-2 text-sm font-semibold text-white"
        >
          <Plus className="h-4 w-4" /> {t("wsdisc.new")}
        </Link>
      </div>
    </div>
  );
}

const SCORE_LABELS: { key: "accuracy" | "relevance" | "action"; label: Key }[] = [
  { key: "accuracy", label: "ins.accuracy" },
  { key: "relevance", label: "ins.relevance" },
  { key: "action", label: "ins.action" },
];

/** "Query to insight": after solving, answer the business question in words and get feedback. */
export function InsightTab({ slug, solved }: { slug: string; solved: boolean }) {
  const { t } = useI18n();
  const [data, setData] = useState<Insight | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [body, setBody] = useState("");
  const [busy, setBusy] = useState(false);
  const [showModel, setShowModel] = useState(false);

  useEffect(() => {
    setData(null);
    setError(null);
    api
      .insight(slug)
      .then((d) => {
        setData(d);
        setBody(d.mine?.body ?? "");
      })
      .catch((e: Error) => setError(e instanceof ApiError && e.code === "insight_missing" ? t("ins.missing") : e.message));
  }, [slug, solved, t]);

  const submit = async () => {
    setBusy(true);
    setError(null);
    try {
      const d = await api.submitInsight(slug, body);
      setData(d);
      setShowModel(false);
    } catch (e) {
      setError(e instanceof ApiError ? e.message : t("ins.saveError"));
    } finally {
      setBusy(false);
    }
  };

  if (!data) return error ? <ErrorBox message={error} /> : <Spinner className="h-5 w-5" />;
  const fb = data.mine?.feedback ?? null;
  const unlocked = data.unlocked || solved;

  return (
    <div className="space-y-4 pb-10">
      <div className="rounded-2xl border border-brand-200 bg-brand-50/50 p-5">
        <div className="mb-2 flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-brand-700">
          <Sparkles className="h-4 w-4" /> {t("ins.header")}
        </div>
        <p className="text-[15px] font-medium leading-relaxed text-stone-900">{data.question}</p>
        <p className="mt-2 text-xs text-stone-500">{t("ins.useNumbers")}</p>
      </div>

      {!unlocked ? (
        <div className="rounded-2xl border border-dashed border-stone-300 p-6 text-center text-sm text-stone-500">
          <Lock className="mx-auto mb-2 h-5 w-5 text-stone-400" />
          {t("ins.locked")}
        </div>
      ) : (
        <>
          <textarea
            value={body}
            onChange={(e) => setBody(e.target.value)}
            rows={5}
            maxLength={2000}
            placeholder={t("ins.placeholder")}
            className="w-full rounded-xl border border-stone-200 bg-white p-4 text-sm leading-relaxed outline-none focus:border-brand-400 focus:ring-2 focus:ring-brand-100"
          />
          {error && <ErrorBox message={error} />}
          <div className="flex items-center justify-between gap-3">
            <span className="text-xs text-stone-400">{body.trim().length}/2000</span>
            <button
              onClick={submit}
              disabled={busy || body.trim().length < 20}
              className="inline-flex items-center gap-2 rounded-xl bg-brand-gradient px-5 py-2 text-sm font-semibold text-white shadow-sm hover:brightness-110 disabled:opacity-50"
            >
              {busy ? <Spinner /> : <Sparkles className="h-4 w-4" />}
              {data.ai_enabled ? t("ins.getFeedback") : t("ins.save")}
            </button>
          </div>
        </>
      )}

      {data.mine && fb && data.mine.score !== null && (
        <section className="rounded-2xl border border-stone-200 bg-white p-5">
          <div className="mb-4 flex items-center gap-3">
            <span
              className={clsx(
                "grid h-12 w-12 place-items-center rounded-full text-lg font-extrabold",
                data.mine.score >= 80
                  ? "bg-emerald-100 text-emerald-700"
                  : data.mine.score >= 50
                    ? "bg-amber-100 text-amber-700"
                    : "bg-rose-100 text-rose-700",
              )}
            >
              {data.mine.score}
            </span>
            <div>
              <div className="font-semibold text-stone-900">{t("ins.feedback")}</div>
              {data.mine.graded_at && (
                <div className="text-xs text-stone-400">{formatDateTime(data.mine.graded_at)}</div>
              )}
            </div>
          </div>
          <div className="mb-4 grid gap-2 sm:grid-cols-3">
            {SCORE_LABELS.map((s) => (
              <div key={s.key} className="rounded-xl bg-stone-50 p-3">
                <div className="text-xs text-stone-500">{t(s.label)}</div>
                <div className="mt-1 flex gap-1">
                  {[0, 1].map((i) => (
                    <span
                      key={i}
                      className={clsx("h-1.5 flex-1 rounded-full", i < fb[s.key] ? "bg-brand-gradient" : "bg-stone-200")}
                    />
                  ))}
                </div>
                <div className="mt-1 text-sm font-semibold text-stone-800">{fb[s.key]} / 2</div>
              </div>
            ))}
          </div>
          {fb.strengths && (
            <p className="mb-2 text-sm text-stone-700">
              <b className="text-emerald-700">{t("ins.good")}</b>
              {fb.strengths}
            </p>
          )}
          {fb.improve && (
            <p className="text-sm text-stone-700">
              <b className="text-amber-700">{t("ins.improve")}</b>
              {fb.improve}
            </p>
          )}
          {fb.model_answer && (
            <div className="mt-4">
              {showModel ? (
                <blockquote className="rounded-xl border-l-4 border-brand-400 bg-brand-50/50 px-4 py-3 text-sm italic text-stone-700">
                  {fb.model_answer}
                </blockquote>
              ) : (
                <button onClick={() => setShowModel(true)} className="text-sm font-medium text-brand-700 hover:underline">
                  {t("ins.showModel")}
                </button>
              )}
            </div>
          )}
        </section>
      )}

      {unlocked && (!data.ai_enabled || (data.mine && !fb)) && (
        <section className="rounded-2xl border border-stone-200 bg-white p-5">
          <h4 className="mb-2 text-sm font-semibold text-stone-900">{t("ins.selfCheck")}</h4>
          {!data.ai_enabled && (
            <p className="mb-3 text-xs text-stone-500">{t("ins.aiOff")}</p>
          )}
          <ul className="space-y-1.5 text-sm text-stone-700">
            {data.rubric.map((r) => (
              <li key={r} className="flex gap-2">
                <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-brand-500" /> {r}
              </li>
            ))}
          </ul>
          {data.mine && (
            <p className="mt-3 text-xs text-stone-400">
              {t("ins.savedAt", { date: formatDateTime(data.mine.updated_at) })}
            </p>
          )}
        </section>
      )}
    </div>
  );
}
