// apps/web/src/app/reset-password/page.tsx
"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import { AuthCard, StatusIcon, inputCls, primaryBtnCls } from "@/components/auth/AuthCard";
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { ApiError, api } from "@/lib/api/client";
import { useI18n } from "@/lib/i18n";
import { clearUserCache } from "@/lib/useUser";

type Phase = "checking" | "form" | "invalid" | "done";
const MIN_LEN = 8;

function ResetForm() {
  const { t } = useI18n();
  const params = useSearchParams();
  const [token] = useState(() => params.get("token") ?? "");
  const [phase, setPhase] = useState<Phase>("checking");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [show, setShow] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    // Keep the token in memory only: drop it from the address bar and browser history.
    if (params.get("token")) window.history.replaceState(null, "", "/reset-password");
    if (!token) {
      setPhase("invalid");
      return;
    }
    api
      .checkResetToken(token)
      .then((r) => setPhase(r.valid ? "form" : "invalid"))
      .catch(() => setPhase("form")); // API hiccup: let the submit report the real state
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (password.length < MIN_LEN) return setError(t("reset.tooShort"));
    if (password !== confirm) return setError(t("reset.mismatch"));
    setBusy(true);
    setError(null);
    try {
      await api.resetPassword(token, password);
      clearUserCache(); // the old session (if any) is signed out by the API
      setPhase("done");
    } catch (err) {
      if (err instanceof ApiError && err.code === "invalid_token") setPhase("invalid");
      else setError(err instanceof Error ? err.message : "Request failed");
    } finally {
      setBusy(false);
    }
  }

  if (phase === "checking") return <PageLoading />;

  if (phase === "invalid") {
    return (
      <AuthCard title={t("reset.invalidTitle")} footer={{ href: "/login", label: t("forgot.backToLogin") }}>
        <StatusIcon tone="warn" />
        <p className="mb-5 text-center text-sm leading-relaxed text-stone-600">{t("reset.invalidBody")}</p>
        <Link href="/forgot-password" className={primaryBtnCls}>
          {t("reset.requestNew")}
        </Link>
      </AuthCard>
    );
  }

  if (phase === "done") {
    return (
      <AuthCard title={t("reset.doneTitle")}>
        <StatusIcon tone="ok" />
        <p className="mb-5 text-center text-sm text-stone-600">{t("reset.doneBody")}</p>
        <Link href="/login" className={primaryBtnCls}>
          {t("reset.signIn")}
        </Link>
      </AuthCard>
    );
  }

  return (
    <AuthCard title={t("reset.title")} subtitle={t("reset.subtitle")}>
      <form onSubmit={onSubmit} className="space-y-4">
        {error && <ErrorBox message={error} />}
        <label className="block">
          <span className="mb-1 flex items-center justify-between text-sm font-medium text-stone-700">
            {t("reset.new")}
            <button
              type="button"
              onClick={() => setShow((v) => !v)}
              className="text-xs font-medium text-brand-700 hover:underline"
            >
              {show ? t("reset.hide") : t("reset.show")}
            </button>
          </span>
          <input
            type={show ? "text" : "password"}
            required
            autoFocus
            minLength={MIN_LEN}
            autoComplete="new-password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className={inputCls}
          />
        </label>
        <label className="block">
          <span className="mb-1 block text-sm font-medium text-stone-700">{t("reset.confirm")}</span>
          <input
            type={show ? "text" : "password"}
            required
            autoComplete="new-password"
            value={confirm}
            onChange={(e) => setConfirm(e.target.value)}
            className={inputCls}
          />
        </label>
        <button type="submit" disabled={busy} className={primaryBtnCls}>
          {busy && <Spinner />} {t("reset.submit")}
        </button>
      </form>
    </AuthCard>
  );
}

export default function ResetPasswordPage() {
  return (
    <Suspense fallback={<PageLoading />}>
      <ResetForm />
    </Suspense>
  );
}
