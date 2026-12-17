// apps/web/src/components/courses/EnrollToast.tsx
// Opening a course hub enrolls a signed-in learner (decision 2026-11-27: signing in alone does not enroll, opening a
// course does). A small bottom-right card confirms the learner's OWN enrollment once and hides after 4 s.
// Other learners' enrollments are no longer shown (audit A2 / UI: the feed exposed names and covered the filters).
// Admins are never enrolled, so browsing courses does not inflate the counts.
"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { UserPlus, X } from "lucide-react";
import type { CourseKey, RecentEnrollment } from "@/lib/api/models";
import { COURSE, courseText } from "@/lib/courses";
import { avatarColor, avatarLetter } from "@/lib/avatar";
import { timeAgo } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import { prefersReducedMotion } from "@/lib/motion";
import { useEnrollments } from "@/lib/useEnrollments";
import { useUser } from "@/lib/useUser";

const FIRST_MS = 600;
const SHOW_MS = 4000;

export function EnrollToast({ courseKey }: { courseKey: CourseKey }) {
  const { t } = useI18n();
  const user = useUser();
  const enrollments = useEnrollments();
  const { data } = enrollments;
  const [self, setSelf] = useState<RecentEnrollment | null>(null);
  const tried = useRef(false);

  // Auto-enroll once per visit: signed-in student, enrollments loaded, not enrolled yet.
  useEffect(() => {
    if (tried.current || !user || user.role !== "student" || !data || enrollments.isEnrolled(courseKey)) return;
    tried.current = true;
    enrollments
      .setEnrolled(courseKey, true)
      .then((on) => {
        if (on) setSelf({ course: courseKey, name: user.public_name, enrolled_at: new Date().toISOString() });
      })
      .catch(() => undefined);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [user, data, courseKey]);

  const items = useMemo(() => (self ? [self] : []), [self]);
  const [index, setIndex] = useState(0);
  const [visible, setVisible] = useState(false);
  const [closed, setClosed] = useState(false);

  useEffect(() => {
    if (closed || items.length === 0) return;
    let timer = window.setTimeout(() => {
      setIndex(0);
      setVisible(true);
      timer = window.setTimeout(() => setVisible(false), SHOW_MS); // shown once
    }, FIRST_MS);
    return () => window.clearTimeout(timer);
  }, [items, closed]);

  if (closed || items.length === 0) return null;
  const item = items[Math.min(index, items.length - 1)];
  const title = courseText(t, COURSE[item.course as CourseKey] ?? COURSE[courseKey]).title;
  return (
    <div
      role="status"
      aria-live="polite"
      className={`fixed bottom-20 right-4 z-30 w-[340px] max-w-[calc(100vw-2rem)] rounded-2xl border border-stone-200 bg-white p-4 pr-9 shadow-xl transition-all duration-500 lg:bottom-6 ${
        visible ? "translate-y-0 opacity-100" : "pointer-events-none translate-y-3 opacity-0"
      } ${prefersReducedMotion() ? "!transition-none" : ""}`}
    >
      <div className="flex items-start gap-3">
        <span className="relative flex-none" aria-hidden="true">
          <span
            className="grid h-11 w-11 place-items-center rounded-full text-lg font-semibold text-white"
            style={{ background: avatarColor(item.name) }}
          >
            {avatarLetter(item.name)}
          </span>
          <span className="absolute -bottom-0.5 -right-0.5 grid h-5 w-5 place-items-center rounded-full bg-emerald-50 text-emerald-700 ring-2 ring-white">
            <UserPlus className="h-3 w-3" />
          </span>
        </span>
        <span className="min-w-0 text-sm leading-snug">
          <span className="text-stone-600">
            <b className="text-stone-900">{t("enroll.you")}</b> {t("enroll.youJoined")}
          </span>
          <span className="mt-0.5 block font-bold text-emerald-800">{title}</span>
          <span className="mt-1 block text-xs text-stone-400">
            {timeAgo(item.enrolled_at, t)} · {t("enroll.activity")}
          </span>
        </span>
      </div>
      <button
        onClick={() => setClosed(true)}
        className="absolute right-2.5 top-2.5 rounded-full p-1 text-stone-400 hover:bg-stone-100 hover:text-stone-700"
        aria-label={t("quiz.close")}
      >
        <X className="h-4 w-4" />
      </button>
    </div>
  );
}
