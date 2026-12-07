// apps/web/src/components/AppFooter.tsx
// Site footer for the browse pages (catalog, course hubs). Links only to pages that exist in apps/web.
"use client";

import Link from "next/link";
import { BRAND } from "@/lib/format";
import { useI18n, type Key } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";
import { Logo } from "./Logo";

// `signedIn` links are personal pages: hidden for guests, who would only be sent to /login.
const COLUMNS: { title: Key; links: { href: string; label: Key; signedIn?: boolean }[] }[] = [
  {
    title: "foot.learn",
    links: [
      { href: "/courses", label: "nav.courses" },
      { href: "/courses/data-foundations", label: "foot.startHere" },
      { href: "/certificates", label: "foot.certificates", signedIn: true },
    ],
  },
  {
    title: "foot.practice",
    links: [
      { href: "/submissions", label: "nav.submissions", signedIn: true },
      { href: "/rankings", label: "nav.rankings" },
      { href: "/notes", label: "foot.notes", signedIn: true },
    ],
  },
  {
    title: "foot.community",
    links: [
      { href: "/discuss", label: "nav.discuss" },
      { href: "/pricing", label: "nav.store" },
      { href: "/discuss?category=bug", label: "foot.reportBug" },
      { href: "/about", label: "foot.about" },
      { href: "/privacy", label: "foot.privacy" },
      { href: "/data-deletion", label: "foot.dataDeletion" },
    ],
  },
];

export function AppFooter() {
  const { t } = useI18n();
  const user = useUser();
  return (
    <footer className="mt-16 border-t border-stone-200 print:hidden">
      <div className="page-container grid gap-8 py-10 md:grid-cols-[1.4fr_repeat(3,1fr)]">
        <div className="space-y-3">
          <Logo />
          <p className="max-w-xs text-sm leading-relaxed text-stone-500">{t("foot.tagline")}</p>
        </div>
        {COLUMNS.map((col) => (
          <nav key={col.title} aria-label={t(col.title)}>
            <h3 className="text-xs font-bold uppercase tracking-[0.18em] text-stone-400">{t(col.title)}</h3>
            <ul className="mt-3 space-y-2 text-sm">
              {col.links.filter((l) => !l.signedIn || user).map((l) => (
                <li key={l.href}>
                  <Link href={l.href} className="text-stone-600 hover:text-brand-700">
                    {t(l.label)}
                  </Link>
                </li>
              ))}
            </ul>
          </nav>
        ))}
      </div>
      <div className="border-t border-stone-200 py-4 text-center text-xs text-stone-400">
        © {new Date().getFullYear()} {BRAND}
      </div>
    </footer>
  );
}
