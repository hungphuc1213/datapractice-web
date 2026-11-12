// apps/web/src/components/UserMenu.tsx
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { History, LogOut } from "lucide-react";
import { api } from "@/lib/api/client";
import { initials } from "@/lib/format";
import { clearUserCache, useUser } from "@/lib/useUser";

export function UserMenu() {
  const user = useUser();
  const router = useRouter();
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const close = (e: MouseEvent) => {
      if (ref.current && !ref.current.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener("mousedown", close);
    return () => document.removeEventListener("mousedown", close);
  }, []);

  if (!user) return <div className="h-8 w-28 animate-pulse rounded-full bg-slate-100" />;

  async function logout() {
    await api.logout().catch(() => undefined);
    clearUserCache();
    router.replace("/login");
  }

  return (
    <div ref={ref} className="relative">
      <button
        onClick={() => setOpen((v) => !v)}
        className="flex items-center gap-2 rounded-full px-2 py-1 text-sm font-medium text-slate-700 hover:bg-slate-100"
      >
        <span className="grid h-7 w-7 place-items-center rounded-full bg-fuchsia-500 text-[10px] font-semibold text-white">
          {initials(user.full_name, user.email)}
        </span>
        {user.full_name || user.email}
      </button>
      {open && (
        <div className="absolute right-0 z-30 mt-1 w-52 overflow-hidden rounded-lg border border-slate-200 bg-white py-1 text-sm shadow-lg">
          <div className="border-b border-slate-100 px-3 py-2 text-xs text-slate-500">{user.email}</div>
          <Link href="/submissions" className="flex items-center gap-2 px-3 py-2 hover:bg-slate-50">
            <History className="h-4 w-4" /> My submissions
          </Link>
          <button onClick={logout} className="flex w-full items-center gap-2 px-3 py-2 text-left hover:bg-slate-50">
            <LogOut className="h-4 w-4" /> Sign out
          </button>
        </div>
      )}
    </div>
  );
}
