// apps/web/src/app/store/page.tsx
// Pricing (decision 2026-12-01, reworked by the audit of 2026-12-03): concrete headline with live problem counts,
// "current plan" banner for Premium learners, a two-column Free | Premium comparison (one benefit per row), the
// durations with NO plan preselected, the pay button, an FAQ, then the per-course access list (CoursePlans).
// Paying opens the bank-transfer checkout (components/store/CheckoutDialog). Prices come from GET /payments/config.
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { Check, ChevronDown, Clock, Crown, Loader2, Minus } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { useGate } from "@/components/AccessGate";
import { CheckoutDialog } from "@/components/store/CheckoutDialog";
import { CoursePlans } from "@/components/store/CoursePlans";
import { api } from "@/lib/api/client";
import type { PaymentConfig, PaymentOrder, PlanMonths, PlanPrice, TopicListItem } from "@/lib/api/models";
import { formatDate } from "@/lib/format";
import { useI18n, type Key } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";

interface Plan {
  months: number; // 0 = Free
  price: number; // VND
}

// Shown until /payments/config answers (the server's prices are the ones charged).
const FALLBACK: Record<"individual", PlanPrice[]> = {
  individual: [
    { months: 1, price: 199_000 },
    { months: 3, price: 499_000 },
    { months: 6, price: 899_000 },
    { months: 12, price: 1_490_000 },
  ],
};
const BEST = 12;

/** One benefit per row: true / false = ✓ / ✗, a Key = the text shown in that column. */
type Cell = boolean | Key;
const COMPARE: { key: Key; free: Cell; premium: Cell }[] = [
  { key: "cmp.wholeFree", free: true, premium: true },
  { key: "cmp.freeTopics", free: true, premium: true },
  { key: "cmp.allTopics", free: false, premium: true },
  { key: "cmp.premiumOnly", free: false, premium: true },
  { key: "cmp.lessons", free: "cmp.lessonsFree", premium: "cmp.lessonsAll" },
  { key: "cmp.grading", free: true, premium: true },
  { key: "cmp.submits", free: "cmp.submitsVal", premium: "cmp.submitsVal" },
  { key: "cmp.tutor", free: "cmp.tutorFree", premium: "cmp.tutorPremium" },
  { key: "cmp.community", free: true, premium: true },
  { key: "cmp.newContent", free: false, premium: true },
];

const FAQ: { q: Key; a: Key }[] = [
  { q: "faq.q1", a: "faq.a1" },
  { q: "faq.q2", a: "faq.a2" },
  { q: "faq.q3", a: "faq.a3" },
  { q: "faq.q4", a: "faq.a4" },
  { q: "faq.q5", a: "faq.a5" },
  { q: "faq.q6", a: "faq.a6" },
  { q: "faq.q7", a: "faq.a7" },
];

const vnd = (n: number) => `${n.toLocaleString("vi-VN")} ₫`;

function CellValue({ value, premium }: { value: Cell; premium?: boolean }) {
  const { t } = useI18n();
  if (value === true)
    return <Check className={clsx("mx-auto h-5 w-5", premium ? "text-brand-600" : "text-emerald-600")} strokeWidth={2.5} aria-label={t("store.included")} />;
  if (value === false) return <Minus className="mx-auto h-5 w-5 text-stone-300" aria-label={t("store.notIncluded")} />;
  return <span className={clsx("text-sm font-semibold", premium ? "text-brand-800" : "text-stone-700")}>{t(value)}</span>;
}

