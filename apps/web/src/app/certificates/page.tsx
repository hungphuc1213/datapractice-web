// apps/web/src/app/certificates/page.tsx
// Certificates are earned client-side from progress: every problem of a topic solved -> topic certificate;
// every topic complete -> course certificate. Printable (browser print / Save as PDF).
// Audit B7: "View" asks the API to issue the certificate (it re-checks the work), which gives a verification id
// (/verify/<id>) and the real completion date, shown in the UI language.
"use client";

import { useEffect, useState } from "react";
import { Award, Link2, Lock, Printer, X } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { Certificate, TopicListItem } from "@/lib/api/models";
import { BRAND, formatDate } from "@/lib/format";
import { AVAILABLE_COURSES, COURSE, THEORY_ONLY, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";

type Cert = { key: string; kind: "course" | "topic"; ref: string; title: string; subtitle: string; done: number; total: number; course?: boolean };

function CertificateView({ cert, issued, onClose }: { cert: Cert; issued: Certificate; onClose: () => void }) {
  const { t, lang } = useI18n();
  const verifyUrl = typeof window !== "undefined" ? `${window.location.origin}/verify/${issued.id}` : `/verify/${issued.id}`;
  return (
    <div className="fixed inset-0 z-50 grid place-items-center overflow-y-auto bg-stone-900/60 p-4 print:static print:bg-white print:p-0">
      <div className="w-full max-w-3xl">
        <div className="mb-3 flex justify-end gap-2 print:hidden">
          <button
            onClick={() => void navigator.clipboard?.writeText(verifyUrl)}
            className="flex items-center gap-1.5 rounded-xl bg-white px-4 py-2 text-sm font-semibold text-stone-800 shadow"
          >
            <Link2 className="h-4 w-4" /> {t("cert.copyLink")}
          </button>
          <button
            onClick={() => window.print()}
            className="flex items-center gap-1.5 rounded-xl bg-white px-4 py-2 text-sm font-semibold text-stone-800 shadow"
          >
            <Printer className="h-4 w-4" /> {t("cert.print")}
          </button>
          <button onClick={onClose} className="flex items-center gap-1.5 rounded-xl bg-white/90 px-3 py-2 text-sm shadow">
            <X className="h-4 w-4" /> {t("cert.close")}
          </button>
        </div>
        <div
          id="certificate"
          className="keep-light relative aspect-[1.414] w-full overflow-hidden rounded-2xl bg-[#fffdf8] p-10 text-center text-stone-800 shadow-2xl print:rounded-none print:shadow-none"
        >
          <div className="absolute inset-3 rounded-xl border-[3px] border-[#974c86]/70" />
          <div className="absolute inset-5 rounded-lg border border-[#af445a]/40" />
          <div className="relative flex h-full flex-col items-center justify-center">
            <span className="grid h-16 w-16 place-items-center rounded-full bg-brand-gradient-diag text-white shadow">
              <Award className="h-8 w-8" />
            </span>
            <p className="mt-4 text-xs font-bold uppercase tracking-[0.35em] text-[#974c86]">{t("cert.ofCompletion")}</p>
            <p className="mt-6 text-sm text-stone-500">{t("cert.certifies")}</p>
            <p className="mt-2 font-serif text-4xl font-bold text-stone-900">{issued.holder}</p>
            <p className="mt-4 text-sm text-stone-500">{t("cert.solvedEvery")}</p>
            <p className="mt-2 text-2xl font-extrabold text-[#8054b3]">{cert.title}</p>
            <p className="mt-1 text-sm text-stone-500">{cert.subtitle}</p>
            <div className="mt-10 flex w-full max-w-md justify-between text-xs text-stone-500">
              <div>
                <div className="font-semibold text-stone-700">{formatDate(issued.issued_at, lang)}</div>
                <div className="mt-1 border-t border-stone-300 pt-1">{t("cert.date")}</div>
              </div>
              <div>
                <div className="font-semibold text-stone-700">{BRAND}</div>
                <div className="mt-1 border-t border-stone-300 pt-1">{t("cert.issuedBy")}</div>
              </div>
            </div>
            <p className="mt-6 text-[11px] text-stone-500">
              {t("cert.idLabel")} <b className="font-mono text-stone-700">{issued.id}</b> · {t("cert.verifyAt")} {verifyUrl}
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default function CertificatesPage() {
  const { t } = useI18n();
  const user = useUser();
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [open, setOpen] = useState<{ cert: Cert; issued: Certificate } | null>(null);
  const [issuing, setIssuing] = useState<string | null>(null);
  const [issueError, setIssueError] = useState<string | null>(null);

  async function view(c: Cert) {
    setIssueError(null);
    setIssuing(c.key);
    try {
      setOpen({ cert: c, issued: await api.issueCertificate(c.kind, c.ref) });
    } catch (e) {
      setIssueError((e as Error).message);
    } finally {
      setIssuing(null);
    }
  }

  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]));
  }, []);

  // Topic certificates are for problem topics; a theory-only course (Data Foundations) only has a course certificate.
  const certs: Cert[] = (topics ?? [])
    .filter((tp) => !THEORY_ONLY.has(tp.course ?? "sql") && tp.problem_count > 0)
    .map((tp) => ({
    key: tp.slug,
    kind: "topic" as const,
    ref: tp.slug,
    title: tp.title,
    subtitle: courseText(t, COURSE[tp.course ?? "sql"]).title,
    done: tp.solved_count,
    total: tp.problem_count,
  }));
  // One course certificate per course that has topics: every problem of every topic solved.
  const courseCerts: Cert[] = AVAILABLE_COURSES.flatMap((c) => {
    const mine = (topics ?? []).filter((tp) => (tp.course ?? "sql") === c.key);
    if (mine.length === 0) return [];
    if (THEORY_ONLY.has(c.key)) {
      // Theory-only course: every lesson (final exam included) marked as learned.
      return [
        {
          key: `course-${c.key}`,
          kind: "course" as const,
          ref: c.key,
          title: courseText(t, c).title,
          subtitle: t("cert.theorySummary", { lessons: mine.length }),
          done: mine.filter((tp) => tp.lesson_learned).length,
          total: mine.length,
          course: true,
        },
      ];
    }
    const total = mine.reduce((n, tp) => n + tp.problem_count, 0);
    return [
      {
        key: `course-${c.key}`,
        kind: "course" as const,
        ref: c.key,
        title: courseText(t, c).title,
        subtitle: t("cert.courseSummary", { topics: mine.length, problems: total }),
        done: mine.reduce((n, tp) => n + tp.solved_count, 0),
        total,
        course: true,
      },
    ];
  });
  const earned = (c: Cert) => c.total > 0 && c.done >= c.total;

  return (
    <>
      <AppHeader />
      <main className="page-container py-10 print:hidden">
        <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("cert.title")}</h1>
        <p className="mt-1 max-w-2xl text-sm text-stone-500">{t("cert.subtitle")}</p>
        {!topics && <PageLoading />}
        {topics && (
          <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {[...courseCerts, ...certs].map((c) => {
              const ok = earned(c);
              const pct = c.total ? Math.round((100 * c.done) / c.total) : 0;
              return (
                <div
                  key={c.key}
                  className={clsx(
                    "flex flex-col rounded-2xl border p-5 shadow-sm",
                    c.course ? "sm:col-span-2 lg:col-span-3" : "",
                    ok ? "border-amber-300 bg-gradient-to-br from-amber-50 to-white" : "border-stone-200 bg-white",
                  )}
                >
                  <div className="flex items-start gap-3">
                    <span
                      className={clsx(
                        "grid h-11 w-11 shrink-0 place-items-center rounded-xl",
                        ok ? "bg-brand-gradient-diag text-white" : "bg-stone-100 text-stone-400",
                      )}
                    >
                      {ok ? <Award className="h-5 w-5" /> : <Lock className="h-5 w-5" />}
                    </span>
                    <div className="min-w-0">
                      {c.course && (
                        <div className="text-[11px] font-bold uppercase tracking-wider text-brand-600">{t("cert.course")}</div>
                      )}
                      <h3 className="font-bold text-stone-900">{c.title}</h3>
                      <p className="text-xs text-stone-500">{t("cert.progress", { done: c.done, total: c.total })}</p>
                    </div>
                    <span
                      className={clsx(
                        "ml-auto rounded-full px-2 py-0.5 text-[10px] font-bold uppercase",
                        ok ? "bg-amber-100 text-amber-700" : "bg-stone-100 text-stone-500",
                      )}
                    >
                      {t(ok ? "cert.earned" : "cert.locked")}
                    </span>
                  </div>
                  <div className="mt-4 h-1.5 overflow-hidden rounded-full bg-stone-100">
                    <div className="h-full rounded-full bg-brand-gradient" style={{ width: `${pct}%` }} />
                  </div>
                  {ok && (
                    <button
                      onClick={() => void view(c)}
                      disabled={issuing === c.key}
                      className="mt-4 w-fit rounded-xl bg-brand-gradient px-4 py-2 text-sm font-semibold text-white shadow-sm"
                    >
                      {t("cert.view")}
                    </button>
                  )}
                </div>
              );
            })}
          </div>
        )}
      </main>
      {issueError && (
        <p className="page-container -mt-6 pb-6 text-sm text-rose-600 print:hidden">{issueError}</p>
      )}
      {open && user && <CertificateView cert={open.cert} issued={open.issued} onClose={() => setOpen(null)} />}
    </>
  );
}
