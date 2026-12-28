// apps/web/src/components/legal/LegalPage.tsx
// Shared layout for /privacy and /data-deletion (linked from the Google / GitHub sign-in app settings).
"use client";

import Link from "next/link";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { BRAND } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

/** Contact address shown on the legal pages: set NEXT_PUBLIC_CONTACT_EMAIL on Vercel / in apps/web/.env.local. */
// The center's support address (owner request 2026-12-28) unless NEXT_PUBLIC_CONTACT_EMAIL overrides it. Without it
// the pricing FAQ said "email the center" but showed no address.
export const CONTACT_EMAIL = process.env.NEXT_PUBLIC_CONTACT_EMAIL || "support@datawithly.com";

export type Section = { h: string; p: string[]; ul?: string[] };

/** Private channel for security reports (NEXT_PUBLIC_SECURITY_EMAIL, falls back to the contact email). */
export const SECURITY_EMAIL = process.env.NEXT_PUBLIC_SECURITY_EMAIL ?? CONTACT_EMAIL;

export function Contact() {
  const { lang } = useI18n();
  return CONTACT_EMAIL ? (
    <a href={`mailto:${CONTACT_EMAIL}`} className="font-semibold text-brand-700 underline">
      {CONTACT_EMAIL}
    </a>
  ) : (
    <Link href="/discuss?category=bug" className="font-semibold text-brand-700 underline">
      {lang === "vi" ? "mục Thảo luận" : "the Discuss board"}
    </Link>
  );
}

export function SecurityContact() {
  const { lang } = useI18n();
  return SECURITY_EMAIL ? (
    <a href={`mailto:${SECURITY_EMAIL}?subject=${encodeURIComponent("[Security] ")}`} className="font-semibold text-brand-700 underline">
      {SECURITY_EMAIL}
    </a>
  ) : (
    <span className="font-semibold text-stone-700">{lang === "vi" ? "(chưa cấu hình email bảo mật)" : "(security email not configured)"}</span>
  );
}

export function LegalPage({ title, updated, intro, sections, children }: {
  title: string;
  updated: string;
  intro: string;
  sections: Section[];
  children?: React.ReactNode;
}) {
  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <p className="text-xs font-bold uppercase tracking-[0.2em] text-brand-600">{BRAND}</p>
        <h1 className="mt-1 text-3xl font-extrabold tracking-tight text-stone-900">{title}</h1>
        <p className="mt-1 text-xs text-stone-400">{updated}</p>
        <p className="mt-5 leading-relaxed text-stone-600">{intro}</p>
        {sections.map((s, i) => (
          // #section-2 = what we collect (linked from the consent screen).
          <section key={s.h} id={`section-${i + 1}`} className="mt-8 scroll-mt-24">
            <h2 className="text-lg font-bold text-stone-900">{s.h}</h2>
            {s.p.map((x) => (
              <p key={x} className="mt-2 leading-relaxed text-stone-600">
                {x}
              </p>
            ))}
            {s.ul && (
              <ul className="mt-2 list-disc space-y-1.5 pl-5 leading-relaxed text-stone-600">
                {s.ul.map((x) => (
                  <li key={x}>{x}</li>
                ))}
              </ul>
            )}
          </section>
        ))}
        {children}
      </main>
      <AppFooter />
    </>
  );
}
