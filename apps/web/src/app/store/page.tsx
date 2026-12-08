// apps/web/src/app/store/page.tsx
// Pricing (decision 2026-12-01, audit 2026-12-03, UI review 2026-12-07): headline, "current plan" banner for
// Premium learners, the durations FIRST with 12 months preselected (owner's call 2026-12-07, replaces the audit's
// "no preselection") and the pay button, a payment trust strip, a compact Free | Premium comparison (6 rows; two
// stacked cards on phones), the per-course access list collapsed, then the FAQ. A floating button opens the
// center's Zalo QR.
// Paying opens the bank-transfer checkout (components/store/CheckoutDialog). Prices come from GET /payments/config.
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { BellRing, Check, Clock, Crown, Landmark, Loader2, Mail, MessagesSquare, Minus, Plus, QrCode } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { useGate } from "@/components/AccessGate";
import { CheckoutDialog } from "@/components/store/CheckoutDialog";
import { CoursePlans } from "@/components/store/CoursePlans";
import { ZaloFloatingButton } from "@/components/store/ZaloQrDialog";
import { CONTACT_EMAIL } from "@/components/legal/LegalPage";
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
// Only the rows where the plans differ, plus the two free-access rows; what both plans share is one line
// under the table (plans.bothInclude: grading, unlimited Run / Submit, community).
const COMPARE: { key: Key; free: Cell; premium: Cell }[] = [
  { key: "cmp.wholeFree", free: true, premium: true },
  { key: "cmp.freeTopics", free: true, premium: true },
  { key: "cmp.allTopics", free: false, premium: true },
  { key: "cmp.lessons", free: "cmp.lessonsFree", premium: "cmp.lessonsAll" },
  { key: "cmp.tutor", free: "cmp.tutorFree", premium: "cmp.tutorPremium" },
  { key: "cmp.newContent", free: false, premium: true },
];

