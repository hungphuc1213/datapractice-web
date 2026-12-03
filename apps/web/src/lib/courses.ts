// apps/web/src/lib/courses.ts
// Course catalog shown on /courses. A topic belongs to a course through topics.course (topic.yaml `course`).
import type { CourseKey } from "./api/models";
import type { Key } from "./i18n";

export type Course = {
  key: CourseKey;
  slug: string; // route: /courses/<slug>
  available: boolean;
};

export const COURSES: Course[] = [
  { key: "foundations", slug: "data-foundations", available: true }, // theory-only entry course, free
  { key: "sql", slug: "sql-for-data-analysis", available: true },
  { key: "pyb", slug: "python-for-beginners", available: true }, // python functions (checker.function)
  { key: "pyi", slug: "python-for-intermediate", available: true }, // python functions (checker.function)
  { key: "python", slug: "python-for-data-analysis", available: true },
  { key: "excel", slug: "excel-for-data-analysis", available: true },
  { key: "stats", slug: "statistics-for-data-analysis", available: true }, // python problems + lessons
  { key: "viz", slug: "data-visualization", available: true }, // lessons + quizzes
  { key: "ct", slug: "critical-thinking-problem-solving", available: true }, // lessons + quizzes
  { key: "kpi", slug: "kpi-metrics", available: true }, // lessons + quizzes + sql problems
  { key: "story", slug: "data-storytelling", available: true }, // lessons + quizzes + sql problems
  { key: "git", slug: "git-for-data-analysts", available: true }, // lessons + quizzes + git problems
];

export const COURSE: Record<CourseKey, Course> = Object.fromEntries(COURSES.map((c) => [c.key, c])) as Record<
  CourseKey,
  Course
>;
export const SQL_COURSE = COURSE.sql;
export const PYTHON_COURSE = COURSE.python;
export const EXCEL_COURSE = COURSE.excel;
export const FOUNDATIONS_COURSE = COURSE.foundations;
export const STATS_COURSE = COURSE.stats;
/** Courses made of lessons + quizzes only (no graded problems). */
export const THEORY_ONLY: ReadonlySet<CourseKey> = new Set<CourseKey>(["foundations", "viz", "ct"]);
export const AVAILABLE_COURSES = COURSES.filter((c) => c.available);
export const COMING_SOON = COURSES.filter((c) => !c.available);

/** Localized texts of a course (lib/i18n-extra.ts "course.<key>.*"). */
export function courseText(t: (k: Key) => string, course: Course) {
  return {
    title: t(`course.${course.key}.title` as Key),
    tagline: t(`course.${course.key}.tagline` as Key),
    description: t(`course.${course.key}.description` as Key),
    skills: t(`course.${course.key}.skills` as Key).split("|"),
    short: t(`course.${course.key}.short` as Key),
  };
}

export function courseHref(course: Course, topic?: string | null): string {
  const base = `/courses/${course.slug}`;
  return topic ? `${base}?topic=${encodeURIComponent(topic)}` : base;
}

/** Hub link of the course a topic belongs to. */
export function topicHref(courseKey: CourseKey | undefined, topic: string): string {
  return courseHref(COURSE[courseKey ?? "sql"], topic);
}

// ---------------------------------------------------------------- catalog page: types, tracks, icons
/** Course "type" filters on /courses; a course can carry several (KPI Metrics = business + SQL). */
export type CourseType = "sql" | "python" | "excel" | "git" | "stats" | "viz" | "biz" | "theory";

/** Filter order and dot colour of each type (colours also differ in lightness, not hue alone). */
export const COURSE_TYPES: { key: CourseType; color: string }[] = [
  { key: "sql", color: "#2f80c9" },
  { key: "python", color: "#d99a1e" },
  { key: "excel", color: "#2e9d63" },
  { key: "git", color: "#d4572e" },
  { key: "stats", color: "#8054b3" },
  { key: "viz", color: "#d15b8c" },
  { key: "biz", color: "#af445a" },
  { key: "theory", color: "#7d8592" },
];
export const TYPE_COLOR: Record<CourseType, string> = Object.fromEntries(COURSE_TYPES.map((t) => [t.key, t.color])) as Record<
  CourseType,
  string
>;

export const COURSE_META: Record<CourseKey, { icon: string; types: CourseType[] }> = {
  foundations: { icon: "DF", types: ["theory"] },
  stats: { icon: "σ", types: ["stats", "python"] },
  sql: { icon: "SQL", types: ["sql"] },
  pyb: { icon: "Py", types: ["python"] },
  pyi: { icon: "Py+", types: ["python"] },
  python: { icon: "PyDA", types: ["python"] },
  excel: { icon: "XL", types: ["excel"] },
  ct: { icon: "CT", types: ["theory"] },
  kpi: { icon: "KPI", types: ["biz", "sql"] },
  viz: { icon: "Viz", types: ["viz", "theory"] },
  story: { icon: "St", types: ["viz", "biz", "sql"] },
  git: { icon: "Git", types: ["git"] },
};

/** Learning path shown on /courses (left to right, top to bottom); also the order recommendations follow. */
export const TRACKS: { key: "foundations" | "tools" | "thinking"; courses: CourseKey[] }[] = [
  { key: "foundations", courses: ["foundations"] },
  { key: "tools", courses: ["excel", "sql", "pyb", "pyi", "python", "stats", "git"] }, // prerequisites first (2026-12-02)
  { key: "thinking", courses: ["ct", "kpi", "viz", "story"] },
];
export const PATH_ORDER: CourseKey[] = TRACKS.flatMap((t) => t.courses);
