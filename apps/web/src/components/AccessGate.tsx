// apps/web/src/components/AccessGate.tsx
// "Sign in" / "Upgrade to Premium" dialog shown when a guest or a free learner tries to solve a locked problem.
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { Crown, LogIn, X } from "lucide-react";
import { useI18n } from "@/lib/i18n";

export type GateReason = "login" | "premium";
type Gate = { reason: GateReason; next?: string } | null;

const GateContext = createContext<(reason: GateReason, next?: string) => void>(() => undefined);

export function GateProvider({ children }: { children: React.ReactNode }) {
  const [gate, setGate] = useState<Gate>(null);
  const open = useCallback((reason: GateReason, next?: string) => setGate({ reason, next }), []);
  return (
    <GateContext.Provider value={open}>
      {children}
      {gate && <AccessGateDialog reason={gate.reason} next={gate.next} onClose={() => setGate(null)} />}
    </GateContext.Provider>
  );
}

/** openGate("login" | "premium", nextPathAfterSignIn?) */
export function useGate() {
  return useContext(GateContext);
}

export function AccessGateDialog({
  reason,
  next,
  onClose,
}: {
  reason: GateReason;
  next?: string;
  onClose?: () => void;
}) {
  const { t } = useI18n();
  const pathname = usePathname();
  useEffect(() => {
    if (!onClose) return;
    const esc = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", esc);
    return () => window.removeEventListener("keydown", esc);
  }, [onClose]);
  const login = reason === "login";
  const target = login ? `/login?next=${encodeURIComponent(next ?? pathname)}` : "/pricing";

  return (
    <div className="fixed inset-0 z-50 grid place-items-center bg-stone-900/50 p-4 backdrop-blur-sm" onClick={onClose}>
      <div
        role="dialog"
        aria-modal="true"
        onClick={(e) => e.stopPropagation()}
        className="relative w-full max-w-md overflow-hidden rounded-3xl bg-white text-center shadow-2xl"
      >
        <div className="bg-brand-gradient-diag px-6 pb-10 pt-8 text-white">
          <span className="mx-auto grid h-14 w-14 place-items-center rounded-2xl bg-white/15 ring-1 ring-white/30">
            {login ? <LogIn className="h-7 w-7" /> : <Crown className="h-7 w-7" />}
          </span>
        </div>
        {onClose && (
          <button onClick={onClose} className="absolute right-3 top-3 text-white/80 hover:text-white" aria-label="Close">
            <X className="h-5 w-5" />
          </button>
        )}
        <div className="-mt-5 rounded-t-3xl bg-white px-7 pb-7 pt-6">
          <h2 className="text-xl font-extrabold text-stone-900">{t(login ? "gate.login.title" : "gate.premium.title")}</h2>
          <p className="mt-2 text-sm leading-relaxed text-stone-500">{t(login ? "gate.login.body" : "gate.premium.body")}</p>
          <div className="mt-6 flex flex-col gap-2">
            <Link
              href={target}
              onClick={onClose}
              className="rounded-xl bg-brand-gradient px-4 py-2.5 text-sm font-semibold text-white shadow-sm hover:brightness-110"
            >
              {t(login ? "gate.login.cta" : "gate.premium.cta")}
            </Link>
            {onClose ? (
              <button onClick={onClose} className="rounded-xl px-4 py-2 text-sm font-medium text-stone-500 hover:bg-stone-100">
                {t("gate.later")}
              </button>
            ) : (
              <Link href="/courses" className="rounded-xl px-4 py-2 text-sm font-medium text-stone-500 hover:bg-stone-100">
                {t("login.back")}
              </Link>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
