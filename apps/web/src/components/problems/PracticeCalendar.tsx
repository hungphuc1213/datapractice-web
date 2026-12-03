// apps/web/src/components/problems/PracticeCalendar.tsx
// Month calendar of the learner's practice: each day is shaded by how much they did (runs + submits).
"use client";

import { useEffect, useMemo, useState } from "react";
import { ChevronLeft, ChevronRight, Flame, Trophy, CalendarCheck } from "lucide-react";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { Activity, ActivityDay, CourseKey } from "@/lib/api/models";
import Link from "next/link";
import { useI18n, type Key } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";


function iso(d: Date): string {
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

function level(day: ActivityDay | undefined): 0 | 1 | 2 | 3 | 4 {
  if (!day) return 0;
  const n = day.runs + day.submissions;
  if (day.solved > 0 && n >= 6) return 4;
  if (day.solved > 0) return 3;
  if (n >= 3) return 2;
  return n > 0 ? 1 : 0;
}

const LEVEL_CLASS = [
  "bg-stone-100 text-stone-400",
  "bg-brand-100 text-brand-800",
  "bg-brand-200 text-brand-900",
  "bg-brand-500 text-white",
  "bg-brand-gradient-diag text-white",
] as const;

export function PracticeCalendar({ refreshKey = 0, courseKey }: { refreshKey?: number; courseKey?: CourseKey }) {
  const { user, ready } = useAuth();
  const { t } = useI18n();
  if (ready && !user && courseKey) {
    // Guests: an empty calendar says nothing; show what the course teaches instead (UI audit).
    const skills = t(`course.${courseKey}.skills` as Key).split("|").filter(Boolean);
    return (
      <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
        <h2 className="text-sm font-semibold text-stone-900">{t("cal.learnTitle")}</h2>
        <ul className="mt-3 space-y-2 text-sm text-stone-700">
          {skills.map((sk) => (
            <li key={sk} className="flex items-start gap-2">
              <span className="mt-1.5 h-1.5 w-1.5 flex-none rounded-full bg-brand-500" aria-hidden="true" />
              {sk}
            </li>
          ))}
        </ul>
        <p className="mt-4 text-xs text-stone-500">{t("cal.learnHint")}</p>
        <Link href="/login" className="mt-3 inline-block rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white">
          {t("header.signin")}
        </Link>
      </section>
    );
  }
  if (ready && !user) {
    return (
      <section className="rounded-2xl border border-stone-200 bg-white p-5 text-center shadow-sm">
        <h2 className="text-sm font-semibold text-stone-900">{t("cal.title")}</h2>
        <p className="mt-2 text-sm text-stone-500">{t("cal.guest")}</p>
        <Link href="/login" className="mt-4 inline-block rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white">
          {t("header.signin")}
        </Link>
      </section>
    );
  }
  return <SignedInCalendar refreshKey={refreshKey} title={t("cal.title")} />;
}

function SignedInCalendar({ refreshKey, title }: { refreshKey: number; title: string }) {
  const { t } = useI18n();
  const WEEKDAYS = t("cal.weekdays").split("|");
  const tz = useMemo(() => Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC", []);
  const today = useMemo(() => new Date(), []);
  const [month, setMonth] = useState(() => new Date(today.getFullYear(), today.getMonth(), 1));
  const [data, setData] = useState<Activity | null>(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    const first = new Date(month.getFullYear(), month.getMonth(), 1);
    const last = new Date(month.getFullYear(), month.getMonth() + 1, 0);
    setError(false);
    api
      .activity({ from: iso(first), to: iso(last), tz })
      .then(setData)
      .catch(() => setError(true));
  }, [month, tz, refreshKey]);

  const byDate = useMemo(() => new Map((data?.days ?? []).map((d) => [d.date, d])), [data]);
  const cells = useMemo(() => {
    const first = new Date(month.getFullYear(), month.getMonth(), 1);
    const daysInMonth = new Date(month.getFullYear(), month.getMonth() + 1, 0).getDate();
    const lead = (first.getDay() + 6) % 7; // Monday-first grid
    return [
      ...Array.from({ length: lead }, () => null),
      ...Array.from({ length: daysInMonth }, (_, i) => new Date(month.getFullYear(), month.getMonth(), i + 1)),
    ];
  }, [month]);

  const isCurrentMonth = month.getFullYear() === today.getFullYear() && month.getMonth() === today.getMonth();
  const activeDays = data?.days.filter((d) => d.runs + d.submissions > 0).length ?? 0;
  const solvedThisMonth = data?.days.reduce((n, d) => n + d.solved, 0) ?? 0;
  const label = month.toLocaleDateString("en-US", { month: "long", year: "numeric" });

  return (
    <section className="rounded-2xl border border-stone-200 bg-white p-4 shadow-sm">
      <div className="mb-3 flex items-center justify-between">
        <h2 className="text-sm font-semibold text-stone-900">{title}</h2>
        <div className="flex items-center gap-1">
          <button
            onClick={() => setMonth((m) => new Date(m.getFullYear(), m.getMonth() - 1, 1))}
            className="grid h-7 w-7 place-items-center rounded-md text-stone-500 hover:bg-stone-100"
            aria-label={t("cal.prev")}
          >
            <ChevronLeft className="h-4 w-4" />
          </button>
          <span className="min-w-[112px] text-center text-xs font-medium text-stone-700">{label}</span>
          <button
            onClick={() => setMonth((m) => new Date(m.getFullYear(), m.getMonth() + 1, 1))}
            disabled={isCurrentMonth}
            className="grid h-7 w-7 place-items-center rounded-md text-stone-500 hover:bg-stone-100 disabled:opacity-30"
            aria-label={t("cal.next")}
          >
            <ChevronRight className="h-4 w-4" />
          </button>
        </div>
      </div>

      <div className="grid grid-cols-7 gap-1 text-center text-[10px] font-semibold uppercase text-stone-400">
        {WEEKDAYS.map((d) => (
          <span key={d}>{d}</span>
        ))}
      </div>
      <div className="mt-1 grid grid-cols-7 gap-1">
        {cells.map((d, i) => {
          if (!d) return <span key={`blank-${i}`} />;
          const key = iso(d);
          const day = byDate.get(key);
          const lv = level(day);
          const isToday = key === iso(today);
          const future = d > today;
          return (
            <span
              key={key}
              title={
                day
                  ? `${key}: ${day.submissions} submit, ${day.runs} run, ${day.solved} solved`
                  : `${key}: no practice`
              }
              className={clsx(
                "grid aspect-square place-items-center rounded-md text-[11px] font-medium",
                future ? "bg-transparent text-stone-300" : LEVEL_CLASS[lv],
                isToday && "ring-2 ring-brand-600 ring-offset-1",
              )}
            >
              {d.getDate()}
            </span>
          );
        })}
      </div>

      {error && <p className="mt-2 text-xs text-rose-600">{t("cal.error")}</p>}

      <dl className="mt-4 grid grid-cols-3 gap-2 border-t border-stone-100 pt-4 text-center">
        <Stat icon={<Flame className="h-4 w-4 text-orange-500" />} value={data?.current_streak ?? 0} label={t("cal.streak")} />
        <Stat icon={<CalendarCheck className="h-4 w-4 text-brand-600" />} value={activeDays} label={t("cal.active")} />
        <Stat
          icon={<Trophy className="h-4 w-4 text-amber-500" />}
          value={isCurrentMonth ? (data?.total_solved ?? 0) : solvedThisMonth}
          label={isCurrentMonth ? t("cal.total") : t("courses.solved")}
        />
      </dl>
    </section>
  );
}

function Stat({ icon, value, label }: { icon: React.ReactNode; value: number; label: string }) {
  return (
    <div>
      <div className="flex items-center justify-center gap-1 text-lg font-bold text-stone-900">
        {icon}
        {value}
      </div>
      <dt className="text-[11px] text-stone-500">{label}</dt>
    </div>
  );
}
