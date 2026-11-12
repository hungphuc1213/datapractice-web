// apps/web/src/app/problems/[topic]/[slug]/page.tsx
"use client";

import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { AppHeader } from "@/components/AppHeader";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { ProblemWorkspace } from "@/components/workspace/ProblemWorkspace";
import { api } from "@/lib/api/client";
import type { ProblemDetail } from "@/lib/api/models";

export default function ProblemPage() {
  const { slug } = useParams<{ topic: string; slug: string }>();
  const [problem, setProblem] = useState<ProblemDetail | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setProblem(null);
    setError(null);
    api.problem(slug).then(setProblem).catch((e: Error) => setError(e.message));
  }, [slug]);

  if (problem) return <ProblemWorkspace key={problem.slug} initial={problem} />;
  return (
    <>
      <AppHeader />
      <main className="mx-auto max-w-6xl px-6">{error ? <div className="py-10"><ErrorBox message={error} /></div> : <PageLoading />}</main>
    </>
  );
}
