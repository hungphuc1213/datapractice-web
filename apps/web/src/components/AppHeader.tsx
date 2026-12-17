// apps/web/src/components/AppHeader.tsx
"use client";

import Link from "next/link";
import { BookOpen, ListChecks, MessageSquare, ShoppingBag, Trophy, type LucideIcon } from "lucide-react";
import { usePathname } from "next/navigation";
import { useI18n, type Key } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";
import { HeaderActions } from "./header/HeaderActions";
import { Logo } from "./Logo";
import { NamePrompt } from "./NamePrompt";

const NAV: { href: string; label: Key; icon: LucideIcon; also?: string[]; signedIn?: boolean }[] = [
  { href: "/", label: "nav.courses", icon: BookOpen, also: ["/courses", "/problems", "/lessons"] },
  // Guests have no submissions: the link only bounced them to /login (UI review 2026-12-07).
  { href: "/submissions", label: "nav.submissions", icon: ListChecks, signedIn: true },
  { href: "/rankings", label: "nav.rankings", icon: Trophy },
  { href: "/discuss", label: "nav.discuss", icon: MessageSquare },
  { href: "/pricing", label: "nav.store", icon: ShoppingBag, also: ["/store"] },
];

/** Header of the site pages (courses, submissions, rankings, discuss, store). The workspace has its own bar. */
export function AppHeader() {
  const pathname = usePathname();
  const { t } = useI18n();
  const user = useUser();
  const nav = NAV.filter((item) => !item.signedIn || user);
  return (
    <header className="sticky top-0 z-20 bg-brand-gradient print:hidden text-white shadow-md shadow-brand-900/20">
      <div className="page-container flex h-14 items-center justify-between gap-2 sm:gap-4">
        <div className="flex min-w-0 items-center gap-4 xl:gap-8">
          <Logo dark compact className="h-7 sm:h-8" />
          <nav className="hidden shrink-0 gap-0.5 text-sm font-medium lg:flex">
            {nav.map((item) => {
              const active = [item.href, ...(item.also ?? [])].some((h) => (h === "/" ? pathname === "/" : pathname.startsWith(h)));
              return (
                <Link key={item.href} href={item.href} data-active={active} className="nav-link whitespace-nowrap px-3 py-1.5">
                  {t(item.label)}
                </Link>
              );
            })}
          </nav>
        </div>
        <HeaderActions />
      </div>
      <NamePrompt />
      {/* Below lg the top nav is hidden, so phones and tablets get a bottom tab bar (thumb-reachable). */}
      <nav className={`mobile-tabbar fixed inset-x-0 bottom-0 z-30 grid ${nav.length === 5 ? "grid-cols-5" : "grid-cols-4"} border-t border-stone-200 bg-white/95 pb-[env(safe-area-inset-bottom)] text-stone-500 backdrop-blur lg:hidden`}>
        {nav.map((item) => {
          const active = [item.href, ...(item.also ?? [])].some((h) => (h === "/" ? pathname === "/" : pathname.startsWith(h)));
          const Icon = item.icon;
          return (
            <Link
              key={item.href}
              href={item.href}
              aria-current={active ? "page" : undefined}
              className={`flex h-14 flex-col items-center justify-center gap-0.5 text-[10.5px] font-semibold ${active ? "text-brand-600" : "hover:text-stone-800"}`}
            >
              <Icon className="h-5 w-5" aria-hidden="true" />
              <span className="max-w-full truncate px-1">{t(item.label)}</span>
            </Link>
          );
        })}
      </nav>
    </header>
  );
}
