// apps/web/src/app/settings/page.tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { Check, Crown, KeyRound, Palette, UserRound } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import { useI18n, type Lang } from "@/lib/i18n";
import { useTheme } from "@/lib/theme";
import { publicName, formatDate } from "@/lib/format";
import { setCachedUser, useAuth } from "@/lib/useUser";

function Card({ icon: Icon, title, children }: { icon: typeof UserRound; title: string; children: React.ReactNode }) {
  return (
    <section className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm">
      <h2 className="mb-4 flex items-center gap-2 font-bold text-stone-900">
        <Icon className="h-4 w-4 text-brand-600" /> {title}
      </h2>
      {children}
    </section>
  );
}

const INPUT =
  "w-full rounded-lg border border-stone-300 bg-white px-3 py-2 text-sm outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-100";

export default function SettingsPage() {
  const { t, lang, setLang } = useI18n();
  const { theme, toggle } = useTheme();
  const { user } = useAuth();
  const [name, setName] = useState("");
  const [display, setDisplay] = useState("");
  const [nameState, setNameState] = useState<"idle" | "busy" | "saved">("idle");
  const [nameError, setNameError] = useState<string | null>(null);
  const [current, setCurrent] = useState("");
  const [next, setNext] = useState("");
  const [pwState, setPwState] = useState<"idle" | "busy" | "saved">("idle");
  const [pwError, setPwError] = useState<string | null>(null);

  useEffect(() => {
    if (user) {
      setName(user.full_name);
      setDisplay(user.display_name);
    }
  }, [user]);

  if (!user) {
    return (
      <>
        <AppHeader />
        <main className="page-container">
          <PageLoading />
        </main>
      </>
    );
  }

  const saveName = async (e: React.FormEvent) => {
    e.preventDefault();
    setNameState("busy");
    setNameError(null);
    try {
      setCachedUser(await api.updateMe(name.trim(), display.trim()));
      setNameState("saved");
    } catch (err) {
      setNameError(err instanceof ApiError ? err.message : t("settings.saveError"));
      setNameState("idle");
    }
  };

  const changePassword = async (e: React.FormEvent) => {
    e.preventDefault();
    setPwState("busy");
    setPwError(null);
    try {
      await api.changePassword(current, next);
      setCurrent("");
      setNext("");
      setPwState("saved");
    } catch (err) {
      setPwError(err instanceof ApiError ? err.message : t("settings.pwError"));
      setPwState("idle");
    }
  };

  return (
    <>
      <AppHeader />
      <main className="page-container space-y-5 py-10">
        <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("settings.title")}</h1>

        <Card icon={UserRound} title={t("settings.profile")}>
          <form onSubmit={saveName} className="space-y-3">
            <label className="block">
              <span className="mb-1 block text-sm font-medium text-stone-700">{t("settings.name")}</span>
              <input value={name} onChange={(e) => setName(e.target.value)} maxLength={120} required className={INPUT} />
            </label>
            <label className="block">
              <span className="mb-1 block text-sm font-medium text-stone-700">{t("settings.displayName")}</span>
              <input value={display} onChange={(e) => setDisplay(e.target.value)} maxLength={40} placeholder={publicName(name)} className={INPUT} />
              <span className="mt-1 block text-xs text-stone-500">
                {t("name.preview")} <b>{publicName(name, display)}</b>
              </span>
            </label>
            <label className="block">
              <span className="mb-1 block text-sm font-medium text-stone-700">{t("settings.email")}</span>
              <input value={user.email} disabled className={clsx(INPUT, "cursor-not-allowed opacity-60")} />
            </label>
            {nameError && <ErrorBox message={nameError} />}
            <button
              disabled={nameState === "busy" || !name.trim() || (name.trim() === user.full_name && display.trim() === user.display_name)}
              className="flex items-center gap-2 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-50"
            >
              {nameState === "busy" && <Spinner />}
              {nameState === "saved" ? (
                <>
                  <Check className="h-4 w-4" /> {t("settings.saved")}
                </>
              ) : (
                t("settings.save")
              )}
            </button>
          </form>
        </Card>

        <Card icon={KeyRound} title={t("settings.password")}>
          {user.has_password ? (
            <form onSubmit={changePassword} className="space-y-3">
              <input
                type="password"
                value={current}
                onChange={(e) => setCurrent(e.target.value)}
                placeholder={t("settings.current")}
                autoComplete="current-password"
                required
                className={INPUT}
              />
              <input
                type="password"
                value={next}
                onChange={(e) => setNext(e.target.value)}
                placeholder={t("settings.new")}
                autoComplete="new-password"
                minLength={8}
                required
                className={INPUT}
              />
              {pwError && <ErrorBox message={pwError} />}
              <button
                disabled={pwState === "busy" || next.length < 8 || !current}
                className="flex items-center gap-2 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-50"
              >
                {pwState === "busy" && <Spinner />}
                {pwState === "saved" ? (
                  <>
                    <Check className="h-4 w-4" /> {t("settings.saved")}
                  </>
                ) : (
                  t("settings.change")
                )}
              </button>
            </form>
          ) : (
            <p className="text-sm text-stone-500">{t("settings.oauth")}</p>
          )}
        </Card>

        <Card icon={Palette} title={t("settings.prefs")}>
          <div className="grid gap-4 sm:grid-cols-2">
            <div>
              <div className="mb-1.5 text-sm font-medium text-stone-700">{t("settings.language")}</div>
              <div className="inline-flex rounded-xl bg-stone-100 p-1">
                {(
                  [
                    ["en", "English"],
                    ["vi", "Tiếng Việt"],
                  ] as [Lang, string][]
                ).map(([id, label]) => (
                  <button
                    key={id}
                    onClick={() => setLang(id)}
                    className={clsx(
                      "rounded-lg px-4 py-1.5 text-sm font-medium",
                      lang === id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500",
                    )}
                  >
                    {label}
                  </button>
                ))}
              </div>
            </div>
            <div>
              <div className="mb-1.5 text-sm font-medium text-stone-700">{t("settings.theme")}</div>
              <div className="inline-flex rounded-xl bg-stone-100 p-1">
                {(["light", "dark"] as const).map((id) => (
                  <button
                    key={id}
                    onClick={() => theme !== id && toggle()}
                    className={clsx(
                      "rounded-lg px-4 py-1.5 text-sm font-medium",
                      theme === id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500",
                    )}
                  >
                    {t(id === "light" ? "settings.light" : "settings.dark")}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </Card>

        <Card icon={Crown} title={t("settings.plan")}>
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="text-sm text-stone-700">
              <b>{t(user.has_premium ? "user.plan.premium" : "user.plan.free")}</b>
              {user.has_premium && user.plan === "premium" && (
                <span className="ml-2 text-stone-500">
                  {t("settings.premiumUntil")}{" "}
                  {user.premium_until ? formatDate(user.premium_until) : t("settings.noExpiry")}
                </span>
              )}
            </div>
            {!user.has_premium && (
              <Link href="/pricing" className="rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white">
                {t("user.upgrade")}
              </Link>
            )}
          </div>
        </Card>
      </main>
    </>
  );
}
