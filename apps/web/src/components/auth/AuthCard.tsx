// apps/web/src/components/auth/AuthCard.tsx
// Centered card shared by the forgot-password and reset-password pages (same look as /login).
import Link from "next/link";
import { Logo } from "@/components/Logo";

export const inputCls =
  "w-full rounded-lg border border-stone-300 bg-white px-3 py-2 text-sm outline-none focus:border-brand-500 focus:ring-2 focus:ring-brand-100";
export const primaryBtnCls =
  "flex w-full items-center justify-center gap-2 rounded-lg bg-brand-gradient px-4 py-2.5 text-sm font-semibold text-white shadow-sm shadow-brand-900/20 hover:brightness-110 disabled:opacity-60";

export function AuthCard({
  title,
  subtitle,
  footer,
  children,
}: {
  title: string;
  subtitle?: string;
  footer?: { href: string; label: string };
  children: React.ReactNode;
}) {
  return (
    <main className="grid min-h-screen place-items-center bg-stone-50 px-4 py-10">
      <div className="w-full max-w-sm rounded-2xl border border-stone-200 bg-white p-8 shadow-sm">
        <div className="mb-6 flex justify-center">
          <Logo />
        </div>
        <h1 className="mb-1 text-center text-lg font-semibold text-stone-900">{title}</h1>
        {subtitle && <p className="mb-6 text-center text-sm text-stone-500">{subtitle}</p>}
        {children}
        {footer && (
          <Link href={footer.href} className="mt-6 block text-center text-xs text-stone-500 hover:text-brand-700">
            ← {footer.label}
          </Link>
        )}
      </div>
    </main>
  );
}

export function StatusIcon({ tone }: { tone: "ok" | "warn" | "mail" }) {
  const styles = {
    ok: "bg-emerald-50 text-emerald-600",
    warn: "bg-amber-50 text-amber-600",
    mail: "bg-brand-50 text-brand-600",
  }[tone];
  const path = {
    ok: "M5 13l4 4L19 7",
    warn: "M12 9v4m0 4h.01M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z",
    mail: "M3 7l9 6 9-6M5 5h14a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z",
  }[tone];
  return (
    <div className={`mx-auto mb-4 grid h-12 w-12 place-items-center rounded-full ${styles}`}>
      <svg viewBox="0 0 24 24" className="h-6 w-6" fill="none" stroke="currentColor" strokeWidth={2} aria-hidden>
        <path strokeLinecap="round" strokeLinejoin="round" d={path} />
      </svg>
    </div>
  );
}