const TRUST: { icon: typeof QrCode; key: Key }[] = [
  { icon: QrCode, key: "plans.trust.qr" },
  { icon: Landmark, key: "plans.trust.account" },
  { icon: BellRing, key: "plans.trust.activate" },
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
  const { t, lang, faq } = useI18n();
  // FAQ sửa trên Sanity (nếu có), không thì 7 câu mặc định trong code.
  const faqItems = faq.length
    ? faq.map((f, i) => ({
        id: `sanity-${i}`,
        q: (lang === "vi" ? f.questionVi || f.question : f.question || f.questionVi),
        a: (lang === "vi" ? f.answerVi || f.answer : f.answer || f.answerVi),
      }))
    : FAQ.map((f) => ({ id: f.q, q: t(f.q), a: t(f.a) }));
  const user = useUser();
  const openGate = useGate();
  const [config, setConfig] = useState<PaymentConfig | null>(null);
  const audience = "individual" as const; // the Student price was withdrawn (2026-12-02)
  // 12 months (best value) is preselected so the pay button is always active (owner's call 2026-12-07).
  const [months, setMonths] = useState<number | null>(BEST);
  const [zaloOpen, setZaloOpen] = useState(false);
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [faqOpen, setFaqOpen] = useState<number | null>(0);
  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]));
  }, []);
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
            {t("plans.headlineShort")}
          </h1>
        </div>

        {premiumActive && (
          <div className="mt-8 flex flex-wrap items-center gap-3 rounded-2xl border border-brand-200 bg-brand-50 px-5 py-3 text-sm text-brand-900">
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
          <div className="mt-6 flex flex-wrap items-center gap-3 rounded-2xl border border-amber-200 bg-amber-50 px-5 py-3 text-sm text-amber-900">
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

        {/* Durations first (UI review 2026-12-07): price and pay button without scrolling past the table. */}
        <section className="mt-10">
          <h2 className="text-xl font-extrabold tracking-tight text-stone-900">{t("store.pickPlan")}</h2>
          <div className="mt-4 grid gap-3 sm:grid-cols-2 xl:grid-cols-4" role="radiogroup" aria-label={t("store.pickPlan")}>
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
                      "relative flex w-full flex-col rounded-2xl border bg-white p-5 text-left transition",
                      on ? "border-brand-500 ring-2 ring-brand-200" : "border-stone-200 hover:-translate-y-0.5 hover:border-brand-400 hover:shadow-md",
                    )}
                  >
                    <span className="flex items-center justify-between gap-2">
                      <span className="flex items-center gap-2.5">
                        <span
                          className={clsx("grid h-5 w-5 flex-none place-items-center rounded-full", on ? "bg-brand-gradient text-white" : "border-2 border-stone-300")}
                          aria-hidden="true"
                        >
                          {on && <Check className="h-3 w-3" strokeWidth={3} />}
                        </span>
                        <span className="text-base font-bold text-stone-900">{label(p.months)}</span>
                      </span>
                      {p.months === BEST && (
                        <span className="rounded-full bg-brand-100 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wide text-brand-700">{t("store.best")}</span>
                      )}
                    </span>
                    <span className="mt-4 block text-2xl font-extrabold tracking-tight text-stone-900">{vnd(p.price)}</span>
                    <span className="mt-0.5 block text-xs text-stone-500">
                      {p.months > 1 ? `≈ ${vnd(Math.round(p.price / p.months / 1000) * 1000)} ${t("store.perMonth")}` : t("plans.oneMonth")}
                    </span>
                    <span
                      className={clsx(
                        "mt-4 inline-flex w-fit rounded-full px-2.5 py-0.5 text-[11px] font-semibold",
                        off > 0 ? "bg-emerald-50 text-emerald-700" : "bg-stone-100 text-stone-500",
                      )}
                    >
                      {off > 0 ? t("store.save", { pct: off }) : t("plans.noDiscount")}
                    </span>
                  </button>
                );
              })}
          </div>
          <p className="mt-3 text-xs text-stone-500">{t("plans.oneTime")}</p>

          <div className="mt-5 flex flex-col-reverse items-stretch gap-3 sm:flex-row sm:items-center sm:justify-end">
            {!user?.has_premium && (
              <Link href="/courses" className="rounded-xl border border-stone-300 px-6 py-3 text-center text-sm font-bold text-stone-700 hover:bg-stone-50">
                {user ? t("plans.keepFree") : t("store.startFree")}
              </Link>
            )}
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
          </div>
          {payError && <p className="mt-2 rounded-lg bg-rose-50 px-3 py-2 text-right text-sm text-rose-700">{payError}</p>}
          <div className="mt-6 rounded-2xl border border-stone-200 bg-white p-4 sm:p-5">
            <p className="text-sm font-bold text-stone-900">{t("plans.trustTitle")}</p>
            <ul className="mt-3 grid gap-3 sm:grid-cols-3">
              {TRUST.map((it) => (
                <li key={it.key} className="flex items-start gap-2.5 text-[13px] leading-snug text-stone-600">
                  <span className="grid h-8 w-8 flex-none place-items-center rounded-lg bg-brand-50 text-brand-700">
                    <it.icon className="h-4 w-4" aria-hidden="true" />
                  </span>
                  {t(it.key)}
                </li>
              ))}
            </ul>
          </div>
        </section>

        {/* Free | Premium: table from sm, two stacked cards on phones (a 3-column table wraps every cell at 375px). */}
        <h2 className="mt-14 text-xl font-extrabold tracking-tight text-stone-900">{t("plans.compareTitle")}</h2>
        <section className="mt-4 hidden overflow-hidden rounded-[24px] border border-stone-200 bg-white shadow-sm sm:block">
          <div className="grid grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)_minmax(0,1fr)] items-end border-b border-stone-200 bg-stone-50 text-center">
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
                "grid grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)_minmax(0,1fr)] items-center text-center",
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

        <div className="mt-4 grid gap-3 sm:hidden">
          {(["free", "premium"] as const).map((plan) => (
            <div key={plan} className={clsx("rounded-2xl border p-4", plan === "premium" ? "border-brand-200 bg-brand-50/50" : "border-stone-200 bg-white")}>
              <div className="flex items-center justify-between">
                <span className={clsx("flex items-center gap-1 text-base font-extrabold", plan === "premium" ? "text-brand-800" : "text-stone-900")}>
                  {plan === "premium" && <Crown className="h-4 w-4 text-amber-500" aria-hidden="true" />}
                  {plan === "premium" ? "Premium" : t("store.free")}
                </span>
                <span className="text-xs font-semibold text-stone-500">
                  {plan === "premium" ? t("plans.from", { price: vnd(Math.round(Math.min(...plans.filter((p) => p.months > 0).map((p) => p.price / p.months)) / 1000) * 1000) }) : "0 ₫"}
                </span>
              </div>
              <ul className="mt-3 space-y-2">
                {COMPARE.map((row) => {
                  const v = row[plan];
                  return (
                    <li key={row.key} className={clsx("flex items-start gap-2 text-sm", v === false ? "text-stone-400" : "text-stone-800")}>
                      {v === false ? (
                        <Minus className="mt-0.5 h-4 w-4 flex-none text-stone-300" aria-hidden="true" />
                      ) : (
                        <Check className={clsx("mt-0.5 h-4 w-4 flex-none", plan === "premium" ? "text-brand-600" : "text-emerald-600")} strokeWidth={2.5} aria-hidden="true" />
                      )}
                      <span>
                        {t(row.key)}
                        {typeof v === "string" && <span className="font-semibold"> · {t(v)}</span>}
                      </span>
                    </li>
                  );
                })}
              </ul>
            </div>
          ))}
        </div>
        <p className="mt-3 text-xs text-stone-500">{t("plans.bothInclude")}</p>

        <CoursePlans topics={topics} collapsible />

        {/* FAQ */}
        {/* FAQ (owner reference 2026-12-03): centred title + one-line intro; a brand-gradient contact card on the
            left, the accordion on the right (soft grey rows, the open one tinted, plus / minus icons). */}
        <section className="mt-16">
          <div className="text-center">
            <h2 className="text-3xl font-extrabold tracking-tight text-brand-800 sm:text-4xl">{t("faq.title")}</h2>
            <p className="mx-auto mt-2 max-w-xl text-sm text-stone-500">{t("faq.intro")}</p>
          </div>
          <div className="mt-8 grid items-stretch gap-5 lg:grid-cols-[minmax(0,340px)_minmax(0,1fr)]">
            <aside className="relative flex flex-col items-center justify-center overflow-hidden rounded-3xl bg-brand-gradient-diag px-7 py-9 text-center text-white shadow-md lg:h-full">
              <svg className="pointer-events-none absolute -bottom-10 -right-10 h-48 w-48 opacity-20" viewBox="0 0 100 100" aria-hidden="true">
                <circle cx="50" cy="50" r="48" fill="none" stroke="#fff" strokeWidth="2" />
                <circle cx="50" cy="50" r="32" fill="none" stroke="#fff" strokeWidth="2" />
              </svg>
              <span className="grid h-16 w-16 place-items-center rounded-full bg-white/15">
                <MessagesSquare className="h-8 w-8" aria-hidden="true" />
              </span>
              <h3 className="mt-5 text-2xl font-bold leading-tight">{t("faq.moreTitle")}</h3>
              <p className="mt-3 text-sm leading-relaxed text-white/85">{t("faq.moreBody")}</p>
              {CONTACT_EMAIL ? (
                <a
                  href={`mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(t("faq.mailSubject"))}`}
                  className="mt-7 flex w-full items-center justify-center gap-2 rounded-full bg-white px-5 py-3 text-sm font-semibold text-brand-800 shadow-sm hover:bg-brand-50"
                >
                  <Mail className="h-4 w-4" /> {t("faq.mailCta")}
                </a>
              ) : (
                <Link
                  href="/discuss"
                  className="mt-7 flex w-full items-center justify-center gap-2 rounded-full bg-white px-5 py-3 text-sm font-semibold text-brand-800 shadow-sm hover:bg-brand-50"
                >
                  <MessagesSquare className="h-4 w-4" /> {t("faq.discussCta")}
                </Link>
              )}
            </aside>
            <div className="space-y-3">
              {faqItems.map((f, i) => {
                const open = faqOpen === i;
                return (
                  <div
                    key={f.id}
                    className={clsx(
                      "overflow-hidden rounded-2xl border bg-white transition-all",
                      open
                        ? "border-brand-200 shadow-md shadow-brand-900/5 ring-1 ring-brand-100"
                        : "border-stone-200 shadow-sm hover:-translate-y-px hover:border-brand-200 hover:shadow-md",
                    )}
                  >
                    <button
                      onClick={() => setFaqOpen(open ? null : i)}
                      aria-expanded={open}
                      className="flex w-full items-center gap-4 px-5 py-4 text-left"
                    >
                      <span
                        className={clsx(
                          "grid h-8 w-8 flex-none place-items-center rounded-lg text-xs font-bold tabular-nums transition-colors",
                          open ? "bg-brand-gradient text-white" : "bg-brand-50 text-brand-700",
                        )}
                      >
                        {String(i + 1).padStart(2, "0")}
                      </span>
                      <span className={clsx("flex-1 text-[15px] font-semibold", open ? "text-brand-800" : "text-stone-900")}>{f.q}</span>
                      <span
                        className={clsx(
                          "grid h-8 w-8 flex-none place-items-center rounded-full transition-colors",
                          open ? "bg-brand-600 text-white" : "bg-stone-100 text-stone-600",
                        )}
                      >
                        {open ? <Minus className="h-4 w-4" /> : <Plus className="h-4 w-4" />}
                      </span>
                    </button>
                    {open && (
                      <p className="border-t border-brand-100 bg-brand-50/40 px-5 py-4 pl-[4.25rem] text-sm leading-relaxed text-stone-700">{f.a}</p>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </section>

      </main>
      <AppFooter />
      <ZaloFloatingButton open={zaloOpen} onOpen={() => setZaloOpen(true)} onClose={() => setZaloOpen(false)} />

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
