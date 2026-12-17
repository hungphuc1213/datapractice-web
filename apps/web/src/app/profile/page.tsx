// apps/web/src/app/profile/page.tsx
// Learner profile (redesigned 2026-12-03 after an owner reference: cover banner, round avatar overlapping it, name +
// contact line, "Edit profile" top right, a 4-figure stats strip inside the same card; below, a progress table
// with search / course filter on the left and difficulty + account cards on the right).
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { Award, CalendarDays, Camera, Crown, ImagePlus, Mail, Pencil, Search, UserRound } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { PageLoading } from "@/components/ui/States";
import { EditProfileDialog } from "@/components/profile/EditProfileDialog";
import { UserAvatar } from "@/components/profile/UserAvatar";
import { ProfileCover } from "@/components/profile/covers";
import { api } from "@/lib/api/client";
import type { Difficulty, ProblemListItem, TopicListItem } from "@/lib/api/models";
import { AVAILABLE_COURSES, COURSE, THEORY_ONLY, courseText, topicHref } from "@/lib/courses";
import { formatDate } from "@/lib/format";
import { useI18n, type Key } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";

const DIFF: { id: Difficulty; bar: string }[] = [
  { id: "easy", bar: "bg-emerald-500" },
  { id: "medium", bar: "bg-amber-500" },
  { id: "hard", bar: "bg-rose-500" },
];
const ROWS = 8;
type Status = "done" | "doing" | "todo";

function topicStatus(tp: TopicListItem): Status {
  if (tp.problem_count === 0) return tp.lesson_learned ? "done" : "todo";
  if (tp.solved_count >= tp.problem_count) return "done";
  return tp.solved_count > 0 ? "doing" : "todo";
}

const PILL: Record<Status, string> = {
  done: "bg-emerald-50 text-emerald-700 ring-emerald-200",
  doing: "bg-amber-50 text-amber-700 ring-amber-200",
  todo: "bg-stone-100 text-stone-500 ring-stone-200",
};