export default function StorePage() {
  const { t, lang } = useI18n();
  const user = useUser();
  const openGate = useGate();
  const [config, setConfig] = useState<PaymentConfig | null>(null);
  const audience = "individual" as const; // the Student price was withdrawn (2026-12-02)
  // No plan is preselected (audit): the learner picks a duration, the button stays disabled until then.
  const [months, setMonths] = useState<number | null>(null);
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [faqOpen, setFaqOpen] = useState<number | null>(0);
  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]));
  }, []);
  const problemCounts = useMemo(() => {
    const all = (topics ?? []).reduce((n, tp) => n + tp.problem_count, 0);
    const free = (topics ?? []).filter((tp) => tp.access === "free").reduce((n, tp) => n + tp.problem_count, 0);
    return { all, free };
  }, [topics]);
  const [checkout, setCheckout] = useState<PaymentOrder | "new" | null>(null);
  const [openOrder, setOpenOrder] = useState<PaymentOrder | null>(null);

  const [payError, setPayError] = useState<string | null>(null);
  const [opening, setOpening] = useState(false);
  useEffect(() => {
    api.paymentConfig().then(setConfig).catch(() => setConfig(null));
  }, []);
  useEffect(() => {
    if (!user) return;
    api
      .myOrders()
      .then((orders) => setOpenOrder(orders.find((o) => o.status === "pending" || o.status === "transferred") ?? null))
      .catch(() => undefined);
  }, [user, checkout]);

  const plans: Plan[] = [{ months: 0, price: 0 }, ...(config?.plans?.[audience] ?? FALLBACK[audience])];
  const monthly = plans.find((p) => p.months === 1)?.price ?? 0;
  const saving = (p: Plan) => (p.months > 1 && monthly ? Math.round(100 * (1 - p.price / (monthly * p.months))) : 0);
  const selected = months === null ? null : (plans.find((p) => p.months === months) ?? null);
  const premiumActive = !!user?.has_premium && user.role !== "admin";
  const label = (m: number) => (m === 0 ? t("store.free") : `${m} ${t(m === 1 ? "store.month" : "store.months")}`);

  // The button is always clickable: prices/accounts are (re)loaded here if the first request failed, and a
  // failure is shown under the button instead of a button that silently does nothing.
  async function pay() {
    setPayError(null);
    if (!user) return openGate("login", "/pricing");
    let cfg = config;
    if (!cfg) {
      setOpening(true);
      try {
        cfg = await api.paymentConfig();
        setConfig(cfg);
      } catch {
        setPayError(t("pay.err.unreachable"));
        return;
      } finally {
        setOpening(false);
      }
    }
    if (!cfg.enabled) return setPayError(t("pay.err.disabled"));
    if (!selected || selected.months === 0) return setPayError(t("plans.pickFirst"));
    setCheckout("new");
  }

  return (
    <>
      <AppHeader />
      <main className="page-container py-12">
        <div className="text-center">
          <h1 className="text-3xl font-extrabold tracking-tight text-stone-900 sm:text-[42px] sm:leading-tight">
            {problemCounts.all > 0 ? t("plans.headline", { n: problemCounts.all }) : t("plans.headlineShort")}
          </h1>
          <p className="mx-auto mt-3 max-w-2xl text-base text-stone-600">
            {problemCounts.free > 0 ? t("plans.sub", { free: problemCounts.free }) : t("store.readySubtitle")}
          </p>
        </div>

        {premiumActive && (
          <div className="mx-auto mt-8 flex max-w-3xl flex-wrap items-center gap-3 rounded-2xl border border-brand-200 bg-brand-50 px-5 py-3 text-sm text-brand-900">
            <Crown className="h-4 w-4 flex-none text-amber-500" aria-hidden="true" />
            <span className="flex-1">
              {user?.premium_until
                ? t("plans.current", { date: formatDate(user.premium_until, lang) })
                : t("plans.currentNoExpiry")}
            </span>
            <span className="text-xs text-brand-700">{t("plans.extendHint")}</span>
          </div>
        )}

        {openOrder && (
          <div className="mx-auto mt-6 flex max-w-3xl flex-wrap items-center gap-3 rounded-2xl border border-amber-200 bg-amber-50 px-5 py-3 text-sm text-amber-900">
            <Clock className="h-4 w-4 flex-none" aria-hidden="true" />
            <span className="flex-1">
              {t(openOrder.status === "transferred" ? "pay.banner.waiting" : "pay.banner.unpaid", {
                code: openOrder.code,
                plan: label(openOrder.months),
              })}
            </span>
            {openOrder.status === "pending" && (
              <button onClick={() => setCheckout(openOrder)} className="rounded-lg bg-white px-3 py-1.5 font-semibold text-amber-900 ring-1 ring-amber-300 hover:bg-amber-100">
                {t("pay.banner.resume")}
              </button>
            )}
          </div>
        )}

        {/* Free | Premium, one benefit per row */}
        <section className="mx-auto mt-10 max-w-4xl overflow-hidden rounded-[24px] border border-stone-200 bg-white shadow-sm">
          <div className="grid grid-cols-[minmax(0,1.6fr)_minmax(0,1fr)_minmax(0,1fr)] items-end border-b border-stone-200 bg-stone-50 text-center">
            <div className="px-4 py-4 text-left text-sm font-semibold text-stone-500 sm:px-6">{t("cmp.benefit")}</div>
            <div className="px-2 py-4">
              <div className="text-base font-extrabold text-stone-900">{t("store.free")}</div>
              <div className="text-xs text-stone-500">0 ₫</div>
              {user && !user.has_premium && (
                <span className="mt-1 inline-block rounded-full bg-stone-200 px-2 py-0.5 text-[10px] font-bold uppercase text-stone-600">{t("store.current")}</span>
              )}
            </div>
            <div className="border-l border-brand-100 bg-brand-50/60 px-2 py-4">
              <div className="flex items-center justify-center gap-1 text-base font-extrabold text-brand-800">
                <Crown className="h-4 w-4 text-amber-500" aria-hidden="true" /> Premium
              </div>
              <div className="text-xs text-brand-700">{t("plans.from", { price: vnd(Math.round(Math.min(...plans.filter((p) => p.months > 0).map((p) => p.price / p.months)) / 1000) * 1000) })}</div>
              {premiumActive && (
                <span className="mt-1 inline-block rounded-full bg-brand-gradient px-2 py-0.5 text-[10px] font-bold uppercase text-white">{t("store.current")}</span>
              )}
            </div>
          </div>
          {COMPARE.map((row, i) => (
            <div
              key={row.key}
              className={clsx(
                "grid grid-cols-[minmax(0,1.6fr)_minmax(0,1fr)_minmax(0,1fr)] items-center text-center",
                i > 0 && "border-t border-stone-100",
              )}
            >
              <div className="px-4 py-3 text-left text-sm text-stone-800 sm:px-6">{t(row.key)}</div>
              <div className="px-2 py-3">
                <CellValue value={row.free} />
              </div>
              <div className="h-full border-l border-brand-100 bg-brand-50/40 px-2 py-3">
                <CellValue value={row.premium} premium />
              </div>
            </div>
          ))}
        </section>

        {/* Durations: nothing preselected */}
        <section className="mx-auto mt-10 max-w-4xl">
          <h2 className="text-lg font-extrabold text-stone-900">{t("store.pickPlan")}</h2>
          <div className="mt-4 grid gap-3 sm:grid-cols-2" role="radiogroup" aria-label={t("store.pickPlan")}>
            {plans
              .filter((p) => p.months > 0)
              .map((p) => {
                const on = selected?.months === p.months;
                const off = saving(p);
                return (
                  <button
                    key={p.months}
                    role="radio"
                    aria-checked={on}
                    onClick={() => setMonths(p.months)}
                    className={clsx(
                      "flex w-full items-center gap-4 rounded-2xl border bg-white px-5 py-4 text-left transition",
                      on ? "border-brand-500 ring-2 ring-brand-200" : "border-stone-200 hover:border-brand-400",
                    )}
                  >
                    <span
                      className={clsx("grid h-6 w-6 flex-none place-items-center rounded-full", on ? "bg-brand-gradient text-white" : "border-2 border-stone-300")}
                      aria-hidden="true"
                    >
                      {on && <Check className="h-3.5 w-3.5" strokeWidth={3} />}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className="flex flex-wrap items-center gap-2">
                        <span className="text-base font-bold text-stone-900">{label(p.months)}</span>
                        {p.months === BEST && (
                          <span className="rounded-full bg-brand-100 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wide text-brand-700">{t("store.best")}</span>
                        )}
                      </span>
                      <span className="text-xs text-stone-500">{off > 0 ? t("store.save", { pct: off }) : t("plans.oneMonth")}</span>
                    </span>
                    <span className="text-right">
                      <span className="block text-xl font-extrabold text-stone-900">{vnd(p.price)}</span>
                      {p.months > 1 && (
                        <span className="block text-xs text-stone-500">
                          ≈ {vnd(Math.round(p.price / p.months / 1000) * 1000)} {t("store.perMonth")}
                        </span>
                      )}
                    </span>
                  </button>
                );
              })}
          </div>
          <p className="mt-3 text-xs text-stone-500">{t("plans.oneTime")}</p>

          <div className="mt-5 flex flex-col items-stretch gap-3 sm:flex-row sm:items-center">
            <button
              onClick={() => void pay()}
              disabled={opening || !selected}
              className="flex items-center justify-center gap-2 rounded-xl bg-brand-gradient px-6 py-3 text-sm font-bold text-white shadow-sm hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {opening && <Loader2 className="h-4 w-4 animate-spin" aria-hidden="true" />}
              {selected
                ? `${t(premiumActive ? "plans.extend" : "pay.cta", { plan: label(selected.months) })} · ${vnd(selected.price)}`
                : t("plans.pickFirst")}
            </button>
            {!user?.has_premium && (
              <Link href="/courses" className="rounded-xl border border-stone-300 px-6 py-3 text-center text-sm font-bold text-stone-700 hover:bg-stone-50">
                {user ? t("plans.keepFree") : t("store.startFree")}
              </Link>
            )}
          </div>
          {payError && <p className="mt-2 rounded-lg bg-rose-50 px-3 py-2 text-sm text-rose-700">{payError}</p>}
        </section>

        {/* FAQ */}
        <section className="mx-auto mt-14 max-w-4xl">
          <h2 className="text-xl font-extrabold tracking-tight text-stone-900">{t("faq.title")}</h2>
          <div className="mt-4 divide-y divide-stone-200 rounded-2xl border border-stone-200 bg-white">
            {FAQ.map((f, i) => (
              <div key={f.q}>
                <button
                  onClick={() => setFaqOpen(faqOpen === i ? null : i)}
                  aria-expanded={faqOpen === i}
                  className="flex w-full items-center justify-between gap-4 px-5 py-4 text-left text-sm font-semibold text-stone-900"
                >
                  {t(f.q)}
                  <ChevronDown className={clsx("h-4 w-4 flex-none text-stone-400 transition-transform", faqOpen === i && "rotate-180")} />
                </button>
                {faqOpen === i && <p className="px-5 pb-4 text-sm leading-relaxed text-stone-600">{t(f.a)}</p>}
              </div>
            ))}
          </div>
        </section>

        <CoursePlans topics={topics} />
      </main>
      <AppFooter />

      {checkout && config && (
        <CheckoutDialog
          audience={checkout === "new" ? audience : checkout.audience}
          months={(checkout === "new" ? (selected?.months ?? 1) : checkout.months) as PlanMonths}
          price={checkout === "new" ? (selected?.price ?? 0) : checkout.amount}
          banks={config.banks}
          resume={checkout === "new" ? null : checkout}
          onClose={() => setCheckout(null)}
        />
      )}
    </>
  );
}
