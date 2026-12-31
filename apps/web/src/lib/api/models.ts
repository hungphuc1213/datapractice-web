// apps/web/src/lib/api/models.ts
// Response shapes of the FastAPI app (apps/api/app/schemas/*). Hand-written for now; replace with the
// generated src/lib/api/types.ts (openapi-typescript, architecture §9) once that CI job exists.

export type ProblemType = "sql" | "python" | "excel" | "git" | "pbi"; // pbi: Power BI (DAX or Power Query)
export type Difficulty = "easy" | "medium" | "hard";
export type ProblemStatus = "todo" | "attempted" | "solved";
export type Verdict = "AC" | "WA" | "RE" | "TLE" | "MLE" | "CE" | "SE";
export type SubmissionMode = "run" | "submit";
export type SubmissionStatus = "queued" | "running" | "done" | "failed";

/** Drawn profile covers (apps/api migration 0026; components/profile/covers.tsx). */
export type CoverTemplate = "mountains" | "waves" | "aurora" | "grid" | "sunset" | "confetti";

export interface User {
  id: string;
  email: string;
  full_name: string;
  display_name: string; // chosen public name ("" = derived)
  public_name: string; // what other learners see: display_name or "Thảo N."
  name_confirmed: boolean; // false until the first sign-in name prompt is answered
  consent_required: boolean; // true until the current privacy notice is accepted (ConsentGate)
  role: "student" | "admin";
  plan: "free" | "premium";
  premium_until: string | null;
  has_premium: boolean; // valid Premium plan, or admin
  has_password: boolean; // false for Google / GitHub accounts
  created_at: string | null;
  avatar_version: number | null; // profile photo version (GET /auth/me/avatar?v=...); null = initials
  cover_template: CoverTemplate; // drawn cover shown when no image is uploaded
  cover_version: number | null; // uploaded cover version (GET /auth/me/cover?v=...); null = template
}

/** "free": any signed-in learner can solve it; "premium": needs a Premium plan. */
export type Access = "free" | "premium";

export interface AuthProviders {
  google: boolean;
  github: boolean;
}

/** apps/api ResetTokenStatus: unknown, used and expired reset links all answer valid=false. */
export interface ResetTokenStatus {
  valid: boolean;
}

/** AI tutor of a problem (apps/api schemas/tutor.py): hints only. */
export interface TutorMessage {
  role: "user" | "assistant";
  body: string;
  created_at: string;
}
export interface TutorState {
  enabled: boolean; // false until ANTHROPIC_API_KEY is configured
  limit: number; // questions per day (Free / Premium)
  remaining: number;
  messages: TutorMessage[];
}
export interface TutorReply {
  reply: TutorMessage;
  limit: number;
  remaining: number;
}

/** Course a topic belongs to (apps/api Course). */
// foundations, viz, ct: theory-only (lessons + quizzes); pyb, pyi: python functions; kpi, story: lessons + sql
export type CourseKey =
  | "sql" // SQL Fundamentals (free; split from SQL for Data Analysis 2026-12-17)
  | "sqli" // Intermediate SQL (topics 4-7, split 2026-12-17)
  | "python"
  | "excel"
  | "foundations"
  | "stats"
  | "viz"
  | "ct"
  | "pyb"
  | "pyi"
  | "kpi"
  | "story"
  | "git" // git commands graded on the repository state (grader/runners/git.py)
  | "ecom" // domain knowledge: lessons + quizzes + sql / python / excel problems
  | "bank"
  | "scm"
  | "mkt"
  | "hr"
  | "mfg"
  | "saas"
  | "health"
  | "ai" // AI for Data Analyst: lessons + quizzes + sql problems (review and repair AI-written queries)
  | "pbii" // Intermediate Power BI (Premium)
  | "pbi"; // Power BI Fundamentals: DAX measures / Power Query steps on the web (grader/dax.py, grader/powerquery.py)

/** checker.pbi of a Power BI problem (apps/api PbiPublic): DAX (model + visual to build) or Power Query. */
export interface PbiPublic {
  mode: "dax" | "pq";
  relationships: string[]; // "fact_orders.customer_id -> dim_customer.customer_id"
  date_table: string | null; // "dim_date.date"
  visual: { rows: string[]; values: string[]; filters: Record<string, (string | number)[]> } | null;
}
/** How a pyfunc problem receives each input table (grader/runners/function.py). */
export type ArgKind = "records" | "list" | "scalar" | "mapping" | "keyed" | "rows" | "array" | "matrix";

