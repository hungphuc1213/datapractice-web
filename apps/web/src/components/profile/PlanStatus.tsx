// apps/web/src/components/profile/PlanStatus.tsx
// The learner's plan in detail (owner request 2026-12-15): which Premium package was bought, when it started,
// the exact end date with the days left, a renew button from 7 days before the end, and the paid orders.
// Access itself is checked by the API on every request (services/access.has_premium); this only shows it.
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { AlertTriangle, Crown } from "lucide-react";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { PaymentOrder, User } from "@/lib/api/models";
import { formatDate } from "@/lib/format";

const DAY = 86_400_000;

const TEXT = {
  vi: {
    free: "Gói Miễn phí",
    premium: "Premium",
    package: (m: number) => `Gói ${m} tháng`,
    noEnd: "không giới hạn thời gian",
    started: "Kích hoạt",
    ends: "Hết hạn",
    left: (n: number) => (n <= 0 ? "hết hạn hôm nay" : `còn ${n} ngày`),
    soon: (d: string) => `Premium sẽ hết hạn ngày ${d}. Gia hạn trước hạn: thời gian mới được cộng nối tiếp, không mất ngày nào.`,
    ended: (d: string) => `Premium đã hết hạn ngày ${d}. Tiến độ và bài đã giải vẫn được giữ nguyên.`,
    renew: "Gia hạn Premium",
    upgrade: "Nâng cấp Premium",
    history: "Lịch sử thanh toán",
    order: (m: number, code: string) => `Premium ${m} tháng · ${code}`,
  },
  en: {
    free: "Free plan",
    premium: "Premium",
    package: (m: number) => `${m}-month package`,
    noEnd: "no end date",
    started: "Started",
    ends: "Ends",
    left: (n: number) => (n <= 0 ? "ends today" : `${n} days left`),
    soon: (d: string) => `Premium ends on ${d}. Renew before then and the new months are added after that date.`,
    ended: (d: string) => `Premium ended on ${d}. Your progress and solved problems are kept.`,
    renew: "Renew Premium",
    upgrade: "Upgrade to Premium",
    history: "Payment history",
    order: (m: number, code: string) => `Premium ${m} months · ${code}`,
  },
};

export function PlanStatus({ user, lang }: { user: User; lang: string }) {
  const T = lang === "vi" ? TEXT.vi : TEXT.en;
  const [orders, setOrders] = useState<PaymentOrder[] | null>(null);
  useEffect(() => {
    if (user.role === "admin") return;
    api.myOrders().then(setOrders).catch(() => setOrders([]));
  }, [user.id, user.role]);

  const paid = (orders ?? []).filter((o) => o.status === "paid").sort((a, b) => (b.decided_at ?? "").localeCompare(a.decided_at ?? ""));
  const last = paid[0];
  const until = user.premium_until ? new Date(user.premium_until) : null;
  const daysLeft = until ? Math.ceil((until.getTime() - Date.now()) / DAY) : null;
  const ended = !user.has_premium && until !== null && paid.length > 0;
  const soon = user.has_premium && daysLeft !== null && daysLeft <= 7;
  // Progress of the current package: from its activation to the end date.
  const start = last?.decided_at ? new Date(last.decided_at) : null;
  const used = user.has_premium && start && until ? Math.min(100, Math.max(0, ((Date.now() - start.getTime()) / (until.getTime() - start.getTime())) * 100)) : null;

  if (user.role === "admin") return <p className="text-sm font-semibold text-stone-800">Admin · {T.premium}</p>;

  return (
    <div className="space-y-4 text-sm">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <p className="flex items-center gap-1.5 text-base font-bold text-stone-900">
            {user.has_premium && <Crown className="h-4 w-4 text-amber-500" aria-hidden="true" />}
            {user.has_premium ? T.premium : T.free}
            {user.has_premium && last && <span className="font-medium text-stone-500">· {T.package(last.months)}</span>}
          </p>
          {user.has_premium && (
            <dl className="mt-1 grid grid-cols-[auto_1fr] gap-x-3 gap-y-0.5 text-stone-600">
              {start && (
                <>
                  <dt className="text-stone-400">{T.started}</dt>
                  <dd>{formatDate(start, lang)}</dd>
                </>
              )}
              <dt className="text-stone-400">{T.ends}</dt>
              <dd>
                {until ? (
                  <>
                    <b className="text-stone-900">{formatDate(until, lang)}</b>{" "}
                    <span className={clsx(soon ? "font-semibold text-amber-700" : "text-stone-500")}>({T.left(daysLeft ?? 0)})</span>
                  </>
                ) : (
                  T.noEnd
                )}
              </dd>
            </dl>
          )}
        </div>
        {(!user.has_premium || soon) && (
          <Link href="/pricing" className="rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white">
            {ended || soon ? T.renew : T.upgrade}
          </Link>
        )}
      </div>

      {used !== null && (
        <div className="h-2 overflow-hidden rounded-full bg-stone-100" aria-hidden="true">
          <div className={clsx("h-full rounded-full", soon ? "bg-amber-500" : "bg-brand-gradient")} style={{ width: `${used}%` }} />
        </div>
      )}
      {(soon || ended) && until && (
        <p className="flex items-start gap-2 rounded-xl bg-amber-50 px-3 py-2 text-amber-800">
          <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
          {ended ? T.ended(formatDate(until, lang)) : T.soon(formatDate(until, lang))}
        </p>
      )}

      {paid.length > 0 && (
        <div>
          <p className="mb-1 text-xs font-semibold uppercase tracking-wider text-stone-400">{T.history}</p>
          <ul className="divide-y divide-stone-100 rounded-xl border border-stone-200">
            {paid.map((o) => (
              <li key={o.code} className="flex items-center justify-between gap-3 px-3 py-2">
                <span className="text-stone-700">{T.order(o.months, o.code)}</span>
                <span className="text-right text-stone-500">
                  {o.amount.toLocaleString(lang === "vi" ? "vi-VN" : "en-GB")} ₫ · {o.decided_at ? formatDate(o.decided_at, lang) : "—"}
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
