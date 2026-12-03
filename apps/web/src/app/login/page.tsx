// apps/web/src/app/login/page.tsx
"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import { Logo } from "@/components/Logo";
import { ErrorBox, Spinner } from "@/components/ui/States";
import { PasswordInput } from "@/components/ui/PasswordInput";
import { api } from "@/lib/api/client";
import type { AuthProviders } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";
import { clearUserCache, useAuth } from "@/lib/useUser";

function safeNext(next: string | null): string {
  // Only same-site paths: never redirect to another origin after login.
  return next && next.startsWith("/") && !next.startsWith("//") ? next : "/courses";
}

function GoogleIcon() {
  return (
    <svg viewBox="0 0 24 24" className="h-5 w-5" aria-hidden>
      <path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5a5.6 5.6 0 0 1-2.4 3.6v3h3.9c2.3-2.1 3.5-5.2 3.5-8.8z" />
      <path fill="#34A853" d="M12 24c3.2 0 6-1.1 8-2.9l-3.9-3c-1.1.7-2.5 1.2-4.1 1.2-3.1 0-5.8-2.1-6.7-5H1.3v3.1A12 12 0 0 0 12 24z" />
      <path fill="#FBBC05" d="M5.3 14.3a7.2 7.2 0 0 1 0-4.6V6.6H1.3a12 12 0 0 0 0 10.8l4-3.1z" />
      <path fill="#EA4335" d="M12 4.8c1.8 0 3.3.6 4.6 1.8l3.4-3.4A12 12 0 0 0 1.3 6.6l4 3.1c.9-2.9 3.6-4.9 6.7-4.9z" />
    </svg>
  );
}

type OAuthProvider = keyof AuthProviders;

function GithubIcon() {
  return (
    <svg viewBox="0 0 24 24" className="h-5 w-5 fill-current" aria-hidden>
      <path d="M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.7-.3-5.5-1.3-5.5-6 0-1.2.5-2.3 1.3-3.1-.2-.4-.6-1.6.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.9 18.3 5.2 18.3 5.2c.6 1.6.2 2.8.1 3.2.8.8 1.3 1.9 1.3 3.1 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .3" />
    </svg>
  );
}

function LoginForm() {
  const router = useRouter();
  const params = useSearchParams();
  const { t } = useI18n();
  const { user, ready } = useAuth();
  const next = safeNext(params.get("next"));
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [providers, setProviders] = useState<AuthProviders | null>(null);
  const oauthError = params.get("error");

  useEffect(() => {
    if (ready && user) router.replace(next); // already signed in
  }, [ready, user, next, router]);

  useEffect(() => {
    api.providers().then(setProviders).catch(() => setProviders({ google: false, github: false }));
  }, []);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      await api.login(email, password);
      clearUserCache();
      window.location.href = next; // full reload so every component sees the new session
    } catch (err) {
      setError(err instanceof Error ? err.message : "Sign in failed");
      setBusy(false);
    }
  }

  const oauthHref = (p: OAuthProvider) => `/api/auth/oauth/${p}/start?next=${encodeURIComponent(next)}`;
  const OAuthButton = ({ p, icon, label }: { p: OAuthProvider; icon: React.ReactNode; label: Key }) => {
    const on = providers?.[p];
    const cls =
      "flex w-full items-center justify-center gap-3 rounded-lg border border-stone-300 bg-white px-4 py-2.5 text-sm font-semibold text-stone-700 transition";
    return on ? (
      <a href={oauthHref(p)} className={`${cls} hover:bg-stone-50`}>
        {icon} {t(label)}
      </a>
    ) : (
      <span className={`${cls} cursor-not-allowed opacity-50`} title={t("login.notConfigured")}>
        {icon} {t(label)}
      </span>
    );
  };

  const errKey = oauthError ? (`login.error.${oauthError}` as Key) : null;
  return (
    <div className="space-y-4">
      {errKey && <ErrorBox message={t(errKey) || t("login.error.oauth_failed")} />}
      <div className="space-y-2">
        <OAuthButton p="google" icon={<GoogleIcon />} label="login.google" />
        <OAuthButton p="github" icon={<GithubIcon />} label="login.github" />
        <p className="pt-1 text-center text-[11px] text-stone-400">
          {t("login.privacyNote")}{" "}
          <Link href="/privacy" className="underline hover:text-brand-700">
            {t("login.privacy")}
          </Link>
        </p>
      </div>
      <div className="flex items-center gap-3 text-xs text-stone-400">
        <span className="h-px flex-1 bg-stone-200" /> {t("login.or")} <span className="h-px flex-1 bg-stone-200" />
      </div>
      <form onSubmit={onSubmit} className="space-y-4">
        {error && <ErrorBox message={error} />}
        <label className="block">
          <span className="mb-1 block text-sm font-medium text-stone-700">{t("login.email")}</span>
          <input
            type="email"
            required
            autoComplete="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            className="w-full rounded-lg border border-stone-300 bg-white px-3 py-2 text-sm outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-100"
          />
        </label>
        <label className="block">
          <span className="mb-1 flex items-center justify-between text-sm font-medium text-stone-700">
            {t("login.password")}
            <Link href="/forgot-password" className="text-xs font-medium text-brand-700 hover:underline">
              {t("login.forgot")}
            </Link>
          </span>
          <PasswordInput
            required
            autoComplete="current-password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className="w-full rounded-lg border border-stone-300 bg-white px-3 py-2 text-sm outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-100"
          />
        </label>
        <button
          type="submit"
          disabled={busy}
          className="flex w-full items-center justify-center gap-2 rounded-lg bg-brand-gradient px-4 py-2.5 text-sm font-semibold text-white shadow-sm shadow-brand-900/20 hover:brightness-110 disabled:opacity-60"
        >
          {busy && <Spinner />} {t("login.submit")}
        </button>
      </form>
    </div>
  );
}

function LoginCard() {
  const { t } = useI18n();
  return (
    <main className="grid min-h-screen place-items-center bg-stone-50 px-4 py-10">
      <div className="w-full max-w-sm rounded-2xl border border-stone-200 bg-white p-8 shadow-sm">
        <div className="mb-6 flex justify-center">
          <Logo />
        </div>
        <h1 className="mb-1 text-center text-lg font-semibold text-stone-900">{t("login.title")}</h1>
        <p className="mb-6 text-center text-sm text-stone-500">{t("login.subtitle")}</p>
        <Suspense>
          <LoginForm />
        </Suspense>
        <Link href="/courses" className="mt-6 block text-center text-xs text-stone-500 hover:text-brand-700">
          ← {t("login.back")}
        </Link>
      </div>
    </main>
  );
}

export default function LoginPage() {
  return <LoginCard />;
}
