// apps/web/src/components/store/CheckoutDialog.tsx
// Premium checkout by bank transfer (decision 2026-12-01):
//   1. the learner fills in the registration form (and picks a bank account when there are several),
//   2. an order is created: VietQR image with amount + memo prefilled, plus the details to copy by hand,
//   3. "I have transferred" -> an admin confirms at /admin/payments and Premium is activated.
"use client";

import { useEffect, useState } from "react";
import { ArrowLeft, Check, CheckCircle2, Copy, Landmark, MessageCircle, X } from "lucide-react";
import clsx from "clsx";
import { api, ApiError } from "@/lib/api/client";
import type { BankAccount, BuyerInfo, PaymentOrder, PlanAudience, PlanMonths } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";
import { Spinner } from "../ui/States";

const vnd = (n: number) => `${n.toLocaleString("vi-VN")} ₫`;

const ERRORS: Record<string, Key> = {
  payment_student_proof: "pay.err.proof",
  payment_bank_invalid: "pay.err.bank",
  payment_disabled: "pay.err.disabled",
  payment_not_open: "pay.err.closed",
};

export function CheckoutDialog({
  audience,
  months,
  price,
  banks,
  resume,
  onClose,
}: {
  audience: PlanAudience;
  months: PlanMonths;
  price: number;
  banks: BankAccount[];
  resume: PaymentOrder | null; // an unpaid order to continue
  onClose: () => void;
}) {
  const { t } = useI18n();
  const [step, setStep] = useState<"info" | "pay" | "done">(resume ? "pay" : "info");
  const [bankCode, setBankCode] = useState<string>(resume?.bank?.code ?? banks[0]?.code ?? "");
  const user = useUser();
  const [form, setForm] = useState<BuyerInfo>({ full_name: user?.full_name ?? "", email: user?.email ?? "", phone: "", occupation: "", goal: "" });
  const [zaloOpen, setZaloOpen] = useState(false);
  const [touched, setTouched] = useState(false);
  const errors = validate(form, t);
  const [order, setOrder] = useState<PaymentOrder | null>(resume);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && (zaloOpen ? setZaloOpen(false) : onClose());
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose, zaloOpen]);

  const fail = (e: unknown) =>
    setError(e instanceof ApiError ? (ERRORS[e.code] ? t(ERRORS[e.code]) : e.message) : String(e));

  async function create() {
    setTouched(true);
    if (Object.keys(errors).length > 0) return;
    setBusy(true);
    setError(null);
    try {
      setOrder(await api.createOrder(audience, months, bankCode, form));
      setStep("pay");
    } catch (e) {
      fail(e);
    } finally {
      setBusy(false);
    }
  }

  async function transferred() {
    if (!order) return;
    setBusy(true);
    setError(null);
    try {
      setOrder(await api.markTransferred(order.code));
      setStep("done");
    } catch (e) {
      fail(e);
    } finally {
      setBusy(false);
    }
  }

  const planLabel = `${months} ${t(months === 1 ? "store.month" : "store.months")}`;
  const audienceLabel = t(audience === "student" ? "store.student" : "store.individual");

  return (
    <div className="fixed inset-0 z-50 grid place-items-center bg-black/50 p-4" onClick={onClose}>
      <div
        role="dialog"
        aria-modal="true"
        aria-label={t("pay.title")}
        className="scroll-thin max-h-[92vh] w-full max-w-2xl overflow-y-auto rounded-3xl bg-white shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center gap-3 border-b border-stone-100 px-6 py-4">
          {step === "pay" && !resume && (
            <button onClick={() => setStep("info")} className="rounded-lg p-1 text-stone-500 hover:bg-stone-100" aria-label={t("pay.back")}>
              <ArrowLeft className="h-5 w-5" />
            </button>
          )}
          <div className="flex-1">
            <h2 className="text-lg font-bold text-stone-900">{t("pay.title")}</h2>
            <p className="text-sm text-stone-500">
              Premium {planLabel} · {audienceLabel} · <b className="text-brand-700">{vnd(order?.amount ?? price)}</b>
            </p>
          </div>
          <button onClick={onClose} className="rounded-lg p-1 text-stone-500 hover:bg-stone-100" aria-label={t("pay.close")}>
            <X className="h-5 w-5" />
          </button>
        </div>

        <div className="px-6 py-5">
          {step === "info" && (
            <form
              onSubmit={(e) => {
                e.preventDefault();
                void create();
              }}
              noValidate
            >
              <p className="mb-3 text-sm font-semibold text-stone-800">{t("pay.formTitle")}</p>
              <div className="grid gap-3 sm:grid-cols-2">
                <Field label={t("pay.f.name")} value={form.full_name} error={touched ? errors.full_name : undefined} autoComplete="name" onChange={(v) => setForm({ ...form, full_name: v })} />
                <Field label={t("pay.f.phone")} value={form.phone} error={touched ? errors.phone : undefined} autoComplete="tel" inputMode="tel" placeholder="09xx xxx xxx" onChange={(v) => setForm({ ...form, phone: v })} />
                <Field label={t("pay.f.email")} value={form.email} error={touched ? errors.email : undefined} autoComplete="email" inputMode="email" onChange={(v) => setForm({ ...form, email: v })} />
                <Field label={t("pay.f.occupation")} value={form.occupation} error={touched ? errors.occupation : undefined} placeholder={t("pay.f.occupationPh")} onChange={(v) => setForm({ ...form, occupation: v })} />
              </div>

              <label className="mt-3 block">
                <span className="text-sm font-semibold text-stone-800">
                  {t("pay.f.goal")} <span className="font-normal text-stone-500">({t("pay.f.optional")})</span>
                </span>
                <textarea
                  value={form.goal}
                  onChange={(e) => setForm({ ...form, goal: e.target.value })}
                  rows={3}
                  maxLength={1000}
                  placeholder={t("pay.f.goalPh")}
                  aria-invalid={Boolean(touched && errors.goal)}
                  className={clsx(
                    "mt-1.5 w-full resize-y rounded-xl border px-3 py-2.5 text-sm focus:outline-none focus:ring-2",
                    touched && errors.goal ? "border-rose-400 focus:ring-rose-100" : "border-stone-300 focus:border-brand-400 focus:ring-brand-100",
                  )}
                />
                {touched && errors.goal && <span className="mt-1 block text-xs text-rose-600">{errors.goal}</span>}
              </label>

              {banks.length > 1 && (
                <>
                  <p className="mb-2 mt-5 text-sm font-semibold text-stone-800">{t("pay.pickBank")}</p>
                  <div className="grid gap-3 sm:grid-cols-2" role="radiogroup">
                    {banks.map((b) => {
                      const on = b.code === bankCode;
                      return (
                        <button
                          key={b.code}
                          type="button"
                          role="radio"
                          aria-checked={on}
                          onClick={() => setBankCode(b.code)}
                          className={clsx(
                            "flex items-center gap-3 rounded-2xl border px-4 py-3 text-left transition",
                            on ? "border-brand-500 bg-brand-50/50 ring-2 ring-brand-200" : "border-stone-200 hover:border-brand-300",
                          )}
                        >
                          <span className={clsx("grid h-10 w-10 flex-none place-items-center rounded-xl", on ? "bg-brand-gradient text-white" : "bg-stone-100 text-stone-600")}>
                            <Landmark className="h-5 w-5" aria-hidden="true" />
                          </span>
                          <span className="min-w-0 flex-1">
                            <span className="block font-bold text-stone-900">{b.name}</span>
                            <span className="block truncate text-xs text-stone-500">{b.account_name}</span>
                          </span>
                          {on && <Check className="h-5 w-5 flex-none text-brand-600" />}
                        </button>
                      );
                    })}
                  </div>
                </>
              )}

              {error && <p className="mt-4 rounded-lg bg-rose-50 px-3 py-2 text-sm text-rose-700">{error}</p>}
              <button
                type="submit"
                disabled={busy || !bankCode}
                className="mt-5 flex w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-5 py-3 text-sm font-bold text-white hover:brightness-110 disabled:opacity-50"
              >
                {busy && <Spinner />} {t("pay.next")}
              </button>
            </form>
          )}

          {step === "pay" && order && (
            <>
              <div className="grid gap-6 sm:grid-cols-[220px_minmax(0,1fr)]">
                <div className="text-center">
                  {order.qr_url ? (
                    // eslint-disable-next-line @next/next/no-img-element -- remote VietQR image, generated per order
                    <img src={order.qr_url} alt={t("pay.qrAlt")} width={220} height={220} className="mx-auto w-[220px] rounded-2xl border border-stone-200 bg-white p-2" />
                  ) : (
                    <div className="grid h-[220px] place-items-center rounded-2xl border border-dashed border-stone-300 text-sm text-stone-500">{t("pay.noQr")}</div>
                  )}
                  <p className="mt-2 text-xs text-stone-500">{t("pay.scan")}</p>
                </div>
                <dl className="space-y-2.5 text-sm">
                  <Row label={t("pay.bank")} value={order.bank?.name ?? order.code} />
                  <Row label={t("pay.accountNo")} value={order.bank?.account_no ?? ""} copy mono />
                  <Row label={t("pay.accountName")} value={order.bank?.account_name ?? ""} />
                  <Row label={t("pay.amount")} value={vnd(order.amount)} copyValue={String(order.amount)} copy strong />
                  <Row label={t("pay.memo")} value={order.code} copy mono highlight />
                </dl>
              </div>
              <p className="mt-4 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900">
                {t("pay.memoWarn", { code: order.code })}{" "}
                {t("pay.expires", { time: new Date(order.expires_at).toLocaleString("vi-VN") })}
              </p>
              {error && <p className="mt-3 rounded-lg bg-rose-50 px-3 py-2 text-sm text-rose-700">{error}</p>}
              <button
                onClick={transferred}
                disabled={busy}
                className="mt-5 flex w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-5 py-3 text-sm font-bold text-white hover:brightness-110 disabled:opacity-50"
              >
                {busy && <Spinner />} {t("pay.done")}
              </button>
              <ZaloButton onClick={() => setZaloOpen(true)} />
            </>
          )}

          {step === "done" && order && (
            <div className="py-6 text-center">
              <CheckCircle2 className="mx-auto h-12 w-12 text-emerald-500" aria-hidden="true" />
              <h3 className="mt-3 text-lg font-bold text-stone-900">{t("pay.thanksTitle")}</h3>
              <p className="mx-auto mt-2 max-w-md text-sm text-stone-600">{t("pay.thanksBody", { code: order.code })}</p>
              <button onClick={onClose} className="mt-5 rounded-xl border border-brand-300 px-6 py-2.5 text-sm font-bold text-brand-700 hover:bg-brand-50">
                {t("pay.close")}
              </button>
              <div className="mx-auto max-w-sm">
                <ZaloButton onClick={() => setZaloOpen(true)} />
              </div>
            </div>
          )}
        </div>
      </div>

      {zaloOpen && (
        <div className="fixed inset-0 z-[60] grid place-items-center bg-black/60 p-4" onClick={(e) => { e.stopPropagation(); setZaloOpen(false); }}>
          <div
            role="dialog"
            aria-modal="true"
            aria-label={t("pay.zalo.title")}
            className="relative w-full max-w-xs rounded-3xl bg-gradient-to-b from-sky-500 to-blue-600 p-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <button
              onClick={() => setZaloOpen(false)}
              className="absolute right-3 top-3 grid h-8 w-8 place-items-center rounded-full bg-white/20 text-white hover:bg-white/30"
              aria-label={t("pay.close")}
            >
              <X className="h-4 w-4" />
            </button>
            {/* eslint-disable-next-line @next/next/no-img-element -- static image */}
            <img src="/brand/zalo-qr.png" alt={t("pay.zalo.alt")} width={512} height={760} className="mt-6 w-full rounded-2xl bg-white" />
            <p className="mt-3 text-center text-sm font-semibold text-white">{t("pay.zalo.hint")}</p>
          </div>
        </div>
      )}
    </div>
  );
}

