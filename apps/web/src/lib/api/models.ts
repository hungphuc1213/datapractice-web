// apps/web/src/lib/api/models.ts
// Response shapes of the FastAPI app (apps/api/app/schemas/*). Hand-written for now; replace with the
// generated src/lib/api/types.ts (openapi-typescript, architecture §9) once that CI job exists.

export type ProblemType = "sql" | "python" | "excel";
export type Difficulty = "easy" | "medium" | "hard";
export type ProblemStatus = "todo" | "attempted" | "solved";
export type Verdict = "AC" | "WA" | "RE" | "TLE" | "MLE" | "CE" | "SE";
export type SubmissionMode = "run" | "submit";
export type SubmissionStatus = "queued" | "running" | "done" | "failed";

export interface User {
  id: string;
  email: string;
  full_name: string;
  role: "student" | "admin";
}

export interface TopicListItem {
  slug: string;
  title: string;
  description: string;
  problem_count: number;
  solved_count: number;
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
}

export interface TopicDetail {
  slug: string;
  title: string;
  description: string;
  problems: ProblemListItem[];
}

export interface ProblemDetail {
  slug: string;
  version: string;
  title: string;
  type: ProblemType;
  difficulty: Difficulty;
  topic: { slug: string; title: string };
  tags: string[];
  statement_md: string;
  starter: string;
  tables_schema: Record<string, Record<string, string>>;
  timeout_s: number;
  checker_public: { order_matters: boolean; check_column_names: boolean };
  status: ProblemStatus;
  best_score: number | null;
  bookmarked: boolean;
  prev_slug: string | null;
  next_slug: string | null;
}

export interface TableData {
  columns: string[];
  rows: (string | number | boolean | null)[][];
  truncated: boolean;
}

export interface VisibleData {
  tables: Record<string, TableData>;
  expected: TableData;
}

export interface SubmissionAccepted {
  id: string;
  status: SubmissionStatus;
  poll_after_ms: number;
}

export interface TestResult {
  test_id: string;
  hidden: boolean;
  verdict: Verdict;
  runtime_ms: number | null;
  output: TableData | null; // visible tests only
  error: string | null; // visible tests only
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
}

export interface SubmissionListItem {
  id: string;
  mode: SubmissionMode;
  status: SubmissionStatus;
  verdict: Verdict | null;
  score: number | null;
  problem_slug: string;
  created_at: string;
}
