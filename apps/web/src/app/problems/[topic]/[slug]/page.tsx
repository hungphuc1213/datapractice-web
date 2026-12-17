// apps/web/src/app/problems/[topic]/[slug]/page.tsx
"use client";

import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { usePageTitle } from "@/lib/usePageTitle";
import { AccessGateDialog } from "@/components/AccessGate";
import { AppHeader } from "@/components/AppHeader";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { ProblemWorkspace } from "@/components/workspace/ProblemWorkspace";
import { api, ApiError } from "@/lib/api/client";
import type { ProblemDetail } from "@/lib/api/models";

export default function ProblemPage() {
  const { slug } = useParams<{ topic: string; slug: string }>();
  const [problem, setProblem] = useState<ProblemDetail | null>(null);
  usePageTitle(problem?.title);
  const [error, setError] = useState<string | null>(null);
  const [gate, setGate] = useState<"login" | "premium" | null>(null);

  useEffect(() => {
    setProblem(null);
    setError(null);
    setGate(null);
    api
      .problem(slug)
      .then(setProblem)
      .catch((e: Error) => {
        // Guests and free learners see the sign-in / upgrade dialog instead of an error.
        if (e instanceof ApiError && e.status === 401) setGate("login");
        else if (e instanceof ApiError && e.code === "premium_required") setGate("premium");
        else setError(e.message);
      });
  }, [slug]);

  if (problem) return <ProblemWorkspace key={problem.slug} initial={problem} />;
  return (
    <>
      <AppHeader />
      <main className="page-container">
        {error ? (
          <div className="py-10">
            <ErrorBox message={error} />
          </div>
        ) : gate ? (
          <AccessGateDialog reason={gate} />
        ) : (
          <PageLoading />
        )}
      </main>
    </>
  );
}