function ZaloButton({ onClick }: { onClick: () => void }) {
  const { t } = useI18n();
  return (
    <button
      type="button"
      onClick={onClick}
      className="mt-3 flex w-full items-center justify-center gap-2 rounded-xl border border-blue-200 bg-blue-50 px-5 py-2.5 text-sm font-bold text-blue-700 hover:bg-blue-100"
    >
      <MessageCircle className="h-4 w-4" aria-hidden="true" /> {t("pay.zalo.cta")}
    </button>
  );
}


type T = ReturnType<typeof useI18n>["t"];

/** Same rules as the API (schemas/payments.py OrderIn): every field required. */
function validate(f: BuyerInfo, t: T): Partial<Record<keyof BuyerInfo, string>> {
  const out: Partial<Record<keyof BuyerInfo, string>> = {};
  const req = t("pay.f.required");
  if (f.full_name.trim().length < 2) out.full_name = req;
  if (!f.email.trim()) out.email = req;
  else if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.email.trim())) out.email = t("pay.f.badEmail");
  if (!f.phone.trim()) out.phone = req;
  else if (!/^(\+84|0)[0-9 .]{8,14}$/.test(f.phone.trim())) out.phone = t("pay.f.badPhone");
  if (f.occupation.trim().length < 2) out.occupation = req;
  return out;
}

