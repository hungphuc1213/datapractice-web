// apps/web/src/components/certificates/CourseCompletionWatcher.tsx
// Shows the course certificate the moment a learner completes a course (owner request 2026-12-17).
// Pages fire notifyCourseProgress after an accepted submit or a graded quiz. The pop-up opens only when that work
// finishes the course's LAST topic (its last problem, or its quizzes for a lesson-only last topic) and the whole
// course is complete; this listener re-reads the course's progress and then asks the API to issue the certificate (the server
// checks the work again) and opens it with a congratulation banner. Shown once per learner and course on this
// browser (localStorage); the certificate itself stays available on /certificates.
"use client";

import { useEffect, useState } from "react";
import { CertificateModal } from "./CertificateModal";
import { api } from "@/lib/api/client";
import type { Certificate } from "@/lib/api/models";
import { PROGRESS_EVENT, courseProgress, type ProgressDetail } from "@/lib/courseProgress";
import { useI18n } from "@/lib/i18n";
import { loadDraft, saveDraft } from "@/lib/storage";
import { useUser } from "@/lib/useUser";

type Open = { issued: Certificate; summary: string; theory: boolean };

export function CourseCompletionWatcher() {
  const user = useUser();
  const { t } = useI18n();
  const [open, setOpen] = useState<Open | null>(null);

  useEffect(() => {
    if (!user) return;
    let busy = false;
    async function check({ course, topic, kind, quizzesDone }: ProgressDetail) {
      const key = `cert-shown:${user!.id}:${course}`;
      if (busy || loadDraft(key)) return;
      busy = true;
      try {
        const list = await api.topics(course); // course order
        const last = list[list.length - 1];
        if (!last || last.slug !== topic) return; // not the final topic of the course
        const lastDone = last.problem_count > 0 ? kind === "solve" : kind === "quiz" && !!quizzesDone;
        if (!lastDone) return;
        const p = courseProgress(course, list);
        if (!p?.earned) return;
        const issued = await api.issueCertificate(course);
        saveDraft(key, "1");
        const summary = p.theory
          ? t("cert.theorySummary", { lessons: p.topics })
          : t("cert.courseSummary", { topics: p.topics, problems: p.total });
        setOpen({ issued, summary, theory: p.theory });
      } catch {
        // not earned on the server yet, or offline: nothing to show
      } finally {
        busy = false;
      }
    }
    const onProgress = (e: Event) => void check((e as CustomEvent<ProgressDetail>).detail);
    window.addEventListener(PROGRESS_EVENT, onProgress);
    return () => window.removeEventListener(PROGRESS_EVENT, onProgress);
  }, [user, t]);

  if (!open) return null;
  return <CertificateModal issued={open.issued} summary={open.summary} theory={open.theory} celebrate onClose={() => setOpen(null)} />;
}
