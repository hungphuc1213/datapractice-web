// apps/web/src/app/certificates/page.tsx
// Course certificates only (owner decision 2026-12-03, round 3: topic certificates withdrawn). A course is earned
// when every problem of every topic is solved (theory-only course: every lesson marked as learned). "View" asks
// the API to issue it (the server re-checks the work), which gives the verification id (/verify/<id>) and the real
// completion date. The dialog (components/certificates/CertificateModal) downloads it as PDF (A4 landscape) or PNG.
"use client";

import { useEffect, useState } from "react";
import { Award, Lock } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { CertificateModal } from "@/components/certificates/CertificateModal";
import { PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { Certificate, TopicListItem } from "@/lib/api/models";
import { AVAILABLE_COURSES, courseText } from "@/lib/courses";
import { courseProgress } from "@/lib/courseProgress";
import { useI18n } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";

type Cert = { ref: string; title: string; summary: string; done: number; total: number; theory: boolean };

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

  // One certificate per course that has topics (rule shared with the completion pop-up: lib/courseProgress).
  const certs: Cert[] = AVAILABLE_COURSES.flatMap((c): Cert[] => {
    const p = courseProgress(c.key, topics ?? []);
    if (!p) return [];
    return [
      {
        ref: c.key,
        title: courseText(t, c).title,
        summary: p.theory
          ? t("cert.theorySummary", { lessons: p.topics })
          : t("cert.courseSummary", { topics: p.topics, problems: p.total }),
        done: p.done,
        total: p.total,
        theory: p.theory,
      },
    ];
  });
  const earned = (c: Cert) => c.total > 0 && c.done >= c.total;
  const earnedCount = certs.filter(earned).length;

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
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
      {open && user && (
        <CertificateModal issued={open.issued} summary={open.cert.summary} theory={open.cert.theory} onClose={() => setOpen(null)} />
      )}
    </>
  );
}
