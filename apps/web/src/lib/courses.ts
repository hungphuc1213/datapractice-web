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
  { key: "sql", slug: "sql-fundamentals", available: true }, // free; split from SQL for Data Analysis (2026-12-17)
  { key: "sqli", slug: "intermediate-sql", available: true }, // Premium; topics 4-7 of the old course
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
  // DAX / Power Query on the web; free, released 2026-12-25
  { key: "pbi", slug: "power-bi-fundamentals", available: true },
  { key: "pbii", slug: "intermediate-power-bi", available: true }, // Premium; owner request 2026-12-28
  // lessons + quizzes + sql problems; free, released 2026-12-25
  { key: "ai", slug: "ai-for-data-analyst", available: true },
  // domain knowledge: sql + python + excel problems; Premium, released 2026-12-25
  { key: "ecom", slug: "ecommerce-retail-analytics", available: true },
  { key: "bank", slug: "banking-fintech-analytics", available: true },
  { key: "scm", slug: "supply-chain-logistics-analytics", available: true },
  { key: "mkt", slug: "marketing-growth-analytics", available: true },
  { key: "hr", slug: "hr-people-analytics", available: true },
  { key: "mfg", slug: "manufacturing-quality-analytics", available: true },
  { key: "saas", slug: "saas-product-analytics", available: true },
  { key: "health", slug: "healthcare-analytics", available: true },
];

/** Summary of the DAX formulas by topic (Premium), part of Intermediate Power BI. */
export const DAX_FORMULAS_HREF = "/courses/intermediate-power-bi/dax-formulas";

export const COURSE: Record<CourseKey, Course> = Object.fromEntries(COURSES.map((c) => [c.key, c])) as Record<
  CourseKey,
  Course
>;
export const SQL_COURSE = COURSE.sql;
/** Topics that moved to Intermediate SQL when SQL for Data Analysis was split (2026-12-17): old links resolve here. */
const INTERMEDIATE_SQL_TOPICS = new Set(["subqueries-and-ctes", "window-functions", "data-cleaning", "cohort-and-rfm-analysis"]);
/** Hub link for an old SQL for Data Analysis link (no course key known): the topic picks the new course. */
export function legacySqlHref(topic?: string | null): string {
  return courseHref(topic && INTERMEDIATE_SQL_TOPICS.has(topic) ? COURSE.sqli : COURSE.sql, topic);
}
export const PYTHON_COURSE = COURSE.python;
export const EXCEL_COURSE = COURSE.excel;
export const FOUNDATIONS_COURSE = COURSE.foundations;
export const STATS_COURSE = COURSE.stats;
/** Courses made of lessons + quizzes only (no graded problems). */
export const THEORY_ONLY: ReadonlySet<CourseKey> = new Set<CourseKey>(["foundations", "viz", "ct"]);
export const AVAILABLE_COURSES = COURSES.filter((c) => c.available);
export const COMING_SOON = COURSES.filter((c) => !c.available);

/** Courses without the AI tutor (they must stay free to run); the API refuses it too (api/v1/tutor.py). */
export const NO_TUTOR: ReadonlySet<CourseKey> = new Set<CourseKey>(["pbi", "pbii", "ai", "ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"]);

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
/** Course subjects. Each course sits in exactly ONE catalog filter (`category`, owner rule 2026-12-17: KPI Metrics
 *  is not an SQL course even though it uses SQL); `types` adds the tools it uses, shown on the course page. */
export type CourseType = "basics" | "sql" | "python" | "excel" | "git" | "bi" | "ai" | "stats" | "viz" | "biz" | "domain";