export interface TopicListItem {
  slug: string;
  title: string; // in the learner's language (Accept-Language), English fallback
  description: string;
  course: CourseKey;
  problem_count: number;
  solved_count: number;
  access: Access;
  has_lesson: boolean; // theory lesson available
  lesson_learned: boolean;
  quiz_count: number;
}

export interface ProblemListItem {
  slug: string;
  title: string;
  type: ProblemType;
  difficulty: Difficulty;
  topic_slug: string;
  tags: string[];
  status: ProblemStatus;
  best_score: number | null;
  bookmarked: boolean;
  access: Access;
}

export interface TopicDetail {
  slug: string;
  title: string;
  description: string;
  course: CourseKey;
  problems: ProblemListItem[];
}

export interface ProblemDetail {
  slug: string;
  version: string;
  title: string;
  type: ProblemType;
  difficulty: Difficulty;
  topic: { slug: string; title: string; course: CourseKey };
  tags: string[];
  statement_md: string;
  starter: string;
  tables_schema: Record<string, Record<string, string>>;
  timeout_s: number;
  checker_public: {
    order_matters: boolean;
    check_column_names: boolean;
    // python problems graded as a plain function (Python for Beginner / Intermediate)
    function?: { entry: string; args: Record<string, ArgKind> } | null;
    pbi?: PbiPublic | null; // Power BI problems
  };
  status: ProblemStatus;
  best_score: number | null;
  bookmarked: boolean;
  solution_revealed?: boolean; // official solution opened before solving: worth fewer ranking points
  prev_slug: string | null;
  next_slug: string | null;
  accepted_code: string | null; // learner's latest Accepted submit
  accepted_at: string | null;
  test_cases: TestCaseInfo[]; // what each test case checks (no test data)
  timer: ProblemTimer | null; // signed-in learner's solve timer
}

/** Solve timer: active time on the problem page, frozen at the first Accepted submit. */
export interface ProblemTimer {
  active_ms: number;
  solve_ms: number | null;
}

export interface TableData {
  columns: string[];
  rows: (string | number | boolean | null)[][];
  truncated: boolean;
}

/** A public test after Test 1: its input tables + expected output (hidden tests are never sent). */
export interface SampleTest {
  number: number;
  tables: Record<string, TableData>;
  expected: TableData;
}

export interface VisibleData {
  tables: Record<string, TableData>;
  expected: TableData;
  samples: SampleTest[];
}

export interface SubmissionAccepted {
  id: string;
  status: SubmissionStatus;
  poll_after_ms: number;
}

/** rule: a requirement of the statement the test case focuses on; trap: a known mistake it catches. */
export interface TestCheck {
  kind: "rule" | "trap";
  text: string; // inline markdown (`code`, **bold**)
}

/** One test case as learners see it: number + what it checks (statement rule + traps, no data). */
export interface TestCaseInfo {
  number: number;
  hidden: boolean;
  checks: TestCheck[];
}

/** Why one test passed / failed (grader.explain). Column names / direction only: no test data. */
export interface TestReason {
  code: "ok" | "column_count" | "column_names" | "column_order" | "row_count" | "row_order" | "values" | "row_mix" | string;
  params: {
    expected?: number;
    got?: number;
    missing?: string[];
    extra?: string[];
    direction?: "fewer" | "more";
    columns?: string[];
    hint?: "null_vs_zero" | "rounding" | "";
  };
}

export interface TestResult {
  test_id: string;
  hidden: boolean;
  verdict: Verdict | null; // null for Run: Run is not graded
  runtime_ms: number | null;
  output: TableData | null; // visible tests only
  error: string | null; // visible tests only
  reason: TestReason | null; // submit only, every test (hidden included)
  number: number | null; // "Test case N"
  checks: TestCheck[]; // what this test case checks (statement rule + traps it catches)
}

export interface Submission {
  id: string;
  mode: SubmissionMode;
  status: SubmissionStatus;
  verdict: Verdict | null;
  score: number | null;
  runtime_ms: number | null;
  error: string | null;
  problem_slug: string;
  problem_version: string;
  code: string;
  created_at: string;
  finished_at: string | null;
  tests: TestResult[];
  poll_after_ms: number | null;
  diagnosis: Diagnosis | null; // submit + wrong answer only (visible test only)
}

