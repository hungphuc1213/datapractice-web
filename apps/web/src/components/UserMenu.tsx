// apps/web/src/components/UserMenu.tsx
"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { Award, BarChart3, Crown, Landmark, LogOut, NotebookPen, Settings, UserRound } from "lucide-react";
import { api } from "@/lib/api/client";
import { initials } from "@/lib/format";
import { useI18n, type Key } from "@/lib/i18n";
import { clearUserCache, useUser } from "@/lib/useUser";
import { UserAvatar } from "@/components/profile/UserAvatar";

const ITEMS: { href: string; label: Key; icon: typeof UserRound }[] = [
  { href: "/profile", label: "menu.profile", icon: UserRound },
  { href: "/certificates", label: "menu.certificates", icon: Award },
  { href: "/notes", label: "menu.notes", icon: NotebookPen },
  { href: "/settings", label: "menu.settings", icon: Settings },
];

export function UserMenu({ dark = false }: { dark?: boolean }) {
  const user = useUser();
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const close = (e: MouseEvent) => {
      if (ref.current && !ref.current.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener("mousedown", close);
    return () => document.removeEventListener("mousedown", close);
  }, []);

  if (!user) return <div className={`h-8 w-28 animate-pulse rounded-full ${dark ? "bg-white/20" : "bg-stone-200"}`} />;

  async function logout() {
    await api.logout().catch(() => undefined);
    clearUserCache();
    window.location.href = "/"; // full reload: every component sees the guest state
  }

  return (
    <div ref={ref} className="relative">
      <button
        onClick={() => setOpen((v) => !v)}
        className={`flex items-center gap-2 rounded-full py-1 pl-1 pr-3 text-sm font-medium transition ${
          dark ? "text-white ring-1 ring-white/30 hover:bg-white/15" : "text-stone-700 ring-1 ring-stone-200 hover:bg-stone-100"
        }`}
      >
        {user.avatar_version ? (
          <UserAvatar user={user} className="h-7 w-7" />
        ) : (
          <span
            className={`grid h-7 w-7 place-items-center rounded-full text-[10px] font-bold ${
              dark ? "bg-white text-brand-700" : "bg-brand-gradient-diag text-white"
            }`}
          >
            {initials(user.full_name, user.email)}
          </span>
        )}
        <span className="hidden max-w-[9rem] truncate sm:inline">{user.full_name || user.email}</span>
        {user.has_premium && <Crown className="h-3.5 w-3.5 text-amber-300" />}
      </button>
      {open && (
        <div className="absolute right-0 z-30 mt-2 w-60 overflow-hidden rounded-xl border border-stone-200 bg-white py-1 text-sm text-stone-700 shadow-xl">
          <div className="border-b border-stone-100 px-3 py-2.5">
            <div className="truncate font-semibold text-stone-900">{user.full_name || user.email}</div>
            <div className="truncate text-xs text-stone-500">{user.email}</div>
            <div className="mt-1 flex items-center gap-1 text-xs font-semibold text-brand-700">
              {user.has_premium && <Crown className="h-3.5 w-3.5 text-amber-500" />}
              {t(user.has_premium ? "user.plan.premium" : "user.plan.free")}
            </div>
          </div>
          {!user.has_premium && (
            <Link
              href="/pricing"
              onClick={() => setOpen(false)}
              className="m-1.5 flex items-center gap-2 rounded-lg bg-brand-gradient px-3 py-2 font-semibold text-white hover:brightness-110"
            >
              <Crown className="h-4 w-4 text-amber-200" /> {t("user.upgrade")}
            </Link>
          )}
          {ITEMS.map((it) => (
            <Link
              key={it.href}
              href={it.href}
              onClick={() => setOpen(false)}
              className="flex items-center gap-2 px-3 py-2 hover:bg-brand-50 hover:text-brand-700"
            >
              <it.icon className="h-4 w-4" /> {t(it.label)}
            </Link>
          ))}
          {user.role === "admin" && (
            <Link
              href="/admin/analytics"
              onClick={() => setOpen(false)}
              className="flex items-center gap-2 px-3 py-2 hover:bg-brand-50 hover:text-brand-700"
            >
              <BarChart3 className="h-4 w-4" /> {t("menu.adminAnalytics")}
            </Link>
          )}
          {user.role === "admin" && (
            <Link
              href="/admin/payments"
              onClick={() => setOpen(false)}
              className="flex items-center gap-2 px-3 py-2 hover:bg-brand-50 hover:text-brand-700"
            >
              <Landmark className="h-4 w-4" /> {t("menu.adminPayments")}
            </Link>
          )}
          <div className="my-1 border-t border-stone-100" />
          <button onClick={logout} className="flex w-full items-center gap-2 px-3 py-2 text-left hover:bg-brand-50 hover:text-brand-700">
            <LogOut className="h-4 w-4" /> {t("user.signout")}
          </button>
        </div>
      )}
    </div>
  );
}