/** Filter order and dot colour of each type (colours also differ in lightness, not hue alone). */
export const COURSE_TYPES: { key: CourseType; color: string }[] = [
  { key: "basics", color: "#7d8592" }, // Data Foundations
  { key: "sql", color: "#2f80c9" },
  { key: "python", color: "#d99a1e" },
  { key: "excel", color: "#2e9d63" },
  { key: "bi", color: "#13857a" }, // Power BI: teal, apart from the amber of Python
  { key: "ai", color: "#4b55c4" }, // AI for Data Analyst: indigo
  { key: "stats", color: "#8054b3" },
  { key: "git", color: "#d4572e" },
  { key: "viz", color: "#d15b8c" }, // Data Visualization, Data Storytelling
  { key: "biz", color: "#af445a" }, // Critical Thinking, KPI Metrics
  { key: "domain", color: "#3f7f95" }, // industry knowledge: e-commerce, banking, supply chain
];
export const TYPE_COLOR: Record<CourseType, string> = Object.fromEntries(COURSE_TYPES.map((t) => [t.key, t.color])) as Record<
  CourseType,
  string
>;
export const isCourseType = (v: unknown): v is CourseType => COURSE_TYPES.some((t) => t.key === v);

/** category = the one catalog filter of the course (also its card label); types = category first, then tools used. */
export const COURSE_META: Record<CourseKey, { icon: string; category: CourseType; types: CourseType[] }> = {
  foundations: { icon: "DF", category: "basics", types: ["basics"] },
  stats: { icon: "σ", category: "stats", types: ["stats", "python"] },
  sql: { icon: "SQL", category: "sql", types: ["sql"] },
  sqli: { icon: "SQL+", category: "sql", types: ["sql"] },
  pyb: { icon: "Py", category: "python", types: ["python"] },
  pyi: { icon: "Py+", category: "python", types: ["python"] },
  python: { icon: "PyDA", category: "python", types: ["python"] },
  excel: { icon: "XL", category: "excel", types: ["excel"] },
  ct: { icon: "CT", category: "biz", types: ["biz"] },
  kpi: { icon: "KPI", category: "biz", types: ["biz", "sql"] },
  viz: { icon: "Viz", category: "viz", types: ["viz"] },
  story: { icon: "St", category: "viz", types: ["viz", "sql"] },
  git: { icon: "Git", category: "git", types: ["git"] },
  pbi: { icon: "BI", category: "bi", types: ["bi"] },
  pbii: { icon: "BI+", category: "bi", types: ["bi"] },
  ai: { icon: "AI", category: "ai", types: ["ai", "sql"] },
  ecom: { icon: "EC", category: "domain", types: ["domain", "sql", "python", "excel"] },
  bank: { icon: "BF", category: "domain", types: ["domain", "sql", "python", "excel"] },
  scm: { icon: "SC", category: "domain", types: ["domain", "sql", "python", "excel"] },
  mkt: { icon: "MK", category: "domain", types: ["domain", "sql", "python", "excel"] },
  hr: { icon: "HR", category: "domain", types: ["domain", "sql", "python", "excel"] },
  mfg: { icon: "MF", category: "domain", types: ["domain", "sql", "python", "excel"] },
  saas: { icon: "SP", category: "domain", types: ["domain", "sql", "python", "excel"] },
  health: { icon: "HC", category: "domain", types: ["domain", "sql", "python", "excel"] },
};

/** Learning path shown on /courses (left to right, top to bottom); also the order recommendations follow. */
const ALL_TRACKS: { key: "foundations" | "tools" | "thinking" | "domain"; courses: CourseKey[] }[] = [
  { key: "foundations", courses: ["foundations"] },
  { key: "tools", courses: ["excel", "pbi", "pbii", "sql", "sqli", "pyb", "pyi", "python", "stats", "git", "ai"] }, // prerequisites first (2026-12-02); Power BI after Excel (2026-12-16)
  { key: "thinking", courses: ["ct", "kpi", "viz", "story"] },
  { key: "domain", courses: ["ecom", "bank", "scm", "mkt", "hr", "mfg", "saas", "health"] },
];
/** Tracks with only the released courses (an unreleased course has no card on the catalog). */
export const TRACKS = ALL_TRACKS.map((t) => ({ ...t, courses: t.courses.filter((k) => COURSE[k].available) })).filter((t) => t.courses.length > 0);
export const PATH_ORDER: CourseKey[] = TRACKS.flatMap((t) => t.courses);
