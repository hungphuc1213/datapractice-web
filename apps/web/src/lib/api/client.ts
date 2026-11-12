// apps/web/src/lib/api/client.ts
// Thin fetch wrapper. Requests go to /api (proxied to FastAPI by next.config.mjs) with the session cookie.
import type {
  ProblemDetail,
  ProblemListItem,
  Submission,
  SubmissionAccepted,
  SubmissionListItem,
  SubmissionMode,
  TopicDetail,
  TopicListItem,
  User,
  VisibleData,
} from "./models";

const BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "/api";

export class ApiError extends Error {
  constructor(
    public status: number,
    public code: string,
    message: string,
  ) {
    super(message);
  }
}

type Query = Record<string, string | number | undefined | null>;

function withQuery(path: string, query?: Query): string {
  if (!query) return path;
  const params = new URLSearchParams();
  for (const [key, value] of Object.entries(query)) {
    if (value !== undefined && value !== null && value !== "") params.set(key, String(value));
  }
  const qs = params.toString();
  return qs ? `${path}?${qs}` : path;
}

async function request<T>(method: string, path: string, body?: unknown, query?: Query): Promise<T> {
  let res: Response;
  try {
    res = await fetch(`${BASE}${withQuery(path, query)}`, {
      method,
      credentials: "include",
      headers: body === undefined ? undefined : { "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: "no-store",
    });
  } catch {
    throw new ApiError(0, "network_error", "Cannot reach the server. Is the API running?");
  }
  if (res.status === 401 && typeof window !== "undefined" && !path.startsWith("/auth/")) {
    // Expired/invalid session: clear the httpOnly cookie (only the API can), then sign in again.
    await fetch(`${BASE}/auth/logout`, { method: "POST", credentials: "include" }).catch(() => undefined);
    const next = encodeURIComponent(window.location.pathname + window.location.search);
    window.location.href = `/login?next=${next}`;
  }
  if (res.status === 204) return undefined as T;
  const data = await res.json().catch(() => null);
  if (!res.ok) {
    const detail = data && typeof data.detail === "string" ? data.detail : `Request failed (${res.status})`;
    throw new ApiError(res.status, data?.code ?? "error", detail);
  }
  return data as T;
}

export const api = {
  login: (email: string, password: string) => request<User>("POST", "/auth/login", { email, password }),
  logout: () => request<void>("POST", "/auth/logout"),
  me: () => request<User>("GET", "/auth/me"),

  topics: () => request<TopicListItem[]>("GET", "/topics"),
  topic: (slug: string, query?: { difficulty?: string; status?: string; tag?: string }) =>
    request<TopicDetail>("GET", `/topics/${encodeURIComponent(slug)}`, undefined, query),
  problems: (query?: Query) => request<ProblemListItem[]>("GET", "/problems", undefined, query),
  problem: (slug: string) => request<ProblemDetail>("GET", `/problems/${encodeURIComponent(slug)}`),
  visibleData: (slug: string) => request<VisibleData>("GET", `/problems/${encodeURIComponent(slug)}/visible-data`),
  bookmark: (slug: string, on: boolean) =>
    request<{ bookmarked: boolean }>(on ? "PUT" : "DELETE", `/problems/${encodeURIComponent(slug)}/bookmark`),

  submit: (problemSlug: string, code: string, mode: SubmissionMode) =>
    request<SubmissionAccepted>("POST", "/submissions", { problem_slug: problemSlug, code, mode }),
  submission: (id: string) => request<Submission>("GET", `/submissions/${encodeURIComponent(id)}`),
  submissions: (query?: { problem_slug?: string; mode?: SubmissionMode; before?: string; limit?: number }) =>
    request<SubmissionListItem[]>("GET", "/submissions", undefined, query),
};

/** Poll a submission until it is done/failed (or `timeoutMs` passes). */
export async function waitForSubmission(
  id: string,
  firstDelayMs: number,
  onUpdate?: (s: Submission) => void,
  timeoutMs = 90_000,
): Promise<Submission> {
  const started = Date.now();
  let delay = firstDelayMs || 1000;
  for (;;) {
    await new Promise((r) => setTimeout(r, delay));
    const sub = await api.submission(id);
    onUpdate?.(sub);
    if (sub.status === "done" || sub.status === "failed") return sub;
    if (Date.now() - started > timeoutMs) {
      throw new ApiError(504, "grading_timeout", "Grading is taking too long. Check Submissions later.");
    }
    delay = Math.min(sub.poll_after_ms ?? delay, 3000);
  }
}
