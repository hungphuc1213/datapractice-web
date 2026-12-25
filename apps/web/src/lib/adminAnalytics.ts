// apps/web/src/lib/adminAnalytics.ts
// Cross-filter engine of the admin dashboard (owner request 2026-12-16). The API sends every counted learner and
// their daily events per course (AdminAnalytics.records); everything on the page is re-aggregated here from the
// current filters, so a click on a course, a funnel step, a day or a learner updates every other panel.
import type { AdminAnalytics, AnalyticsEventKind, AnalyticsPeriod, AnalyticsRecordLearner, CourseKey } from "@/lib/api/models";

export type StepKey =
  | "visited"
  | "signed_up"
  | "returning"
  | "started"
  | "lessons"
  | "quizzes"
  | "runs"
  | "submits"
  | "solves"
  | "solved10"
  | "enrollments"
  | "paid";

export interface Filters {
  course: CourseKey | null;
  step: StepKey | null;
  day: string | null; // YYYY-MM-DD (local)
  plan: "premium" | "free" | null;
  learner: number | null;
}
export const NO_FILTERS: Filters = { course: null, step: null, day: null, plan: null, learner: null };

const DAYS: Record<AnalyticsPeriod, number | null> = { "7d": 7, "30d": 30, "90d": 90, "365d": 365, all: null };
const LEARNING: AnalyticsEventKind[] = ["r", "s", "l", "q", "v", "a"];
const STARTED: AnalyticsEventKind[] = ["r", "s", "l", "q"];

