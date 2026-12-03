// apps/web/src/app/forgot-password/page.tsx
"use client";

import { useState } from "react";
import { AuthCard, StatusIcon, inputCls, primaryBtnCls } from "@/components/auth/AuthCard";
import { ErrorBox, Spinner } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import { useI18n } from "@/lib/i18n";

export default function ForgotPasswordPage() {
  const { t } = useI18n();
  const [email, setEmail] = useState("");
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      // The API answers the same whether or not the account exists, so the page does too.
      await api.forgotPassword(email.trim());
      setSentTo(email.trim());
    } catch (err) {
      setError(err instanceof Error ? err.message : "Request failed");
    } finally {
      setBusy(false);
    }
  }

  if (sentTo) {
    return (
      <AuthCard title={t("forgot.sentTitle")} footer={{ href: "/login", label: t("forgot.backToLogin") }}>
        <StatusIcon tone="mail" />
        <p className="text-center text-sm leading-relaxed text-stone-600">{t("forgot.sentBody", { email: sentTo })}</p>
        <button
          type="button"
          onClick={() => setSentTo(null)}
          className="mt-5 w-full rounded-lg border border-stone-300 px-4 py-2 text-sm font-semibold text-stone-700 hover:bg-stone-50"
        >
          {t("forgot.again")}
        </button>
      </AuthCard>
    );
  }

  return (
    <AuthCard
      title={t("forgot.title")}
      subtitle={t("forgot.subtitle")}
      footer={{ href: "/login", label: t("forgot.backToLogin") }}
    >
      <form onSubmit={onSubmit} className="space-y-4">
        {error && <ErrorBox message={error} />}
        <label className="block">
          <span className="mb-1 block text-sm font-medium text-stone-700">{t("login.email")}</span>
          <input
            type="email"
            required
            autoFocus
            autoComplete="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className={inputCls}
          />
        </label>
        <button type="submit" disabled={busy} className={primaryBtnCls}>
          {busy && <Spinner />} {t("forgot.submit")}
        </button>
        <p className="text-center text-xs text-stone-400">{t("forgot.oauthHint")}</p>
      </form>
    </AuthCard>
  );
}
