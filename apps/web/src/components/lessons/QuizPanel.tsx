// apps/web/src/components/lessons/QuizPanel.tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ArrowRight, CheckCircle2, ListChecks, RotateCcw, X, XCircle } from "lucide-react";
import clsx from "clsx";
import { InlineMarkdown } from "@/components/InlineMarkdown";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import type { OrderAnswer, Quiz, QuizAnswer, QuizAttemptResult } from "@/lib/api/models";
import { ZoomImage } from "@/components/ZoomImage";
import { OrderQuestion, initialOrder } from "./OrderQuestion";
import { useI18n } from "@/lib/i18n";

/** One quiz, inline: pick an option (or drag items into order) per question, submit, see right answers +
 * explanations (graded by the API). */
/** Where "next" goes once the quiz is graded: another quiz of this lesson, the practice problems or the next lesson. */
export type QuizNext = { label: string; href?: string; onClick?: () => void };

export function QuizPanel({
  slug,
  onClose,
  onGraded,
  next,
}: {
  slug: string;
  onClose: () => void;
  onGraded: (result: QuizAttemptResult) => void;
  next?: QuizNext | null;
}) {
  const { t } = useI18n();
  const [quiz, setQuiz] = useState<Quiz | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [answers, setAnswers] = useState<QuizAnswer[]>([]);
  const [result, setResult] = useState<QuizAttemptResult | null>(null);
  const [sending, setSending] = useState(false);
  const [confirming, setConfirming] = useState(false); // B12: in-app confirm when questions are unanswered

  useEffect(() => {
    setQuiz(null);
    setResult(null);
    api
      .quiz(slug)
      .then((q) => {
        setQuiz(q);
        setAnswers(blankAnswers(q));
      })
      .catch((e: Error) =>
        setError(e instanceof ApiError && e.code === "premium_required" ? t("quiz.premium") : e.message),
      );
  }, [slug, t]);

  async function submit(force = false) {
    if (!quiz || sending) return;
    const missing = answers.filter((a) => a === null).length;
    if (missing > 0 && !force) return setConfirming(true);
    setConfirming(false);
    setSending(true);
    try {
      const r = await api.attemptQuiz(slug, answers);
      setResult(r);
      onGraded(r);
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setSending(false);
    }
  }

  function retry() {
    setResult(null);
    setConfirming(false);
    if (quiz) setAnswers(blankAnswers(quiz));
  }

  const answered = answers.filter((a) => a !== null).length;

  return (
    <div className="rounded-2xl border border-brand-200 bg-white shadow-md">
      <div className="flex items-center justify-between border-b border-stone-100 px-5 py-3">
        <div className="flex items-center gap-2 font-semibold text-stone-900">
          <ListChecks className="h-4 w-4 text-brand-600" /> {quiz?.title ?? "…"}
        </div>
        <button onClick={onClose} className="rounded-lg p-1 text-stone-400 hover:bg-stone-100" title={t("quiz.close")}>
          <X className="h-4 w-4" />
        </button>
      </div>

      {error && (
        <div className="p-5">
          <ErrorBox message={error} />
        </div>
      )}
      {!quiz && !error && <PageLoading />}

      {quiz && (
        <div className="space-y-8 p-5 sm:p-6">
          {result && (
            <div
              className={clsx(
                "flex flex-wrap items-center justify-between gap-3 rounded-xl px-4 py-3",
                result.score >= 80 ? "bg-emerald-50 text-emerald-800" : result.score >= 50 ? "bg-amber-50 text-amber-800" : "bg-rose-50 text-rose-800",
              )}
            >
              <div>
                <div className="text-lg font-extrabold">{t("quiz.score", { score: result.score })}</div>
                <div className="text-xs">
                  {t("quiz.correctCount", { n: result.correct_count, total: result.total })} ·{" "}
                  {t("quiz.bestSoFar", { score: result.best_score, n: result.attempts })}
                </div>
              </div>
              <button
                onClick={retry}
                className="flex items-center gap-1.5 rounded-lg bg-white px-3 py-1.5 text-sm font-semibold shadow-sm ring-1 ring-black/5"
              >
                <RotateCcw className="h-3.5 w-3.5" /> {t("quiz.retry")}
              </button>
            </div>
          )}

          {quiz.questions.map((q, qi) => {
            const r = result?.results[qi];
            if (q.kind === "order") {
              const value = (answers[qi] as OrderAnswer | null) ?? initialOrder(q.options.length);
              return (
                <div key={qi}>
                  <p className="mb-3 whitespace-pre-wrap text-[15px] font-semibold leading-relaxed text-stone-900">
                    {qi + 1}. <InlineMarkdown>{q.prompt}</InlineMarkdown>
                  </p>
                  {q.image && <div className="mb-3"><ZoomImage src={q.image} alt={q.image_alt ?? ""} /></div>}
                  <OrderQuestion
                    items={q.options}
                    code={!!q.code}
                    value={value}
                    onChange={(v) => setAnswers((a) => a.map((x, i) => (i === qi ? v : x)))}
                    result={r}
                  />
                  {r && <Explanation correct={r.correct} skipped={r.chosen === null} answerLabel={null} text={r.explanation} />}
                </div>
              );
            }
            return (
              <div key={qi}>
                <p className="mb-3 whitespace-pre-wrap text-[15px] font-semibold leading-relaxed text-stone-900">
                  {qi + 1}. <InlineMarkdown>{q.prompt}</InlineMarkdown>
                </p>
                {q.image && <div className="mb-3"><ZoomImage src={q.image} alt={q.image_alt ?? ""} /></div>}
                <div className="grid gap-2">
                  {q.options.map((opt, oi) => {
                    const chosen = answers[qi] === oi;
                    const isAnswer = r && r.answer === oi;
                    const wrongPick = r && chosen && !r.correct;
                    return (
                      <button
                        key={oi}
                        type="button"
                        aria-pressed={chosen}
                        disabled={!!result}
                        onClick={() => setAnswers((a) => a.map((v, i) => (i === qi ? oi : v)))}
                        className={clsx(
                          "flex items-start gap-3 rounded-xl border px-4 py-3 text-left text-sm leading-6 transition",
                          isAnswer
                            ? "border-emerald-400 bg-emerald-50 text-emerald-900"
                            : wrongPick
                              ? "border-rose-300 bg-rose-50 text-rose-900"
                              : chosen
                                ? "border-brand-400 bg-brand-50 text-brand-900"
                                : "border-stone-200 hover:border-brand-300 hover:bg-brand-50/40",
                          result && "cursor-default",
                        )}
                      >
                        <span
                          className={clsx(
                            "grid h-6 w-6 shrink-0 place-items-center rounded-full border text-xs font-bold",
                            chosen || isAnswer ? "border-transparent bg-current" : "border-stone-300 text-stone-600",
                          )}
                        >
                          <span className={chosen || isAnswer ? "text-white dark:text-[#1b1820]" : ""}>{String.fromCharCode(65 + oi)}</span>
                        </span>
                        <span className="whitespace-pre-wrap">
                          <InlineMarkdown>{opt}</InlineMarkdown>
                        </span>
                      </button>
                    );
                  })}
                </div>
                {r && (
                  <Explanation
                    correct={r.correct}
                    skipped={r.chosen === null}
                    answerLabel={typeof r.answer === "number" ? String.fromCharCode(65 + r.answer) : null}
                    text={r.explanation}
                  />
                )}
              </div>
            );
          })}

          {result && next && (
            <div className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-brand-200 bg-brand-50/60 px-4 py-3">
              <span className="text-sm font-semibold text-stone-800">{t("quiz.doneNext")}</span>
              {next.href ? (
                <Link href={next.href} className="inline-flex items-center gap-2 rounded-xl bg-brand-gradient px-4 py-2 text-sm font-bold text-white shadow-sm hover:brightness-110">
                  {next.label} <ArrowRight className="h-4 w-4" aria-hidden="true" />
                </Link>
              ) : (
                <button onClick={next.onClick} className="inline-flex items-center gap-2 rounded-xl bg-brand-gradient px-4 py-2 text-sm font-bold text-white shadow-sm hover:brightness-110">
                  {next.label} <ArrowRight className="h-4 w-4" aria-hidden="true" />
                </button>
              )}
            </div>
          )}

          {!result && confirming && (
            <div role="alertdialog" className="flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-200 bg-amber-50 px-4 py-3 text-sm text-amber-900">
              <span>{t("quiz.confirmUnanswered", { n: quiz.questions.length - answered })}</span>
              <span className="flex gap-2">
                <button onClick={() => setConfirming(false)} className="rounded-lg bg-white px-3 py-1.5 font-semibold ring-1 ring-amber-200">
                  {t("quiz.keepGoing")}
                </button>
                <button onClick={() => submit(true)} className="rounded-lg bg-amber-600 px-3 py-1.5 font-semibold text-white">
                  {t("quiz.submitAnyway")}
                </button>
              </span>
            </div>
          )}

          {!result && (
            <div className="flex items-center justify-between border-t border-stone-100 pt-4">
              <span className="text-xs text-stone-500">{t("quiz.answered", { n: answered, total: quiz.questions.length })}</span>
              <button
                onClick={() => submit()}
                disabled={sending || answered === 0}
                className="rounded-xl bg-brand-gradient px-4 py-2 text-sm font-semibold text-white shadow-sm disabled:opacity-50"
              >
                {t("quiz.submit")}
              </button>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

/** Choice questions start unanswered; order questions start in the shown (shuffled) order. */
function blankAnswers(quiz: Quiz): QuizAnswer[] {
  return quiz.questions.map((q) => (q.kind === "order" ? initialOrder(q.options.length) : null));
}

function Explanation({
  correct,
  skipped,
  answerLabel,
  text,
}: {
  correct: boolean;
  skipped: boolean;
  answerLabel: string | null;
  text: string;
}) {
  const { t } = useI18n();
  return (
    <div
      className={clsx(
        "mt-2 flex gap-2 rounded-lg px-3 py-2 text-[13px]",
        correct ? "bg-emerald-50 text-emerald-800" : "bg-stone-50 text-stone-700",
      )}
    >
      {correct ? (
        <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-emerald-600" />
      ) : (
        <XCircle className="mt-0.5 h-4 w-4 shrink-0 text-rose-500" />
      )}
      <span>
        <b>{correct ? t("quiz.correct") : skipped ? t("quiz.skipped") : t("quiz.wrong")}.</b>{" "}
        {!correct && answerLabel && <>{t("quiz.answer", { option: answerLabel })}. </>}
        {skipped && !text ? t("quiz.skippedHidden") : <InlineMarkdown>{text}</InlineMarkdown>}
      </span>
    </div>
  );
}