/** One wrong-answer hint: rendered from code + params in the learner's language (lib/i18n-diagnosis.ts). */
export interface DiagnosisHint {
  code: string;
  message: string; // English fallback
  params?: Record<string, string>;
}

/** Why a submit is wrong (apps/api/app/schemas/submissions.py). */
export interface Diagnosis {
  kind: "mistake" | "visible" | "hidden";
  mistake: string | null;
  hints: DiagnosisHint[];
  pitfalls: string[];
}

export interface SubmissionListItem {
  id: string;
  mode: SubmissionMode;
  status: SubmissionStatus;
  verdict: Verdict | null;
  score: number | null;
  problem_slug: string;
  problem_title: string;
  difficulty: Difficulty;
  topic_slug: string;
  topic_title: string;
  runtime_ms: number | null;
  created_at: string;
}

export interface ActivityDay {
  date: string; // YYYY-MM-DD in the requested time zone
  runs: number;
  submissions: number;
  solved: number;
}

export interface Activity {
  from_date: string;
  to_date: string;
  timezone: string;
  days: ActivityDay[];
  current_streak: number;
  total_solved: number;
}

// ---- Rankings (apps/api/app/schemas/community.py)
export type RankingPeriod = "week" | "month" | "all";

export interface RankingEntry {
  rank: number;
  name: string;
  points: number;
  solved: number;
  total_ms: number | null; // sum of solve times: tie-break after submits
  submits: number; // Submit runs in the period: fewer ranks higher on equal points
  revealed: number; // problems solved after opening the official solution (reduced points)
  last_solved_at?: string | null; // latest first-solve in the period
  is_me: boolean;
}

export interface Rankings {
  period: RankingPeriod;
  since: string | null;
  total_learners: number;
  ranked_learners: number;
  points_rule: Record<string, number>;
  entries: RankingEntry[];
  me: RankingEntry | null;
}

// ---- Discuss
export type DiscussCategory = "announcement" | "bug" | "idea" | "problem";

export interface DiscussAuthor {
  name: string;
  is_admin: boolean;
}

export type ReactionKind = "like" | "love" | "care" | "haha" | "wow" | "sad" | "angry";

export interface Reactions {
  counts: Partial<Record<ReactionKind, number>>;
  total: number;
  mine: ReactionKind | null;
  names: string[]; // public names, oldest first, capped by the API
}

/** New comment: text, a sticker / GIF ("sticker/thanks") or both; parent_id = the comment being answered. */
export interface CommentInput {
  body: string;
  attachment: string | null;
  parent_id?: number;
}

export interface DiscussPostListItem {
  id: number;
  category: DiscussCategory;
  title: string;
  excerpt: string; // "" when locked
  locked?: boolean; // problem thread: opens after the viewer solved the problem
  problem_slug: string | null;
  author: DiscussAuthor;
  created_at: string;
  comment_count: number;
  reactions: Reactions;
  last_activity_at: string;
}

export interface DiscussPostList {
  items: DiscussPostListItem[];
  counts: Record<DiscussCategory | "all", number>;
}

export interface DiscussComment {
  id: number;
  parent_id: number | null; // the first-level comment this reply belongs to
  attachment: string | null;
  reactions: Reactions;
  body: string;
  author: DiscussAuthor;
  created_at: string;
  can_delete: boolean;
}

export interface DiscussPost {
  id: number;
  category: DiscussCategory;
  title: string;
  locked?: boolean; // problem thread: body + comments hidden until the viewer solved the problem
  body: string;
  attachment: string | null;
  reactions: Reactions;
  problem_slug: string | null; // as chosen by the author: a topic slug or a problem slug
  problem?: { slug: string; topic_slug: string } | null; // the problem the post is about (null: a whole topic)
  author: DiscussAuthor;
  created_at: string;
  can_delete: boolean;
  comments: DiscussComment[];
}

export interface DiscussPostCreate {
  category: DiscussCategory;
  title: string;
  body: string;
  attachment?: string | null;
  problem_slug?: string | null;
}

// ---- Notifications (apps/api/app/schemas/notifications.py)
export interface NotificationItem {
  id: number;
  kind: "announcement" | "reply" | "system";
  title: string;
  body: string;
  link: string | null;
  created_at: string;
  read: boolean;
}

export interface NotificationList {
  items: NotificationItem[];
  unread: number;
}

