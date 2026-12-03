// apps/web/src/components/header/HeaderActions.tsx
// Right side of the gradient header: search, language, theme, notifications, then the account menu.
"use client";

import Link from "next/link";
import { safeInternalPath } from "@/lib/safeUrl";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useRef, useState } from "react";
import { Bell, Check, Globe, Megaphone, MessageCircle, Moon, Search, Sun } from "lucide-react";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { NotificationList } from "@/lib/api/models";
import { timeAgo } from "@/lib/format";
import { useI18n, type Lang } from "@/lib/i18n";
import { useTheme } from "@/lib/theme";
import { useAuth } from "@/lib/useUser";
import { UserMenu } from "../UserMenu";
import { HeaderSearch, type HeaderSearchHandle } from "./SearchDialog";

const ICON_BTN =
  "relative grid h-9 w-8 place-items-center sm:w-9 rounded-full text-white/85 transition hover:bg-white/15 hover:text-white";

function useClickOutside(onOutside: () => void) {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const fn = (e: MouseEvent) => ref.current && !ref.current.contains(e.target as Node) && onOutside();
    document.addEventListener("mousedown", fn);
    return () => document.removeEventListener("mousedown", fn);
  }, [onOutside]);
  return ref;
}

function LanguageMenu() {
  const { lang, setLang, t } = useI18n();
  const [open, setOpen] = useState(false);
  const ref = useClickOutside(useCallback(() => setOpen(false), []));
  const options: { id: Lang; label: string; short: string }[] = [
    { id: "en", label: "English", short: "EN" },
    { id: "vi", label: "Tiếng Việt", short: "VI" },
  ];
  return (
    <div ref={ref} className="relative">
      <button onClick={() => setOpen((v) => !v)} className={ICON_BTN} title={t("header.language")} aria-label={t("header.language")}>
        <Globe className="h-[18px] w-[18px]" />
        <span className="header-chip absolute -bottom-0.5 -right-0.5 rounded px-1 text-[8px] font-bold leading-3">
          {lang.toUpperCase()}
        </span>
      </button>
      {open && (
        <div className="absolute right-0 z-30 mt-2 w-44 overflow-hidden rounded-xl border border-stone-200 bg-white py-1 text-sm text-stone-700 shadow-xl">
          {options.map((o) => (
            <button
              key={o.id}
              onClick={() => {
                setLang(o.id);
                setOpen(false);
              }}
              className="flex w-full items-center gap-2 px-3 py-2 text-left hover:bg-brand-50"
            >
              <span className="w-6 text-xs font-bold text-stone-400">{o.short}</span>
              {o.label}
              {lang === o.id && <Check className="ml-auto h-4 w-4 text-brand-600" />}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}

function ThemeToggle() {
  const { theme, toggle } = useTheme();
  const { t } = useI18n();
  const label = t(theme === "dark" ? "header.theme.light" : "header.theme.dark");
  return (
    <button onClick={toggle} className={ICON_BTN} title={label} aria-label={label}>
      {theme === "dark" ? <Sun className="h-[18px] w-[18px]" /> : <Moon className="h-[18px] w-[18px]" />}
    </button>
  );
}

function NotificationBell({ signedIn }: { signedIn: boolean }) {
  const { t } = useI18n();
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const [data, setData] = useState<NotificationList | null>(null);
  const ref = useClickOutside(useCallback(() => setOpen(false), []));

  const refresh = useCallback(() => {
    if (signedIn) api.notifications().then(setData).catch(() => undefined);
  }, [signedIn]);

  useEffect(() => {
    refresh();
    if (!signedIn) return;
    const id = window.setInterval(refresh, 60_000); // light polling: new announcements / replies
    return () => window.clearInterval(id);
  }, [refresh, signedIn]);

  const openItem = async (id: number, link: string | null, read: boolean) => {
    if (!read) await api.readNotification(id).catch(() => undefined);
    setOpen(false);
    refresh();
    const path = safeInternalPath(link); // notification links are same-site paths only
    if (path) router.push(path);
  };

  const readAll = async () => {
    await api.readAllNotifications().catch(() => undefined);
    refresh();
  };

  const unread = data?.unread ?? 0;
  return (
    <div ref={ref} className="relative">
      <button
        onClick={() => {
          setOpen((v) => !v);
          refresh();
        }}
        className={ICON_BTN}
        title={t("header.notifications")}
        aria-label={t("header.notifications")}
      >
        <Bell className="h-[18px] w-[18px]" />
        {unread > 0 && (
          <span className="absolute -right-0.5 -top-0.5 grid h-4 min-w-4 place-items-center rounded-full bg-amber-400 px-1 text-[10px] font-bold text-stone-900">
            {unread > 9 ? "9+" : unread}
          </span>
        )}
      </button>
      {open && (
        <div className="absolute right-0 z-30 mt-2 w-80 overflow-hidden rounded-xl border border-stone-200 bg-white text-sm text-stone-700 shadow-xl">
          <div className="flex items-center justify-between border-b border-stone-100 px-4 py-2.5">
            <span className="font-semibold text-stone-900">{t("header.notifications")}</span>
            {signedIn && unread > 0 && (
              <button onClick={readAll} className="text-xs font-medium text-brand-700 hover:underline">
                {t("notif.readAll")}
              </button>
            )}
          </div>
          {!signedIn ? (
            <div className="p-4 text-center">
              <p className="text-sm text-stone-500">{t("notif.guest")}</p>
              <Link href="/login" className="mt-3 inline-block rounded-lg bg-brand-gradient px-4 py-1.5 text-xs font-semibold text-white">
                {t("header.signin")}
              </Link>
            </div>
          ) : !data || data.items.length === 0 ? (
            <p className="p-6 text-center text-sm text-stone-400">{t("notif.empty")}</p>
          ) : (
            <ul className="max-h-96 divide-y divide-stone-100 overflow-y-auto">
              {data.items.map((n) => (
                <li key={n.id}>
                  <button
                    onClick={() => openItem(n.id, n.link, n.read)}
                    className={clsx("flex w-full gap-3 px-4 py-3 text-left hover:bg-stone-50", !n.read && "bg-brand-50/60")}
                  >
                    <span className="mt-0.5 grid h-7 w-7 shrink-0 place-items-center rounded-full bg-brand-100 text-brand-700">
                      {n.kind === "announcement" ? <Megaphone className="h-3.5 w-3.5" /> : <MessageCircle className="h-3.5 w-3.5" />}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className={clsx("block text-sm text-stone-800", !n.read && "font-semibold")}>{n.title}</span>
                      {n.body && <span className="mt-0.5 block truncate text-xs text-stone-500">{n.body}</span>}
                      <span className="mt-1 block text-[11px] text-stone-400">{timeAgo(n.created_at, t)}</span>
                    </span>
                    {!n.read && <span className="mt-2 h-2 w-2 shrink-0 rounded-full bg-brand-500" />}
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </div>
  );
}

/** `inlineSearch={false}`: search stays an icon that opens a field under the bar (the solving workspace has no room).
 * The inline box only from 1280px: at 1024px it overlapped the nav ("Pricing" over "Search", UI audit). */
export function HeaderActions({ inlineSearch = true }: { inlineSearch?: boolean } = {}) {
  const { t } = useI18n();
  const { user, ready } = useAuth();
  const [searching, setSearching] = useState(false); // phones: search field opens under the header
  const search = useRef<HeaderSearchHandle>(null);

  useEffect(() => {
    // Ctrl/Cmd+K still jumps to the search box (no on-screen hint any more).
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        if (inlineSearch && window.matchMedia("(min-width: 1280px)").matches) search.current?.focus();
        else setSearching(true);
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [inlineSearch]);

  return (
    <div className="flex flex-none items-center gap-0.5 sm:gap-1">
      {inlineSearch && (
        <div className="mr-1 hidden xl:block">
          <HeaderSearch ref={search} />
        </div>
      )}
      <button onClick={() => setSearching((v) => !v)} className={clsx(ICON_BTN, inlineSearch && "xl:hidden")} aria-label={t("header.search")} aria-expanded={searching}>
        <Search className="h-[18px] w-[18px]" />
      </button>
      <LanguageMenu />
      <ThemeToggle />
      <NotificationBell signedIn={Boolean(user)} />
      <span className="mx-1 hidden h-5 w-px bg-white/25 min-[380px]:block" />
      {!ready ? (
        <div className="h-8 w-24 animate-pulse rounded-full bg-white/20" />
      ) : user ? (
        <UserMenu dark />
      ) : (
        <Link
          href="/login"
          className="header-signin whitespace-nowrap rounded-full px-3 py-1.5 sm:px-4 text-sm font-semibold shadow-sm transition"
        >
          {t("header.signin")}
        </Link>
      )}
      {searching && (
        <div className={clsx("absolute inset-x-0 top-full z-40 border-b border-stone-200 bg-white p-3 shadow-lg", inlineSearch && "xl:hidden")}>
          <HeaderSearch variant="bar" autoFocus onDone={() => setSearching(false)} />
        </div>
      )}
    </div>
  );
}
