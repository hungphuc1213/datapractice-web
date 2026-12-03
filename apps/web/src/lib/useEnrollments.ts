// apps/web/src/lib/useEnrollments.ts
// Course enrollments shared by every component on the page (catalog cards, course hero, toasts):
// one GET /courses/enrollments per sign-in state, updated in place when the learner enrolls.
"use client";

import { useEffect, useState } from "react";
import { api } from "./api/client";
import type { CourseKey, Enrollments } from "./api/models";
import { useUser } from "./useUser";

let cache: { key: string; data: Enrollments } | null = null;
let inflight: { key: string; promise: Promise<Enrollments> } | null = null;
const listeners = new Set<(d: Enrollments) => void>();

function publish(d: Enrollments, key: string) {
  cache = { key, data: d };
  listeners.forEach((fn) => fn(d));
}

export function useEnrollments() {
  const user = useUser();
  const key = user?.id ?? "guest";
  const [data, setData] = useState<Enrollments | null>(cache?.key === key ? cache.data : null);

  useEffect(() => {
    listeners.add(setData);
    if (cache?.key === key) setData(cache.data);
    else {
      if (inflight?.key !== key) inflight = { key, promise: api.enrollments() };
      inflight.promise.then((d) => publish(d, key)).catch(() => undefined);
    }
    return () => {
      listeners.delete(setData);
    };
  }, [key]);

  /** Enroll / leave; returns the new state. Callers make sure the learner is signed in. */
  async function setEnrolled(course: CourseKey, on: boolean): Promise<boolean> {
    const r = await api.enroll(course, on);
    const base = cache?.data ?? data ?? { counts: {}, mine: [], recent: [] };
    const mine = on ? Array.from(new Set([...base.mine, course])) : base.mine.filter((c) => c !== course);
    publish({ ...base, counts: { ...base.counts, [course]: r.count }, mine }, key);
    return r.enrolled;
  }

  return {
    data,
    count: (course: CourseKey) => data?.counts[course] ?? null,
    isEnrolled: (course: CourseKey) => !!data?.mine.includes(course),
    setEnrolled,
  };
}
