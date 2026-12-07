// apps/web/src/components/ui/States.tsx
"use client";

import Link from "next/link";
import { AlertTriangle, Loader2, type LucideIcon } from "lucide-react";
import { useI18n } from "@/lib/i18n";

export function Spinner({ className = "h-4 w-4" }: { className?: string }) {
  return <Loader2 className={`${className} animate-spin`} />;
}

export function PageLoading() {
  const { t } = useI18n();
  return (
    <div className="flex items-center gap-2 py-16 text-sm text-stone-500">
      <Spinner /> {t("ui.loading")}
    </div>
  );
}

export function ErrorBox({ message }: { message: string }) {
  return (
    <div className="flex items-start gap-2 rounded-lg border border-rose-200 bg-rose-50 px-4 py-3 text-sm text-rose-700">
      <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" />
      <span>{message}</span>
    </div>
  );
}

/**
 * Empty list (UI review 2026-12-07): an icon in soft brand rings, a short title, one line of help and at most one
 * action, instead of a bare grey sentence.
 */
export function EmptyState({
  icon: Icon,
  title,
  body,
  cta,
}: {
  icon: LucideIcon;
  title: string;
  body: string;
  cta?: { label: string; href: string };
}) {
  return (
    <div className="flex flex-col items-center rounded-2xl border border-dashed border-stone-300 bg-white px-6 py-12 text-center">
      <span className="grid h-24 w-24 place-items-center rounded-full bg-brand-50/70" aria-hidden="true">
        <span className="grid h-16 w-16 place-items-center rounded-full bg-brand-100/80">
          <span className="grid h-11 w-11 place-items-center rounded-full bg-brand-gradient-diag text-white shadow-md shadow-brand-900/20">
            <Icon className="h-5 w-5" />
          </span>
        </span>
      </span>
      <p className="mt-5 text-base font-bold text-stone-900">{title}</p>
      <p className="mt-1.5 max-w-sm text-sm leading-relaxed text-stone-500">{body}</p>
      {cta && (
        <Link href={cta.href} className="mt-5 inline-block rounded-xl bg-brand-gradient px-5 py-2.5 text-sm font-semibold text-white shadow-sm hover:brightness-110">
          {cta.label}
        </Link>
      )}
    </div>
  );
}
