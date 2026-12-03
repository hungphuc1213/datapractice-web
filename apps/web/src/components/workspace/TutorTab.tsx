// apps/web/src/components/workspace/TutorTab.tsx
// AI tutor of one problem (decision 2026-12-01): the learner asks questions, the tutor answers with hints only
// (never a full solution). The current editor content is sent with each question. Daily quota: Free 10 /
// Premium 50 questions (apps/api settings tutor_daily_*). Model: Google Gemini free tier by default. The model never
// sees hidden tests or the solution.
"use client";

import { useEffect, useRef, useState, type ReactNode } from "react";
import { Bot, Send, UserRound, X } from "lucide-react";
import clsx from "clsx";
import { useGate } from "@/components/AccessGate";
import { api, ApiError } from "@/lib/api/client";
import type { TutorMessage, TutorState } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";
import { Markdown } from "../Markdown";
import { Spinner } from "../ui/States";

const SUGGESTIONS: Key[] = ["tutor.suggest1", "tutor.suggest2", "tutor.suggest3"];

/**
 * Slide-over panel on the right of the editor card, opened from the "AI tutor" button next to the
 * language badge (same for SQL, Python, Excel and Git). Esc closes it.
 */
export function TutorDrawer({ onClose, children }: { onClose: () => void; children: ReactNode }) {
  const { t } = useI18n();
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose]);
  return (
    <aside
      role="dialog"
      aria-label={t("ws.tab.tutor")}
      className="absolute bottom-0 right-0 top-[46px] z-30 flex w-full max-w-[460px] flex-col border-l border-brand-200 bg-white shadow-2xl shadow-black/40"
    >
      <div className="flex shrink-0 items-center gap-2 bg-brand-gradient px-4 py-2.5 text-white">
        <Bot className="h-4 w-4" aria-hidden="true" />
        <span className="text-sm font-bold">{t("ws.tab.tutor")}</span>
        <button onClick={onClose} className="ml-auto rounded-md p-1 hover:bg-white/15" aria-label={t("tutor.close")}>
          <X className="h-4 w-4" />
        </button>
      </div>
      <div className="scroll-thin min-h-0 flex-1 overflow-y-auto px-4 pt-3">{children}</div>
    </aside>
  );
}

