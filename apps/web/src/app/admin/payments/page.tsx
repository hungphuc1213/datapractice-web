// apps/web/src/app/admin/payments/page.tsx
// Admin: Premium orders paid by bank transfer (decision 2026-12-01). Check the bank statement for the order
// code (transfer memo) and amount, then confirm (Premium is extended, the learner is notified) or reject.
"use client";

import { useCallback, useEffect, useState } from "react";
import { Check, RefreshCw, X } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { ErrorBox, Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import type { AdminPaymentOrder, PaymentStatus } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";

const vnd = (n: number) => `${n.toLocaleString("vi-VN")} ₫`;
const when = (s: string | null) => (s ? new Date(s).toLocaleString("vi-VN") : "–");

const STATUS_STYLE: Record<PaymentStatus, string> = {
  pending: "bg-stone-100 text-stone-700",
  transferred: "bg-amber-100 text-amber-800",
  paid: "bg-emerald-100 text-emerald-800",
  rejected: "bg-rose-100 text-rose-700",
  cancelled: "bg-stone-100 text-stone-500",
  expired: "bg-stone-100 text-stone-500",
};

export default function AdminPaymentsPage() {
  const { t } = useI18n();
  const { user, ready } = useAuth();
  const [filter, setFilter] = useState<"open" | "all">("open");
  const [rows, setRows] = useState<AdminPaymentOrder[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState<string | null>(null);

  const load = useCallback(() => {
    setError(null);
    api
      .adminPayments(filter)
      .then(setRows)
      .catch((e) => setError(e instanceof ApiError ? e.message : String(e)));
  }, [filter]);

  useEffect(() => {
    if (user?.role === "admin") load();
  }, [user, load]);

  async function decide(row: AdminPaymentOrder, action: "confirm" | "reject") {
    const question = t(action === "confirm" ? "admin.pay.confirmAsk" : "admin.pay.rejectAsk", {
      code: row.code,
      amount: vnd(row.amount),
      name: row.user_name || row.user_email,
    });
    const note = window.prompt(question, "");
    if (note === null) return; // cancelled
    setBusy(row.code);
    try {
      if (action === "confirm") await api.adminConfirmPayment(row.code, note.trim());
      else await api.adminRejectPayment(row.code, note.trim());
      load();
    } catch (e) {
      setError(e instanceof ApiError ? e.message : String(e));
    } finally {
      setBusy(null);
    }
  }

  return (
    <>
      <AppHeader />
      <main className="page-container py-8">
        <div className="mb-5 flex flex-wrap items-center gap-3">
          <h1 className="text-2xl font-extrabold text-stone-900">{t("admin.pay.title")}</h1>
          <div className="ml-auto inline-flex rounded-xl bg-stone-100 p-1">
            {(["open", "all"] as const).map((f) => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={clsx("rounded-lg px-3 py-1.5 text-sm font-medium", filter === f ? "bg-white text-brand-700 shadow-sm" : "text-stone-600")}
              >
                {t(f === "open" ? "admin.pay.open" : "admin.pay.all")}
              </button>
            ))}
          </div>
          <button onClick={load} className="rounded-lg p-2 text-stone-500 hover:bg-stone-100" aria-label={t("admin.pay.refresh")}>
            <RefreshCw className="h-4 w-4" />
          </button>
        </div>
        <p className="mb-4 text-sm text-stone-600">{t("admin.pay.help")}</p>

        {!ready && <Spinner />}
        {ready && user?.role !== "admin" && <ErrorBox message={t("admin.pay.forbidden")} />}
        {error && <ErrorBox message={error} />}
        {user?.role === "admin" && !rows && !error && <Spinner />}

        {rows && rows.length === 0 && <p className="rounded-2xl bg-white p-6 text-sm text-stone-500 ring-1 ring-stone-200">{t("admin.pay.empty")}</p>}
        {rows && rows.length > 0 && (
          <div className="overflow-x-auto rounded-2xl bg-white ring-1 ring-stone-200">
            <table className="w-full text-sm">
              <thead className="bg-stone-50 text-left text-xs uppercase tracking-wider text-stone-500">
                <tr>
                  {(["code", "learner", "plan", "amount", "bank", "status", "times", "actions"] as const).map((c) => (
                    <th key={c} className="px-4 py-2.5 font-semibold">
                      {t(`admin.pay.col.${c}` as Key)}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody className="divide-y divide-stone-100">
                {rows.map((r) => (
                  <tr key={r.code} className="align-top">
                    <td className="px-4 py-3 font-mono font-bold text-brand-700">{r.code}</td>
                    <td className="px-4 py-3">
                      <div className="font-semibold text-stone-900">{r.user_name || "–"}</div>
                      <div className="text-xs text-stone-500">{r.user_email}</div>
                      {r.premium_until && <div className="text-xs text-stone-500">Premium → {when(r.premium_until)}</div>}
                      {r.buyer_name && (
                        <div className="mt-1 rounded-lg bg-stone-50 px-2 py-1 text-xs text-stone-600" title={t("admin.pay.buyer")}>
                          <div className="font-semibold text-stone-800">{r.buyer_name}</div>
                          <div>{r.buyer_phone} · {r.buyer_email}</div>
                          <div>{r.buyer_occupation}</div>
                          {r.buyer_goal && <div className="mt-0.5 italic">“{r.buyer_goal}”</div>}
                        </div>
                      )}
                    </td>
                    <td className="px-4 py-3">
                      {r.months} {t(r.months === 1 ? "store.month" : "store.months")} ·{" "}
                      {t(r.audience === "student" ? "store.student" : "store.individual")}
                      {r.student_proof && <div className="mt-0.5 text-xs text-stone-500">{r.student_proof}</div>}
                    </td>
                    <td className="px-4 py-3 font-semibold">{vnd(r.amount)}</td>
                    <td className="px-4 py-3">{r.bank ? `${r.bank.name} · ${r.bank.account_no}` : "–"}</td>
                    <td className="px-4 py-3">
                      <span className={clsx("rounded-full px-2 py-0.5 text-xs font-semibold", STATUS_STYLE[r.status])}>
                        {t(`admin.pay.status.${r.status}` as Key)}
                      </span>
                      {r.note && <div className="mt-1 text-xs text-stone-500">{r.note}</div>}
                    </td>
                    <td className="px-4 py-3 text-xs text-stone-500">
                      <div>{t("admin.pay.created")}: {when(r.created_at)}</div>
                      <div>{t("admin.pay.transferred")}: {when(r.transferred_at)}</div>
                    </td>
                    <td className="px-4 py-3">
                      {(r.status === "pending" || r.status === "transferred" || r.status === "expired") && (
                        <div className="flex gap-2">
                          <button
                            disabled={busy === r.code}
                            onClick={() => decide(r, "confirm")}
                            className="flex items-center gap-1 rounded-lg bg-emerald-600 px-2.5 py-1.5 text-xs font-semibold text-white hover:bg-emerald-700 disabled:opacity-50"
                          >
                            <Check className="h-3.5 w-3.5" /> {t("admin.pay.confirm")}
                          </button>
                          <button
                            disabled={busy === r.code}
                            onClick={() => decide(r, "reject")}
                            className="flex items-center gap-1 rounded-lg border border-rose-300 px-2.5 py-1.5 text-xs font-semibold text-rose-700 hover:bg-rose-50 disabled:opacity-50"
                          >
                            <X className="h-3.5 w-3.5" /> {t("admin.pay.reject")}
                          </button>
                        </div>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </main>
    </>
  );
}
