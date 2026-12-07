// apps/web/src/app/certificates/page.tsx
// Course certificates only (owner decision 2026-12-03, round 3: topic certificates withdrawn). A course is earned
// when every problem of every topic is solved (theory-only course: every lesson marked as learned). "View" asks
// the API to issue it (the server re-checks the work), which gives the verification id (/verify/<id>) and the real
// completion date. The artwork is components/certificates/CertificateArt (A4 landscape, printable / Save as PDF).
"use client";

import { useEffect, useState } from "react";
import { Award, Link2, Lock, Printer, X } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { CertificateArt, useCertificateLabels } from "@/components/certificates/CertificateArt";
import { PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { Certificate, TopicListItem } from "@/lib/api/models";
import { formatDate } from "@/lib/format";
import { AVAILABLE_COURSES, THEORY_ONLY, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";

type Cert = { ref: string; title: string; summary: string; done: number; total: number; theory: boolean };

function CertificateModal({ cert, issued, onClose }: { cert: Cert; issued: Certificate; onClose: () => void }) {
  const { t, lang } = useI18n();
  const base = useCertificateLabels();
  const verifyUrl = typeof window !== "undefined" ? `${window.location.origin}/verify/${issued.id}` : `/verify/${issued.id}`;
  return (
    <div className="fixed inset-0 z-50 grid place-items-center overflow-y-auto bg-stone-900/60 p-4 print:static print:block print:bg-white print:p-0">
      <div className="w-full max-w-5xl print:w-[1123px] print:max-w-none">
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
        <div className="overflow-hidden rounded-xl shadow-2xl print:rounded-none print:shadow-none">
          <CertificateArt
            holder={issued.holder}
            course={issued.title}
            summary={cert.summary}
            dateText={formatDate(issued.issued_at, lang)}
            certId={issued.id}
            verifyText={t("cert.verifyAtUrl", { url: verifyUrl.replace(/^https?:\/\//, "") })}
            labels={{ ...base, completed: t(cert.theory ? "cert.completedLessons" : "cert.completedProblems") }}
          />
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

  useEffect(() => {
    api.topics().then(setTopics).catch(() => setTopics([]));
  }, []);

  async function view(c: Cert) {
    setIssueError(null);
    setIssuing(c.ref);
    try {
      setOpen({ cert: c, issued: await api.issueCertificate(c.ref) });
    } catch (e) {
      setIssueError((e as Error).message);
    } finally {
      setIssuing(null);
    }
  }

  // One certificate per course that has topics.
  const certs: Cert[] = AVAILABLE_COURSES.flatMap((c): Cert[] => {
    const mine = (topics ?? []).filter((tp) => (tp.course ?? "sql") === c.key);
    if (mine.length === 0) return [];
    if (THEORY_ONLY.has(c.key)) {
      return [
        {
          ref: c.key,
          title: courseText(t, c).title,
          summary: t("cert.theorySummary", { lessons: mine.length }),
          done: mine.filter((tp) => tp.lesson_learned).length,
          total: mine.length,
          theory: true,
        },
      ];
    }
    const total = mine.reduce((n, tp) => n + tp.problem_count, 0);
    return [
      {
        ref: c.key,
        title: courseText(t, c).title,
        summary: t("cert.courseSummary", { topics: mine.length, problems: total }),
        done: mine.reduce((n, tp) => n + tp.solved_count, 0),
        total,
        theory: false,
      },
    ];
  });
  const earned = (c: Cert) => c.total > 0 && c.done >= c.total;
  const earnedCount = certs.filter(earned).length;

  return (
    <>
      <AppHeader />
      <main className="page-container py-10 print:hidden">
        <div className="flex flex-wrap items-end justify-between gap-3">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("cert.title")}</h1>
            <p className="mt-1 max-w-2xl text-sm text-stone-500">{t("cert.subtitle")}</p>
          </div>
          {topics && (
            <span className="rounded-full bg-amber-50 px-3 py-1 text-sm font-semibold text-amber-700">
              {t("cert.earnedCount", { n: earnedCount })} / {certs.length}
            </span>
          )}
        </div>
        {!topics && <PageLoading />}
        {topics && (
          <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {certs.map((c) => {
              const ok = earned(c);
              const pct = c.total ? Math.round((100 * c.done) / c.total) : 0;
              return (
                <div
                  key={c.ref}
                  className={clsx(
                    "flex flex-col rounded-2xl border p-5 shadow-sm",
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
                      <div className="text-[11px] font-bold uppercase tracking-wider text-brand-600">{t("cert.course")}</div>
                      <h3 className="font-bold text-stone-900">{c.title}</h3>
                      <p className="text-xs text-stone-500">{c.summary}</p>
                    </div>
                    <span
                      className={clsx(
                        "ml-auto shrink-0 rounded-full px-2 py-0.5 text-[10px] font-bold uppercase",
                        ok ? "bg-amber-100 text-amber-700" : "bg-stone-100 text-stone-500",
                      )}
                    >
                      {t(ok ? "cert.earned" : "cert.locked")}
                    </span>
                  </div>
                  <div className="mt-4 flex items-center gap-3">
                    <div className="h-1.5 flex-1 overflow-hidden rounded-full bg-stone-100">
                      <div className="h-full rounded-full bg-brand-gradient" style={{ width: `${pct}%` }} />
                    </div>
                    <span className="text-xs tabular-nums text-stone-500">
                      {c.done}/{c.total}
                    </span>
                  </div>
                  {ok && (
                    <button
                      onClick={() => void view(c)}
                      disabled={issuing === c.ref}
                      className="mt-4 w-fit rounded-xl bg-brand-gradient px-4 py-2 text-sm font-semibold text-white shadow-sm disabled:opacity-60"
                    >
                      {t("cert.view")}
                    </button>
                  )}
                </div>
              );
            })}
          </div>
        )}
        {issueError && <p className="mt-4 text-sm text-rose-600">{issueError}</p>}
      </main>
      {open && user && <CertificateModal cert={open.cert} issued={open.issued} onClose={() => setOpen(null)} />}
    </>
  );
}