function Field({
  label,
  value,
  onChange,
  error,
  placeholder,
  autoComplete,
  inputMode,
}: {
  label: string;
  value: string;
  onChange: (v: string) => void;
  error?: string;
  placeholder?: string;
  autoComplete?: string;
  inputMode?: "text" | "tel" | "email";
}) {
  return (
    <label className="block">
      <span className="text-sm font-semibold text-stone-800">
        {label} <span className="text-rose-600">*</span>
      </span>
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        required
        maxLength={200}
        placeholder={placeholder}
        autoComplete={autoComplete}
        inputMode={inputMode}
        aria-invalid={Boolean(error)}
        className={clsx(
          "mt-1.5 w-full rounded-xl border px-3 py-2.5 text-sm focus:outline-none focus:ring-2",
          error ? "border-rose-400 focus:ring-rose-100" : "border-stone-300 focus:border-brand-400 focus:ring-brand-100",
        )}
      />
      {error && <span className="mt-1 block text-xs text-rose-600">{error}</span>}
    </label>
  );
}

function Row({
  label,
  value,
  copyValue,
  copy = false,
  mono = false,
  strong = false,
  highlight = false,
}: {
  label: string;
  value: string;
  copyValue?: string;
  copy?: boolean;
  mono?: boolean;
  strong?: boolean;
  highlight?: boolean;
}) {
  const { t } = useI18n();
  const [copied, setCopied] = useState(false);
  return (
    <div className={clsx("flex items-center gap-3 rounded-xl px-3 py-2", highlight ? "bg-brand-50 ring-1 ring-brand-200" : "bg-stone-50")}>
      <dt className="w-28 flex-none text-stone-500">{label}</dt>
      <dd className={clsx("min-w-0 flex-1 truncate text-stone-900", mono && "font-mono", (strong || highlight) && "font-bold", highlight && "text-brand-700")}>
        {value}
      </dd>
      {copy && (
        <button
          onClick={() => {
            void navigator.clipboard?.writeText(copyValue ?? value).then(() => {
              setCopied(true);
              window.setTimeout(() => setCopied(false), 1500);
            });
          }}
          className="flex flex-none items-center gap-1 rounded-lg px-2 py-1 text-xs font-semibold text-brand-700 hover:bg-white"
        >
          {copied ? <Check className="h-3.5 w-3.5" /> : <Copy className="h-3.5 w-3.5" />} {t(copied ? "pay.copied" : "pay.copy")}
        </button>
      )}
    </div>
  );
}
