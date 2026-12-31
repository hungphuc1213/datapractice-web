// apps/web/src/app/courses/intermediate-power-bi/dax-formulas/page.tsx
// DAX formula summary of Intermediate Power BI, by topic (Premium, owner request 2026-12-28). The API sends the code only
// to Premium learners; everyone else sees the list of formulas. ?topic is not used: sections have anchors.
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { AlertTriangle, BookOpen, ChevronRight, Lock, Monitor, Search, Sparkles } from "lucide-react";
import { useGate } from "@/components/AccessGate";
import { AppFooter } from "@/components/AppFooter";
import { AppHeader } from "@/components/AppHeader";
import { CodeBlock } from "@/components/CodeBlock";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { DaxReference } from "@/lib/api/models";
import { COURSE, DAX_FORMULAS_HREF, courseHref, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";
import { usePageTitle } from "@/lib/usePageTitle";

const BASE = `Revenue =
CALCULATE ( SUM ( fact_orders[sales_amount] ), fact_orders[status] = "Completed" )`;

/** Lower case without Vietnamese accents: "ty trong" finds "Tỷ trọng". */
const plain = (s: string) => s.toLowerCase().replace(/đ/g, "d").normalize("NFD").replace(/[\u0300-\u036f]/g, "");

function Code({ children }: { children: string }) {
  return (
    <div className="prose max-w-none prose-pre:m-0 prose-pre:rounded-xl prose-pre:bg-ink-800 prose-pre:whitespace-pre-wrap prose-pre:break-words prose-pre:pr-20 prose-pre:text-[13px] prose-pre:leading-relaxed [&_pre_code]:text-stone-100">
      <CodeBlock>
        <code className="language-dax">{children}</code>
      </CodeBlock>
    </div>
  );
}

export default function DaxFormulasPage() {
  const { t, lang } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  const [data, setData] = useState<DaxReference | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [q, setQ] = useState("");
  usePageTitle(t("dax.title"));

  useEffect(() => {
    setError(null);
    api.daxReference().then(setData).catch((e: Error) => setError(e.message));
  }, [lang, user?.id]);

  const sections = useMemo(() => {
    const words = plain(q).split(/\s+/).filter(Boolean);
    return (data?.sections ?? [])
      .map((s) => ({
        ...s,
        formulas: s.formulas.filter((f) => {
          const hay = plain(`${s.title} ${f.name} ${f.use} ${f.code}`);
          return words.every((w) => hay.includes(w));
        }),
      }))
      .filter((s) => s.formulas.length > 0);
  }, [data, q]);
  const locked = data?.access === "locked";
  const course = COURSE.pbii;

  return (
    <>
      <AppHeader />
      <main className="page-container py-8">
        <nav className="mb-3 flex items-center gap-1 text-[13px] text-stone-500">
          <Link href={courseHref(course)} className="hover:text-brand-700">
            {courseText(t, course).title}
          </Link>
          <ChevronRight className="h-3.5 w-3.5" aria-hidden="true" />
          <span className="text-stone-700">DAX</span>
        </nav>
        <h1 className="text-2xl font-bold text-stone-900 sm:text-3xl">{t("dax.title")}</h1>
        <p className="mt-2 max-w-2xl text-[15px] text-stone-600">{t("dax.subtitle")}</p>
        {error && <ErrorBox message={error} />}
        {!data && !error && <PageLoading />}
        {data && (
          <div className="mt-6 grid gap-8 lg:grid-cols-[230px_minmax(0,1fr)]">
            <aside className="lg:sticky lg:top-20 lg:self-start">
              <label className="relative block">
                <Search className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-stone-400" aria-hidden="true" />
                <input
                  type="search"
                  value={q}
                  onChange={(e) => setQ(e.target.value)}
                  placeholder={t("dax.search")}
                  aria-label={t("dax.search")}
                  className="w-full rounded-xl border border-stone-300 bg-white py-2 pl-9 pr-3 text-sm text-stone-900 outline-none focus:border-brand-400 focus:ring-1 focus:ring-brand-300"
                />
              </label>
              <nav aria-label={t("dax.topics")} className="mt-4 hidden lg:block">
                <ul className="space-y-0.5">
                  {sections.map((s) => (
                    <li key={s.slug}>
                      <a href={`#${s.slug}`} className="flex items-baseline justify-between gap-2 rounded-lg px-3 py-1.5 text-[13.5px] text-stone-700 hover:bg-brand-50 hover:text-brand-800">
                        <span>{s.title}</span>
                        <span className="text-xs tabular-nums text-stone-400">{s.formulas.length}</span>
                      </a>
                    </li>
                  ))}
                </ul>
              </nav>
            </aside>

            <div className="min-w-0 space-y-10">
              {locked ? (
                <div className="rounded-2xl border border-amber-200 bg-amber-50 p-5">
                  <p className="flex items-center gap-2 font-bold text-amber-900">
                    <Lock className="h-4 w-4" aria-hidden="true" /> {t("dax.lockedTitle")}
                  </p>
                  <p className="mt-1 text-sm text-amber-900/80">{t("dax.lockedBody")}</p>
                  <div className="mt-3 flex flex-wrap gap-2">
                    <Link href="/pricing" className="inline-flex items-center gap-1.5 rounded-xl bg-brand-gradient px-4 py-2 text-sm font-bold text-white shadow-sm hover:brightness-110">
                      <Sparkles className="h-4 w-4" aria-hidden="true" /> {t("lesson.lockedCta")}
                    </Link>
                    {!user && (
                      <button onClick={() => openGate("login", DAX_FORMULAS_HREF)} className="rounded-xl bg-white px-4 py-2 text-sm font-semibold text-stone-800 ring-1 ring-stone-200">
                        {t("lesson.lockedLogin")}
                      </button>
                    )}
                  </div>
                </div>
              ) : (
                !q && (
                  <div>
                    <p className="mb-2 text-sm text-stone-600">{t("dax.base")}</p>
                    <Code>{BASE}</Code>
                  </div>
                )
              )}
              {sections.length === 0 && <p className="text-sm text-stone-500">{t("dax.none")}</p>}
              {sections.map((s) => (
                <section key={s.slug} id={s.slug} className="scroll-mt-20">
                  <div className="mb-3 flex flex-wrap items-baseline justify-between gap-x-4 gap-y-1">
                    <h2 className="text-lg font-bold text-stone-900">{s.title}</h2>
                    {s.has_lesson && !locked && (
                      <Link href={`/lessons/${s.slug}`} className="inline-flex items-center gap-1.5 text-[13px] font-semibold text-brand-700 hover:underline">
                        <BookOpen className="h-3.5 w-3.5" aria-hidden="true" /> {t("dax.lesson")}
                      </Link>
                    )}
                  </div>
                  <ul className={locked ? "divide-y divide-stone-100 rounded-2xl border border-stone-200 bg-white" : "space-y-4"}>
                    {s.formulas.map((f) => (
                      <li key={f.name} className={locked ? "px-5 py-3" : "rounded-2xl border border-stone-200 bg-white p-5 shadow-sm"}>
                        <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
                          <h3 className="text-[15px] font-semibold text-stone-900">{f.name}</h3>
                          {f.desktop && (
                            <span title={t("dax.desktopHint")} className="inline-flex items-center gap-1 rounded-full bg-stone-100 px-2 py-0.5 text-[11.5px] font-medium text-stone-600">
                              <Monitor className="h-3 w-3" aria-hidden="true" /> {t("dax.desktop")}
                            </span>
                          )}
                        </div>
                        <p className="mt-1 text-sm text-stone-600">{f.use}</p>
                        {f.code && (
                          <div className="mt-3">
                            <Code>{f.code}</Code>
                          </div>
                        )}
                        {f.note && (
                          <p className="mt-3 flex gap-2 text-[13.5px] leading-snug text-stone-700">
                            <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-amber-600" aria-hidden="true" />
                            <span>
                              <b className="font-semibold">{t("dax.watch")}:</b> {f.note}
                            </span>
                          </p>
                        )}
                      </li>
                    ))}
                  </ul>
                </section>
              ))}
            </div>
          </div>
        )}
      </main>
      <AppFooter />
    </>
  );
}
