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
    // Optimistic (speed, 2026-12-16): the button and counts change at once, the server confirms after.
    const base = cache?.data ?? data ?? { counts: {}, mine: [], recent: [] };
    const was = base.mine.includes(course);
    const mine = on ? Array.from(new Set([...base.mine, course])) : base.mine.filter((c) => c !== course);
    const guess = (base.counts[course] ?? 0) + (on === was ? 0 : on ? 1 : -1);
    publish({ ...base, counts: { ...base.counts, [course]: Math.max(0, guess) }, mine }, key);
    try {
      const r = await api.enroll(course, on);
      const now = cache?.data ?? base;
      publish({ ...now, counts: { ...now.counts, [course]: r.count } }, key);
      return r.enrolled;
    } catch (e) {
      publish(base, key); // back to the state before the click
      throw e;
    }
  }

  return {
    data,
    count: (course: CourseKey) => data?.counts[course] ?? null,
    isEnrolled: (course: CourseKey) => !!data?.mine.includes(course),
    setEnrolled,
  };
}