// ---- Notes & editorials (apps/api/app/schemas/account.py)
export interface Note {
  problem_slug: string;
  body: string;
  updated_at: string | null;
}

export interface NoteListItem {
  problem_slug: string;
  problem_title: string;
  topic_slug: string;
  topic_title: string;
  difficulty: Difficulty;
  body: string;
  updated_at: string;
}

/** Step-by-step explanation + reference query written for learners (not the grading file). */
export interface Editorial {
  problem_slug: string;
  editorial_md: string;
}

// ---- Query to insight (apps/api/app/schemas/insight.py)
export interface InsightFeedback {
  accuracy: number; // 0-2
  relevance: number;
  action: number;
  strengths: string;
  improve: string;
  model_answer: string;
}

export interface Insight {
  problem_slug: string;
  question: string;
  ai_enabled: boolean;
  unlocked: boolean;
  rubric: string[];
  mine: {
    body: string;
    score: number | null;
    feedback: InsightFeedback | null;
    updated_at: string;
    graded_at: string | null;
  } | null;
}

// ---- Theory lessons & quizzes
export interface QuizSummary {
  slug: string;
  title: string;
  question_count: number;
  best_score: number | null;
  attempts: number;
}

export interface Lesson {
  topic_slug: string;
  topic_title: string;
  course: CourseKey;
  /** "locked": Premium topic opened by a guest / Free learner: no lesson text, no comments, quizzes locked. */
  access: "full" | "locked";
  lesson_md: string;
  learned: boolean;
  learned_at: string | null;
  quizzes: QuizSummary[];
  comments: DiscussComment[];
}

export interface QuizQuestion {
  /** order: drag the shuffled `options` into the right sequence. */
  kind?: "choice" | "order";
  prompt: string;
  image?: string; // site path of the question's picture, "" = none
  image_alt?: string;
  options: string[]; // choice: shuffled per learner; answers are indexes into this list
  code?: boolean; // order + code: Parsons problem, the learner also sets indentation
}

/** Answer to an order question: shown positions (indexes into `options`) in the learner's sequence. */
export interface OrderAnswer {
  order: number[];
  indents?: number[] | null;
}

export type QuizAnswer = number | OrderAnswer | null;

/** Questions without the answer key (graded server-side). */
export interface Quiz {
  slug: string;
  title: string;
  topic_slug: string;
  topic_title: string;
  course: CourseKey;
  questions: QuizQuestion[];
  best_score: number | null;
  attempts: number;
}

export interface QuizQuestionResult {
  correct: boolean;
  chosen: QuizAnswer;
  answer: number | number[] | null; // order: shown positions in the right sequence; null = skipped (kept hidden)
  answer_indents?: number[] | null;
  explanation: string;
}

export interface QuizAttemptResult {
  score: number;
  correct_count: number;
  total: number;
  best_score: number;
  attempts: number;
  results: QuizQuestionResult[];
}

// ---- Course enrollments (GET /courses/enrollments, POST|DELETE /courses/{course}/enroll)
export interface RecentEnrollment {
  course: CourseKey;
  name: string; // short display name ("Hùng Phúc"), never the email
  enrolled_at: string;
}
export interface Enrollments {
  counts: Record<string, number>;
  mine: CourseKey[];
  recent: RecentEnrollment[];
}
export interface EnrollResult {
  course: CourseKey;
  enrolled: boolean;
  count: number;
}

// ---- Premium checkout by bank transfer (GET /payments/config, /payments/orders, /admin/payments)
export type PlanAudience = "individual" | "student";
export type PlanMonths = 1 | 3 | 6 | 12;
export type PaymentStatus = "pending" | "transferred" | "paid" | "rejected" | "cancelled" | "expired";
export interface PlanPrice {
  months: number;
  price: number; // VND
}
export interface BankAccount {
  code: string;
  name: string;
  bin: string; // VietQR bank id
  account_no: string;
  account_name: string;
}
export interface PaymentConfig {
  enabled: boolean; // false until the center configures a bank account
  plans: Partial<Record<PlanAudience, PlanPrice[]>>; // only "individual" since 2026-12-02
  banks: BankAccount[];
}
export interface PaymentOrder {
  code: string; // transfer memo
  audience: PlanAudience;
  months: number;
  amount: number;
  status: PaymentStatus;
  bank: BankAccount | null;
  qr_url: string | null;
  created_at: string;
  expires_at: string;
  transferred_at: string | null;
  decided_at: string | null;
  note: string | null;
}
/** Registration form filled in before paying (all required). */
export interface BuyerInfo {
  full_name: string;
  email: string;
  phone: string;
  occupation: string;
  goal: string; // "goal when joining the program"
}
export interface AdminPaymentOrder extends PaymentOrder {
  user_email: string;
  user_name: string;
  student_proof: string | null;
  buyer_name: string | null;
  buyer_email: string | null;
  buyer_phone: string | null;
  buyer_occupation: string | null;
  buyer_goal: string | null;
  premium_until: string | null;
}