/** Local calendar day of an ISO time (the browser's zone, the same zone the API used for event days). */
export function dayOf(iso: string | Date): string {
  const d = typeof iso === "string" ? new Date(iso) : iso;
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
function addDays(day: string, n: number): string {
  const d = new Date(`${day}T00:00:00`);
  d.setDate(d.getDate() + n);
  return dayOf(d);
}

export interface LearnerRow {
  l: AnalyticsRecordLearner;
  joined: string;
  courses: CourseKey[]; // enrolled since the start date
  lessons: number;
  quizzes: number;
  runs: number;
  submits: number;
  accepted: number;
  solves: number; // in the selected range
  solvesAll: number; // since the start date
  lastActive: string | null;
  paidInRange: number;
}

/** One learner in one course, in the selected range. */
export interface CourseMember {
  l: AnalyticsRecordLearner;
  enrolled: boolean;
  started: boolean;
  done: number; // problems solved (theory courses: lessons learned)
  total: number;
  quizzes: number;
  submits: number;
  last: string | null; // last day with an event in the course
}
/** The four counts of the course table; each one can be opened as a list of learners. */
export type MemberGroup = "enrolled" | "started" | "solvers" | "completed";
export const inGroup: Record<MemberGroup, (m: CourseMember) => boolean> = {
  enrolled: (m) => m.enrolled,
  started: (m) => m.started,
  solvers: (m) => m.done > 0,
  completed: (m) => m.total > 0 && m.done >= m.total,
};

export interface CourseRow {
  course: CourseKey;
  theory: boolean;
  problems: number;
  lessons: number;
  enrolled: number;
  started: number;
  solvers: number;
  completed: number;
  avgProgress: number;
  submits: number;
  accepted: number;
  members: CourseMember[];
}

export interface Computed {
  from: string;
  to: string;
  learners: LearnerRow[]; // after every filter
  kpi: { visited: number; signups: number; active: number; enrollments: number; submits: number; solves: number; premium: number; revenue: number };
  participation: { key: StepKey; users: number; actions: number }[];
  funnel: { key: StepKey; count: number }[];
  side: { key: StepKey; count: number }[];
  series: { date: string; signups: number; active: number; submits: number; solves: number }[];
  courses: CourseRow[];
}

type Ev = [number, string, CourseKey, AnalyticsEventKind, number];

export function compute(data: AdminAnalytics, period: AnalyticsPeriod, f: Filters, today = dayOf(new Date())): Computed {
  const start = dayOf(data.data_start);
  const days = DAYS[period];
  let from = days === null ? start : addDays(today, -(days - 1));
  if (from < start) from = start;
  let to = today;
  if (f.day) from = to = f.day;
  const inRange = (d: string) => d >= from && d <= to;

  const all = data.records.learners;
  const events = data.records.events as Ev[];
  const byLearner = new Map<number, Ev[]>();
  for (const e of events) {
    if (f.course && e[2] !== f.course) continue;
    const list = byLearner.get(e[0]);
    if (list) list.push(e);
    else byLearner.set(e[0], [e]);
  }

  // Per-learner facts for the selected range (and course, if any).
  const rows: LearnerRow[] = [];
  for (const l of all) {
    if (f.plan === "premium" && !l.premium) continue;
    if (f.plan === "free" && l.premium) continue;
    if (f.learner !== null && l.i !== f.learner) continue;
    const evs = byLearner.get(l.i) ?? [];
    if (f.course && evs.length === 0) continue; // course filter: only learners who touched that course
    const r: LearnerRow = {
      l,
      joined: dayOf(l.joined_at),
      courses: [],
      lessons: 0,
      quizzes: 0,
      runs: 0,
      submits: 0,
      accepted: 0,
      solves: 0,
      solvesAll: 0,
      lastActive: l.last_active,
      paidInRange: l.paid.filter((p) => inRange(p[0])).reduce((n, p) => n + p[1], 0),
    };
    const enrolled = new Set<CourseKey>();
    for (const [, d, c, k, n] of evs) {
      if (k === "e") enrolled.add(c);
      if (k === "v") r.solvesAll += n;
      if (!inRange(d)) continue;
      if (k === "l") r.lessons += n;
      else if (k === "q") r.quizzes += n;
      else if (k === "r") r.runs += n;
      else if (k === "s") r.submits += n;
      else if (k === "a") r.accepted += n;
      else if (k === "v") r.solves += n;
    }
    r.courses = [...enrolled];
    rows.push(r);
  }

  const evIn = (r: LearnerRow, kinds: AnalyticsEventKind[]) =>
    (byLearner.get(r.l.i) ?? []).some((e) => kinds.includes(e[3]) && inRange(e[1]));
  const countIn = (r: LearnerRow, kind: AnalyticsEventKind) =>
    (byLearner.get(r.l.i) ?? []).reduce((n, e) => n + (e[3] === kind && inRange(e[1]) ? e[4] : 0), 0);
  const visited = (r: LearnerRow) =>
    inRange(r.joined) || (r.l.last_login !== null && inRange(dayOf(r.l.last_login))) || evIn(r, [...LEARNING, "e"]);

  const is: Record<StepKey, (r: LearnerRow) => boolean> = {
    visited,
    signed_up: (r) => inRange(r.joined),
    returning: (r) => visited(r) && !inRange(r.joined),
    started: (r) => evIn(r, STARTED),
    lessons: (r) => r.lessons > 0,
    quizzes: (r) => r.quizzes > 0,
    runs: (r) => r.runs > 0,
    submits: (r) => r.submits > 0,
    solves: (r) => r.solves > 0,
    solved10: (r) => r.solves >= 10,
    enrollments: (r) => evIn(r, ["e"]),
    paid: (r) => r.paidInRange > 0,
  };

  // Only learners who came in the range, then the step filter.
  let people = rows.filter(visited);
  if (f.step) people = people.filter(is[f.step]);
  const set = new Set(people.map((r) => r.l.i));

  const kpi = {
    visited: people.length,
    signups: people.filter(is.signed_up).length,
    active: people.filter((r) => evIn(r, LEARNING)).length,
    enrollments: people.reduce((n, r) => n + countIn(r, "e"), 0),
    submits: people.reduce((n, r) => n + r.submits, 0),
    solves: people.reduce((n, r) => n + r.solves, 0),
    premium: people.filter((r) => r.l.premium).length,
    revenue: people.reduce((n, r) => n + r.paidInRange, 0),
  };

  const actions: Partial<Record<StepKey, (r: LearnerRow) => number>> = {
    lessons: (r) => r.lessons,
    quizzes: (r) => r.quizzes,
    runs: (r) => r.runs,
    submits: (r) => r.submits,
    solves: (r) => r.solves,
    enrollments: (r) => countIn(r, "e"),
    paid: (r) => r.l.paid.filter((p) => inRange(p[0])).length,
  };
  const participation = (["lessons", "quizzes", "runs", "submits", "solves", "enrollments", "paid"] as StepKey[]).map((key) => ({
    key,
    users: people.filter(is[key]).length,
    actions: people.reduce((n, r) => n + actions[key]!(r), 0),
  }));

  // Funnel: learners who signed up in the range; each step is part of the one before.
  const cohort = people.filter(is.signed_up);
  const funnel = (["signed_up", "started", "submits", "solves", "solved10"] as StepKey[]).map((key) => ({
    key,
    count: cohort.filter(is[key]).length,
  }));
  const side = (["enrollments", "paid"] as StepKey[]).map((key) => ({ key, count: cohort.filter(is[key]).length }));

  // Daily series over the range.
  const series: Computed["series"] = [];
  const idx = new Map<string, number>();
  for (let d = from; d <= to; d = addDays(d, 1)) {
    idx.set(d, series.length);
    series.push({ date: d, signups: 0, active: 0, submits: 0, solves: 0 });
    if (series.length > 400) break;
  }
  const activeByDay = new Map<string, Set<number>>();
  for (const r of people) {
    const j = idx.get(r.joined);
    if (j !== undefined) series[j].signups += 1;
    for (const [i, d, , k, n] of byLearner.get(r.l.i) ?? []) {
      const at = idx.get(d);
      if (at === undefined) continue;
      if (k === "s") series[at].submits += n;
      if (k === "v") series[at].solves += n;
      if (LEARNING.includes(k)) {
        const s = activeByDay.get(d) ?? new Set<number>();
        s.add(i);
        activeByDay.set(d, s);
      }
    }
  }
  for (const [d, s] of activeByDay) series[idx.get(d)!].active = s.size;

  // Courses: every course for the learners in view (the course filter itself is not applied, so the table
  // keeps showing all courses with the selected one highlighted).
  const allEvents = events.filter((e) => set.has(e[0]) && inRange(e[1]));
  const learnerOf = new Map(people.map((r) => [r.l.i, r.l]));
  const courses: CourseRow[] = data.courses.map((m) => {
    const ev = allEvents.filter((e) => e[2] === m.course);
    const total = m.theory ? m.lessons : m.problems;
    const byUser = new Map<number, CourseMember>();
    for (const [i, d, , k, n] of ev) {
      let who = byUser.get(i);
      if (!who) byUser.set(i, (who = { l: learnerOf.get(i)!, enrolled: false, started: false, done: 0, total, quizzes: 0, submits: 0, last: null }));
      if (k === "e") who.enrolled = true;
      if (STARTED.includes(k)) who.started = true;
      if (k === (m.theory ? "l" : "v")) who.done += n;
      if (k === "q") who.quizzes += n;
      if (k === "s") who.submits += n;
      if (!who.last || d > who.last) who.last = d;
    }
    const members = [...byUser.values()].sort((a, b) => b.done - a.done || (b.last ?? "").localeCompare(a.last ?? ""));
    const count = (g: MemberGroup) => members.filter(inGroup[g]).length;
    const started = count("started");
    const ratios = members.map((x) => (total ? Math.min(1, x.done / total) : 0));
    const sum = (k: AnalyticsEventKind) => ev.filter((e) => e[3] === k).reduce((n, e) => n + e[4], 0);
    return {
      course: m.course,
      theory: m.theory,
      problems: m.problems,
      lessons: m.lessons,
      enrolled: count("enrolled"),
      started,
      solvers: count("solvers"),
      completed: count("completed"),
      avgProgress: started ? Math.round((1000 * ratios.reduce((a, b) => a + b, 0)) / started) / 10 : 0,
      submits: sum("s"),
      accepted: sum("a"),
      members,
    };
  });

  return { from, to, learners: people, kpi, participation, funnel, side, series, courses };
}
