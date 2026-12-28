// apps/web/src/components/ConsentGate.tsx
// Consent to personal data processing (owner request 2026-12-28). A signed-in learner who has not accepted the
// current privacy notice (user.consent_required) must agree or sign out before using the site. The box is never
// ticked in advance, Esc and the backdrop do not close it, and the page behind is inert. The legal pages stay
// readable, because the learner has to be able to read them before deciding.
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { ShieldCheck } from "lucide-react";
import clsx from "clsx";
import { Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import { useI18n } from "@/lib/i18n";
import { clearUserCache, setCachedUser, useUser } from "@/lib/useUser";

const READABLE = ["/privacy", "/data-deletion"];

export function ConsentGate({ children }: { children: React.ReactNode }) {
  const user = useUser();
  const path = usePathname();
  const page = useRef<HTMLDivElement>(null);
  const ask = Boolean(user?.consent_required) && !READABLE.includes(path);

  useEffect(() => {
    const el = page.current;
    if (!ask || !el) return;
    const overflow = document.body.style.overflow;
    el.setAttribute("inert", ""); // no click, focus or screen reader on the page behind
    document.body.style.overflow = "hidden";
    return () => {
      el.removeAttribute("inert");
      document.body.style.overflow = overflow;
    };
  }, [ask]);

  return (
    <>
      <div ref={page} className="contents">
        {children}
      </div>
      {ask && <ConsentDialog />}
    </>
  );
}

function ConsentDialog() {
  const { t } = useI18n();
  const [agreed, setAgreed] = useState(false);
  const [busy, setBusy] = useState<"agree" | "decline" | null>(null);
  const [error, setError] = useState(false);
  const box = useRef<HTMLInputElement>(null);
  useEffect(() => box.current?.focus(), []);

  async function leave() {
    clearUserCache();
    window.location.href = "/"; // full reload: every component sees the guest state
  }

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!agreed || busy) return;
    setBusy("agree");
    setError(false);
    try {
      setCachedUser(await api.giveConsent());
    } catch (err) {
      if (err instanceof ApiError && err.status === 401) return leave(); // session ended meanwhile
      setError(true);
      setBusy(null);
    }
  }

  async function decline() {
    setBusy("decline");
    setError(false);
    try {
      await api.logout();
      await leave();
    } catch {
      setError(true); // still signed in: say so instead of showing a guest page
      setBusy(null);
    }
  }

  const links: Record<string, React.ReactNode> = {
    "{notice}": <LegalLink key="n" href="/privacy#section-2" label={t("consent.notice")} />,
    "{policy}": <LegalLink key="p" href="/privacy" label={t("consent.policy")} />,
  };

  return (
    <div className="fixed inset-0 z-[80] overflow-y-auto bg-stone-900/60 backdrop-blur-sm" role="dialog" aria-modal="true" aria-labelledby="consent-title" aria-describedby="consent-lead">
      <div className="grid min-h-full place-items-center p-4">
        <form onSubmit={submit} className="w-full max-w-md rounded-2xl bg-white p-6 text-stone-800 shadow-2xl sm:p-8">
          <span className="mx-auto grid h-12 w-12 place-items-center rounded-2xl bg-brand-50 text-brand-700">
            <ShieldCheck className="h-6 w-6" aria-hidden="true" />
          </span>
          <h2 id="consent-title" className="mt-4 text-center text-2xl font-extrabold tracking-tight text-stone-900">
            {t("consent.title")}
          </h2>
          <p id="consent-lead" className="mx-auto mt-2 max-w-xs text-center text-sm text-stone-600">
            {t("consent.lead")}
          </p>
          <label className={clsx(
              "mt-6 flex cursor-pointer items-start gap-3 rounded-xl border p-4 text-sm leading-relaxed text-stone-700 transition",
              agreed ? "border-brand-500 bg-brand-50" : "border-stone-200 hover:border-brand-300", // plain classes: dark mode remaps them
            )}>
            <input
              ref={box}
              type="checkbox"
              checked={agreed}
              onChange={(e) => setAgreed(e.target.checked)}
              className="mt-0.5 h-5 w-5 shrink-0 cursor-pointer accent-brand-600"
            />
            <span>{t("consent.text").split(/(\{notice\}|\{policy\})/).map((part) => links[part] ?? part)}</span>
          </label>
          {error && (
            <p role="alert" className="mt-3 text-center text-sm text-rose-600">
              {t("consent.error")}
            </p>
          )}
          <button
            disabled={!agreed || busy !== null}
            className="mt-5 flex w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-4 py-3 font-semibold text-white transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {busy === "agree" && <Spinner />} {t("consent.agree")}
          </button>
          <button
            type="button"
            onClick={decline}
            disabled={busy !== null}
            className="mt-2 w-full rounded-xl px-4 py-2.5 text-sm font-semibold text-stone-600 transition hover:bg-stone-100 hover:text-stone-900 disabled:opacity-50"
          >
            {t("consent.decline")}
          </button>
        </form>
      </div>
    </div>
  );
}

function LegalLink({ href, label }: { href: string; label: string }) {
  return (
    <Link href={href} target="_blank" className="font-semibold text-brand-700 underline underline-offset-2 hover:text-brand-800">
      {label}
    </Link>
  );
}