// ---- Certificates (audit B7)
export interface Certificate {
  id: string; // public verification id, e.g. LY-7K3M9QX2
  kind: "course"; // topic certificates withdrawn (2026-12-03)
  ref: string; // course key
  title: string;
  holder: string;
  issued_at: string; // when the work was completed
}
export interface CertificateVerify {
  valid: boolean;
  certificate: Certificate | null;
}

// ---- Admin analytics (apps/api/app/services/analytics.py)
export type AnalyticsPeriod = "7d" | "30d" | "90d" | "365d" | "all";
export interface AnalyticsWindow {
  signups: number;
  active: number;
  submits: number;
  solves: number;
  enrollments: number;
  paid_orders: number;
  revenue: number;
}
export type ParticipationStep = "lessons" | "quizzes" | "runs" | "submits" | "solves" | "enrollments" | "paid";
export type FunnelStep = "signed_up" | "enrolled" | "started" | "submitted" | "solved1" | "solved10" | "paid";
export interface AnalyticsCourse {
  course: CourseKey;
  theory: boolean;
  problems: number;
  lessons: number;
  enrolled: number;
  new_enrolled: number;
  started: number;
  solvers: number;
  completed: number;
  avg_progress: number;
  submits: number;
  accepted: number;
}
export interface AnalyticsLearner {
  name: string;
  email: string;
  joined_at: string;
  last_active: string | null;
  courses: number;
  solved: number;
  period_solved: number;
  premium: boolean;
}
export interface AdminAnalytics {
  period: AnalyticsPeriod;
  since: string;
  data_start: string; // counting starts here (older accounts and events are left out)
  unit: "day" | "week" | "month";
  generated_at: string;
  totals: { learners: number; premium_active: number; active_7d: number; ever_active: number };
  current: AnalyticsWindow;
  previous: AnalyticsWindow | null;
  participation: {
    visited: number; // signed up, signed in or did any learning action in the period
    signed_up: number;
    returning: number; // older accounts that came back
    steps: { key: ParticipationStep; users: number; actions: number }[];
  };
  funnel: { key: FunnelStep; count: number }[];
  series: { date: string; signups: number; active: number; submits: number; solves: number }[];
  courses: AnalyticsCourse[];
  hardest: { slug: string; title: string; topic_slug: string; course: CourseKey; attempted: number; solved: number; avg_attempts: number }[];
  recent: AnalyticsLearner[];
  top: AnalyticsLearner[];
  records: AnalyticsRecords;
}
/** r = Run, s = Submit, a = accepted Submit, v = first solve, l = lesson learned, q = quiz, e = enrolled. */
export type AnalyticsEventKind = "r" | "s" | "a" | "v" | "l" | "q" | "e";
export interface AnalyticsRecordLearner {
  i: number;
  name: string;
  nickname: string | null; // display name the learner chose (null = not set)
  public_name: string; // what other learners see: the nickname, or "Thảo N."
  email: string;
  joined_at: string;
  last_login: string | null;
  last_active: string | null;
  premium: boolean;
  premium_until: string | null;
  phone: string | null;
  occupation: string | null;
  goal: string | null;
  paid: [string, number, number][]; // [local day, amount VND, months]
}
export interface AnalyticsRecords {
  learners: AnalyticsRecordLearner[];
  events: [number, string, CourseKey, AnalyticsEventKind, number][]; // [learner i, local day, course, kind, count]
}

/** GET /reference/dax: DAX formula summary of Intermediate Power BI (code and notes are empty when locked). */
export interface DaxReference {
  access: "full" | "locked";
  count: number;
  sections: {
    slug: string;
    title: string;
    has_lesson: boolean;
    formulas: { name: string; use: string; code: string; note: string; desktop: boolean }[];
  }[];
}