export function TutorTab({ slug, getCode }: { slug: string; getCode: () => string }) {
  const { t } = useI18n();
  const user = useUser();
  const openGate = useGate();
  const [state, setState] = useState<TutorState | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const endRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!user) return;
    let alive = true;
    api
      .tutor(slug)
      .then((s) => alive && setState(s))
      .catch((e) => alive && setError(e instanceof ApiError ? e.message : String(e)));
    return () => {
      alive = false;
    };
  }, [slug, user]);

  useEffect(() => {
    endRef.current?.scrollIntoView({ block: "end" });
  }, [state?.messages.length, busy]);

  if (!user) {
    return (
      <div className="rounded-xl border border-stone-200 bg-stone-50 p-5 text-sm text-stone-600">
        <p className="mb-3">{t("tutor.signIn")}</p>
        <button onClick={() => openGate("login", window.location.pathname)} className="rounded-lg bg-brand-600 px-4 py-2 font-semibold text-white hover:bg-brand-700">
          {t("tutor.signInBtn")}
        </button>
      </div>
    );
  }
  if (error && !state) return <p className="text-sm text-rose-600">{error}</p>;
  if (!state) return <Spinner />;

  async function send(text: string) {
    const message = text.trim();
    if (!message || busy) return;
    setBusy(true);
    setError(null);
    const pending: TutorMessage = { role: "user", body: message, created_at: new Date().toISOString() };
    setState((s) => (s ? { ...s, messages: [...s.messages, pending] } : s));
    setDraft("");
    try {
      const r = await api.askTutor(slug, message, getCode());
      setState((s) => (s ? { ...s, messages: [...s.messages, r.reply], remaining: r.remaining, limit: r.limit } : s));
    } catch (e) {
      // The question was not saved: take it back out and restore the draft.
      setState((s) => (s ? { ...s, messages: s.messages.filter((m) => m !== pending) } : s));
      setDraft(message);
      const known: Record<string, Key> = {
        tutor_daily_limit: "tutor.limitReached",
        tutor_busy: "tutor.busy",
        tutor_unavailable: "tutor.unavailable",
        tutor_disabled: "tutor.disabled",
      };
      setError(e instanceof ApiError ? (known[e.code] ? t(known[e.code]) : e.message) : String(e));
    } finally {
      setBusy(false);
    }
  }

  const out = state.remaining <= 0;
  return (
    <div className="flex min-h-full flex-col pb-4">
      <div className="mb-3 flex items-start gap-3 rounded-xl border border-brand-100 bg-brand-50/70 p-3 text-[13px] leading-relaxed text-stone-700">
        <Bot className="mt-0.5 h-5 w-5 flex-none text-brand-600" aria-hidden="true" />
        <div>
          <p>{t("tutor.intro")}</p>
          {state.enabled && (
            <p className="mt-1 text-xs text-stone-500">{t("tutor.remaining", { n: state.remaining, limit: state.limit })}</p>
          )}
        </div>
      </div>

      {!state.enabled && <p className="rounded-xl bg-stone-50 p-4 text-sm text-stone-600">{t("tutor.disabled")}</p>}

      {state.enabled && (
        <>
          <div className="flex-1 space-y-3" aria-live="polite">
            {state.messages.length === 0 && (
              <div className="space-y-2">
                <p className="text-xs font-semibold uppercase tracking-wide text-stone-400">{t("tutor.try")}</p>
                {SUGGESTIONS.map((k) => (
                  <button
                    key={k}
                    disabled={busy || out}
                    onClick={() => send(t(k))}
                    className="block w-full rounded-lg border border-stone-200 px-3 py-2 text-left text-sm text-stone-700 transition hover:border-brand-300 hover:bg-brand-50 hover:text-brand-800 disabled:opacity-50"
                  >
                    {t(k)}
                  </button>
                ))}
              </div>
            )}
            {state.messages.map((m, i) => (
              <div key={i} className={clsx("flex gap-2", m.role === "user" && "flex-row-reverse")}>
                <span
                  className={clsx(
                    "grid h-7 w-7 flex-none place-items-center rounded-full",
                    m.role === "user" ? "bg-stone-200 text-stone-600" : "bg-brand-gradient text-white",
                  )}
                  aria-hidden="true"
                >
                  {m.role === "user" ? <UserRound className="h-4 w-4" /> : <Bot className="h-4 w-4" />}
                </span>
                <div
                  className={clsx(
                    "max-w-[85%] rounded-2xl px-3.5 py-2 text-sm",
                    m.role === "user" ? "whitespace-pre-wrap bg-brand-600 text-white" : "prose-sm border border-stone-200 bg-stone-50 text-stone-800",
                  )}
                >
                  {m.role === "user" ? m.body : <Markdown>{m.body}</Markdown>}
                </div>
              </div>
            ))}
            {busy && (
              <div className="flex items-center gap-2 text-sm text-stone-500">
                <Spinner /> {t("tutor.thinking")}
              </div>
            )}
            <div ref={endRef} />
          </div>

          {error && <p className="mt-3 text-sm text-rose-600">{error}</p>}

          <form
            className="sticky bottom-0 mt-3 flex items-end gap-2 bg-white pt-2"
            onSubmit={(e) => {
              e.preventDefault();
              void send(draft);
            }}
          >
            <textarea
              value={draft}
              onChange={(e) => setDraft(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && !e.shiftKey) {
                  e.preventDefault();
                  void send(draft);
                }
              }}
              rows={2}
              maxLength={2000}
              disabled={out}
              placeholder={out ? t("tutor.limitReached") : t("tutor.placeholder")}
              className="min-h-[44px] flex-1 resize-none rounded-xl border border-stone-300 px-3 py-2 text-sm focus:border-brand-400 focus:outline-none focus:ring-2 focus:ring-brand-100 disabled:bg-stone-50"
            />
            <button
              type="submit"
              disabled={busy || out || !draft.trim()}
              className="grid h-11 w-11 place-items-center rounded-xl bg-brand-gradient text-white transition hover:brightness-110 disabled:opacity-40"
              aria-label={t("tutor.send")}
            >
              <Send className="h-4 w-4" />
            </button>
          </form>
          <p className="mt-1.5 text-[11px] text-stone-400">{t("tutor.note")}</p>
        </>
      )}
    </div>
  );
}
