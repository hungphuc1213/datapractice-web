// apps/web/src/lib/courseProgress.ts
// Course-certificate progress, shared by /certificates and the completion pop-up (CourseCompletionWatcher).
// Same rule as the API (services/certificates.py): every problem of the course solved; theory-only course
// (no problems): every lesson marked as learned.
import type { CourseKey, TopicListItem } from "./api/models";
import { THEORY_ONLY } from "./courses";

export interface CourseProgress {
  done: number;
  total: number;
  theory: boolean;
  topics: number;
  earned: boolean;
}

export function courseProgress(course: CourseKey, topics: TopicListItem[]): CourseProgress | null {
  const mine = topics.filter((tp) => (tp.course ?? "sql") === course);
  if (mine.length === 0) return null;
  const problems = mine.reduce((n, tp) => n + tp.problem_count, 0);
  const theory = THEORY_ONLY.has(course) || problems === 0;
  const done = theory ? mine.filter((tp) => tp.lesson_learned).length : mine.reduce((n, tp) => n + tp.solved_count, 0);
  const total = theory ? mine.length : problems;
  return { done, total, theory, topics: mine.length, earned: total > 0 && done >= total };
}

/** What just happened on the course's work: an accepted submit, or a graded quiz (quizzesDone: every quiz of
 *  that lesson now has an attempt). */
export interface ProgressDetail {
  course: CourseKey;
  topic: string;
  kind: "solve" | "quiz";
  quizzesDone?: boolean;
}

/** Event fired after progress that can complete a course. The certificate pop-up opens only when it comes from
 *  the course's LAST topic (owner rule 2026-12-17): its final problem accepted, or — when the last topic has no
 *  problems (theory course) — its quizzes all done. */
export const PROGRESS_EVENT = "lydata:course-progress";

export function notifyCourseProgress(detail: Partial<ProgressDetail> & { course?: CourseKey | null }) {
  if (!detail.course || !detail.topic || !detail.kind || typeof window === "undefined") return;
  window.dispatchEvent(new CustomEvent(PROGRESS_EVENT, { detail }));
}