export default function ProfilePage() {
  const { t, lang } = useI18n();
  const { user } = useAuth();
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  const [problems, setProblems] = useState<ProblemListItem[]>([]);
  const [points, setPoints] = useState<number | null>(null);
  const [streak, setStreak] = useState<number | null>(null);
  const [query, setQuery] = useState("");
  const [course, setCourse] = useState<string>("all");
  const [showAll, setShowAll] = useState(false);
  const [editing, setEditing] = useState(false);

  useEffect(() => {
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC";
    api.topics().then(setTopics).catch(() => setTopics([]));
    api.problems().then(setProblems).catch(() => undefined);
    api.rankings("all", tz).then((r) => setPoints(r.me?.points ?? 0)).catch(() => setPoints(0));
    const today = new Date();
    const iso = (d: Date) => d.toISOString().slice(0, 10);
    api
      .activity({ from: iso(new Date(today.getFullYear(), today.getMonth(), 1)), to: iso(today), tz })
      .then((a) => setStreak(a.current_streak))
      .catch(() => setStreak(0));
  }, []);

  const byDiff = useMemo(() => {
    const out: Record<Difficulty, { solved: number; total: number }> = {
      easy: { solved: 0, total: 0 },
      medium: { solved: 0, total: 0 },
      hard: { solved: 0, total: 0 },
    };
    problems.forEach((p) => {
      out[p.difficulty].total++;
      if (p.status === "solved") out[p.difficulty].solved++;
    });
    return out;
  }, [problems]);

  // Courses present in the catalog (filter options) and earned course certificates (same rule as /certificates).
  const courses = useMemo(
    () => AVAILABLE_COURSES.filter((c) => (topics ?? []).some((tp) => (tp.course ?? "sql") === c.key)),
    [topics],
  );
  const certificates = useMemo(
    () =>
      courses.filter((c) => {
        const mine = (topics ?? []).filter((tp) => (tp.course ?? "sql") === c.key);
        if (THEORY_ONLY.has(c.key)) return mine.every((tp) => tp.lesson_learned);
        const total = mine.reduce((n, tp) => n + tp.problem_count, 0);
        return total > 0 && mine.reduce((n, tp) => n + tp.solved_count, 0) >= total;
      }).length,
    [courses, topics],
  );

  if (!user || !topics) {
    return (
      <>
        <AppHeader />
        <main className="page-container">
          <PageLoading />
        </main>
      </>
    );
  }
  const solved = topics.reduce((n, tp) => n + tp.solved_count, 0);
  const total = topics.reduce((n, tp) => n + tp.problem_count, 0);
  const q = query.trim().toLowerCase();
  const filtered = topics.filter(
    (tp) => (course === "all" || (tp.course ?? "sql") === course) && (!q || tp.title.toLowerCase().includes(q)),
  );
  const rows = showAll ? filtered : filtered.slice(0, ROWS);
  const name = user.full_name || user.email;
  const stats: { label: Key; value: string }[] = [
    { label: "profile.solved", value: `${solved} / ${total}` },
    { label: "profile.points", value: points === null ? "–" : String(points) },
    { label: "profile.streak", value: streak === null ? "–" : String(streak) },
    { label: "profile.certificates", value: `${certificates} / ${courses.length}` },
  ];

  return (
    <>
      <AppHeader />
      <main className="page-container py-8">
        {/* Identity card (owner reference 2026-12-03): wide cover, round photo overlapping it on the left, name and
            a one-line meta row beside it, "Edit profile" on the right; stats strip underneath. */}
        <section className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
          <div className="relative">
            <ProfileCover user={user} />
            <button
              type="button"
              onClick={() => setEditing(true)}
              className="absolute right-3 top-3 flex items-center gap-1.5 rounded-lg bg-black/45 px-3 py-1.5 text-xs font-semibold text-white backdrop-blur-sm hover:bg-black/60"
            >
              <ImagePlus className="h-4 w-4" /> {t("cover.edit")}
            </button>
          </div>
          <div className="flex flex-wrap items-start gap-x-5 gap-y-3 px-5 pb-5 sm:px-7">
            <button
              type="button"
              onClick={() => setEditing(true)}
              className="group relative -mt-12 shrink-0 rounded-full sm:-mt-14"
              aria-label={t("profile.changeAvatar")}
            >
              <UserAvatar user={user} className="h-24 w-24 shadow-md ring-4 ring-white sm:h-28 sm:w-28" textClassName="text-3xl" />
              <span className="absolute bottom-1 right-1 grid h-8 w-8 place-items-center rounded-full border-2 border-white bg-stone-900/80 text-white opacity-90 transition group-hover:opacity-100">
                <Camera className="h-4 w-4" />
              </span>
            </button>
            <div className="min-w-0 flex-1 pt-3">
              <h1 className="flex items-center gap-2 text-xl font-bold text-stone-900 sm:text-2xl">
                <span className="truncate">{name}</span>
                {user.has_premium && <Crown className="h-5 w-5 shrink-0 text-amber-500" aria-label="Premium" />}
              </h1>
              <p className="mt-1 flex flex-wrap items-center gap-x-5 gap-y-1 text-sm text-stone-500">
                <span className="flex items-center gap-1.5 font-medium text-stone-600" title={t("name.preview")}>
                  {/* Public name (what other learners see), not a @handle: it can contain spaces and dots */}
                  <UserRound className="h-4 w-4" aria-hidden="true" /> {user.public_name || name}
                </span>
                <span className="flex items-center gap-1.5">
                  <Mail className="h-4 w-4" /> {user.email}
                </span>
                {user.created_at && (
                  <span className="flex items-center gap-1.5">
                    <CalendarDays className="h-4 w-4" /> {t("profile.memberSince")} {formatDate(user.created_at, lang)}
                  </span>
                )}
                <span>
                  {t("profile.plan")}: <b className="font-semibold text-stone-700">{t(user.has_premium ? "profile.planPremium" : "profile.planFree")}</b>
                </span>
              </p>
            </div>
            <button
              type="button"
              onClick={() => setEditing(true)}
              className="mt-3 flex items-center gap-1.5 rounded-lg border border-stone-300 bg-white px-3.5 py-1.5 text-sm font-medium text-stone-700 hover:border-brand-400 hover:text-brand-700"
            >
              <Pencil className="h-4 w-4" /> {t("profile.edit")}
            </button>
          </div>
          <dl className="grid grid-cols-2 border-t border-stone-100 sm:grid-cols-4 sm:divide-x sm:divide-stone-100">
            {stats.map((s, i) => (
              <div key={s.label} className={clsx("px-4 py-5 text-center", i < 2 && "border-b border-stone-100 sm:border-b-0", i % 2 === 0 && "border-r border-stone-100 sm:border-r-0")}>
                <dd className="text-2xl font-extrabold tabular-nums text-stone-900">{s.value}</dd>
                <dt className="mt-1 text-xs text-stone-500">{t(s.label)}</dt>
              </div>
            ))}
          </dl>
        </section>

        <div className="mt-6 grid gap-6 lg:grid-cols-[minmax(0,1fr)_340px]">
          {/* Progress table */}
          <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <h2 className="font-bold text-stone-900">
                {t("profile.topics")} <span className="ml-1 rounded-full bg-stone-100 px-2 py-0.5 text-xs font-semibold text-stone-500">{filtered.length}</span>
              </h2>
              <div className="flex flex-wrap items-center gap-2">
                <select
                  value={course}
                  onChange={(e) => setCourse(e.target.value)}
                  className="rounded-lg border border-stone-200 bg-white px-2.5 py-1.5 text-sm text-stone-700"
                  aria-label={t("profile.colCourse")}
                >
                  <option value="all">{t("profile.allCourses")}</option>
                  {courses.map((c) => (
                    <option key={c.key} value={c.key}>
                      {courseText(t, c).title}
                    </option>
                  ))}
                </select>
                <label className="flex items-center gap-1.5 rounded-lg border border-stone-200 px-2.5 py-1.5 text-sm">
                  <Search className="h-4 w-4 text-stone-400" />
                  <input
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder={t("profile.searchTopic")}
                    className="w-36 bg-transparent outline-none placeholder:text-stone-400"
                  />
                </label>
              </div>
            </div>
            <div className="mt-4 overflow-x-auto">
              <table className="w-full min-w-[560px] text-sm">
                <thead>
                  <tr className="bg-stone-50 text-left text-xs font-semibold text-stone-500">
                    <th className="rounded-l-lg px-3 py-2.5 font-semibold">#</th>
                    <th className="px-3 py-2.5 font-semibold">{t("profile.colTopic")}</th>
                    <th className="px-3 py-2.5 font-semibold">{t("profile.colCourse")}</th>
                    <th className="px-3 py-2.5 font-semibold">{t("profile.colProgress")}</th>
                    <th className="rounded-r-lg px-3 py-2.5 font-semibold">{t("profile.colStatus")}</th>
                  </tr>
                </thead>
                <tbody>
                  {rows.map((tp, i) => {
                    const st = topicStatus(tp);
                    const theory = tp.problem_count === 0;
                    const pct = theory ? (tp.lesson_learned ? 100 : 0) : Math.round((100 * tp.solved_count) / tp.problem_count);
                    const c = COURSE[tp.course ?? "sql"];
                    return (
                      <tr key={tp.slug} className="border-b border-stone-100 last:border-0">
                        <td className="px-3 py-3 text-stone-400">{i + 1}</td>
                        <td className="max-w-[260px] px-3 py-3">
                          <Link href={topicHref(tp.course, tp.slug)} className="block truncate font-semibold text-stone-800 hover:text-brand-700">
                            {tp.title}
                          </Link>
                        </td>
                        <td className="px-3 py-3 text-stone-500">{c ? courseText(t, c).title : ""}</td>
                        <td className="px-3 py-3">
                          <div className="flex items-center gap-2">
                            <div className="h-1.5 w-24 overflow-hidden rounded-full bg-stone-100">
                              <div className="h-full rounded-full bg-brand-gradient" style={{ width: `${pct}%` }} />
                            </div>
                            <span className="text-xs tabular-nums text-stone-500">
                              {theory ? `${tp.lesson_learned ? 1 : 0}/1 ${t("profile.lessons")}` : `${tp.solved_count}/${tp.problem_count}`}
                            </span>
                          </div>
                        </td>
                        <td className="px-3 py-3">
                          <span className={clsx("whitespace-nowrap rounded-full px-2 py-0.5 text-xs font-semibold ring-1", PILL[st])}>
                            {t(st === "done" ? (theory ? "profile.stLearned" : "profile.stDone") : st === "doing" ? "profile.stDoing" : "profile.stTodo")}
                          </span>
                        </td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
              {filtered.length === 0 && <p className="py-8 text-center text-sm text-stone-500">{t("profile.noTopic")}</p>}
            </div>
            {filtered.length > ROWS && (
              <button onClick={() => setShowAll((v) => !v)} className="mt-3 w-full rounded-lg border border-stone-200 py-2 text-sm font-semibold text-brand-700 hover:bg-brand-50">
                {showAll ? t("profile.showLess") : `${t("profile.viewAll")} (${filtered.length})`}
              </button>
            )}
          </section>

          <div className="space-y-6">
            <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
              <h2 className="mb-4 font-bold text-stone-900">{t("profile.byDifficulty")}</h2>
              <ul className="space-y-4">
                {DIFF.map((d) => {
                  const v = byDiff[d.id];
                  const pct = v.total ? Math.round((100 * v.solved) / v.total) : 0;
                  return (
                    <li key={d.id}>
                      <div className="mb-1 flex justify-between text-sm">
                        <span className="font-medium text-stone-700">{t(`diff.${d.id}` as Key)}</span>
                        <span className="tabular-nums text-stone-500">
                          {v.solved}/{v.total}
                        </span>
                      </div>
                      <div className="h-2 overflow-hidden rounded-full bg-stone-100">
                        <div className={clsx("h-full rounded-full", d.bar)} style={{ width: `${pct}%` }} />
                      </div>
                    </li>
                  );
                })}
              </ul>
            </section>

            <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
              <h2 className="mb-3 font-bold text-stone-900">{t("profile.account")}</h2>
              <dl className="divide-y divide-stone-100 text-sm">
                <div className="flex items-center justify-between gap-3 py-2.5">
                  <dt className="text-stone-500">{t("profile.plan")}</dt>
                  <dd className="text-right">
                    {user.has_premium ? (
                      <span className="font-semibold text-stone-800">
                        Premium{" "}
                        <span className="font-normal text-stone-500">
                          {user.premium_until ? t("profile.until", { date: formatDate(user.premium_until, lang) }) : user.role === "admin" ? "" : t("profile.noEnd")}
                        </span>
                      </span>
                    ) : (
                      <Link href="/pricing" className="font-semibold text-brand-700 hover:underline">
                        {t("profile.planFree")} · {t("profile.upgrade")}
                      </Link>
                    )}
                  </dd>
                </div>
                {user.has_password && (
                  <div className="flex items-center justify-between gap-3 py-2.5">
                    <dt className="text-stone-500">{t("profile.password")}</dt>
                    <dd>
                      <Link href="/settings" className="font-semibold text-brand-700 hover:underline">
                        {t("profile.changePassword")}
                      </Link>
                    </dd>
                  </div>
                )}
                <div className="flex items-center justify-between gap-3 py-2.5">
                  <dt className="flex items-center gap-1.5 text-stone-500">
                    <Award className="h-4 w-4" /> {t("profile.certificates")}
                  </dt>
                  <dd>
                    <Link href="/certificates" className="font-semibold text-brand-700 hover:underline">
                      {certificates} · {t("profile.viewCerts")}
                    </Link>
                  </dd>
                </div>
              </dl>
            </section>
          </div>
        </div>
      </main>
      {editing && <EditProfileDialog user={user} onClose={() => setEditing(false)} />}
    </>
  );
}
