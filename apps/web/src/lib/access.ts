// apps/web/src/lib/access.ts
// Course-level view of topic access (GET /topics gives free / premium per topic; the free list lives in
// apps/api/app/core/config.py `free_topics`). A course is "free" or "premium" as a whole, or "partial".
import type { TopicListItem } from "@/lib/api/models";

export type CourseAccessMode = "free" | "premium" | "partial";

export interface CourseAccessInfo {
  mode: CourseAccessMode;
  freePositions: number[]; // 1-based positions (course order) of the free topics
  total: number;
}

/** `topics` = the topics of ONE course, in course order (GET /topics already returns them sorted). */
export function courseAccess(topics: TopicListItem[]): CourseAccessInfo {
  const sorted = topics;
  const freePositions = sorted.flatMap((tp, i) => (tp.access === "free" ? [i + 1] : []));
  const mode: CourseAccessMode = freePositions.length === 0 ? "premium" : freePositions.length === sorted.length ? "free" : "partial";
  return { mode, freePositions, total: sorted.length };
}

/** [1, 2, 3, 6, 7] -> "1–3, 6, 7" */
export function formatPositions(pos: number[]): string {
  const out: string[] = [];
  for (let i = 0; i < pos.length; ) {
    let j = i;
    while (j + 1 < pos.length && pos[j + 1] === pos[j] + 1) j++;
    out.push(j - i >= 2 ? `${pos[i]}–${pos[j]}` : pos.slice(i, j + 1).join(", "));
    i = j + 1;
  }
  return out.join(", ");
}
