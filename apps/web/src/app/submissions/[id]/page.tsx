// apps/web/src/app/submissions/[id]/page.tsx
"use client";

import { formatDateTime } from "@/lib/format";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { ArrowLeft } from "lucide-react";
import { AppHeader } from "@/components/AppHeader";
import { SubmissionResult } from "@/components/SubmissionResult";
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { api, waitForSubmission } from "@/lib/api/client";
import type { ProblemDetail, Submission } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";
import { PbiCode } from "@/components/workspace/PbiSolution";

export default function SubmissionPage() {
  const { id } = useParams<{ id: string }>();
  const { t } = useI18n();
  const [sub, setSub] = useState<Submission | null>(null);
  const [problem, setProblem] = useState<ProblemDetail | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let alive = true;
    (async () => {
      let s = await api.submission(id);
      if (!alive) return;
      setSub(s);
      api.problem(s.problem_slug).then((p) => alive && setProblem(p)).catch(() => undefined);
      if (s.status === "queued" || s.status === "running") {
        s = await waitForSubmission(id, s.poll_after_ms ?? 1000, (u) => alive && setSub(u));
        if (alive) setSub(s);
      }
    })().catch((e: Error) => alive && setError(e.message));
    return () => {
      alive = false;
    };
  }, [id]);

  const pending = sub && (sub.status === "queued" || sub.status === "running");

  return (
    <>
      <AppHeader />
      <main className="page-container py-8">
        <Link href="/submissions" className="mb-4 inline-flex items-center gap-1 text-sm text-stone-500 hover:text-stone-900">
          <ArrowLeft className="h-4 w-4" /> {t("user.submissions")}
        </Link>
        {error && <ErrorBox message={error} />}
        {!sub && !error && <PageLoading />}
        {sub && (
          <div className="space-y-6">
            <div>
              <h1 className="text-xl font-bold">
                {problem ? (
                  <Link href={`/problems/${problem.topic.slug}/${problem.slug}`} className="hover:text-brand-600">
                    {problem.title}
                  </Link>
                ) : (
                  sub.problem_slug
                )}
              </h1>
              <p className="mt-1 text-sm text-stone-500">
                <span>{t(sub.mode === "run" ? "mode.run" : "mode.submit")}</span> · {formatDateTime(sub.created_at)} ·
                v{sub.problem_version}
              </p>
            </div>
            <section className="rounded-xl border border-stone-200 p-5">
              {pending ? (
                <div className="flex items-center gap-2 text-sm text-stone-600">
                  <Spinner /> {sub.status === "queued" ? t("out.queue") : t("wssub.grading")}
                </div>
              ) : (
                <SubmissionResult sub={sub} problemType={problem?.type ?? "sql"} />
              )}
            </section>
            <section>
              <h2 className="mb-2 text-sm font-semibold text-stone-700">{t("sub.code")}</h2>
              {problem?.type === "pbi" ? (
                <PbiCode code={sub.code} />
              ) : (
                <pre className="overflow-x-auto rounded-xl border border-stone-200 bg-stone-50 p-4 font-mono text-[13px] leading-relaxed">
                  {sub.code}
                </pre>
              )}
            </section>
          </div>
        )}
      </main>
    </>
  );
}
