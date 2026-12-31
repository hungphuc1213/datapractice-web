// apps/web/src/lib/api/client.ts
// Thin fetch wrapper. Requests go to /api (proxied to FastAPI by next.config.mjs) with the session cookie.
import type {
  Activity,
  Insight,
  Editorial,
  Note,
  NoteListItem,
  AuthProviders,
  ResetTokenStatus,
  NotificationList,
  CommentInput,
  ReactionKind,
  Reactions,
  DiscussPost,
  DiscussPostCreate,
  DiscussPostList,
  DiscussCategory,
  RankingPeriod,
  Rankings,
  ProblemDetail,
  ProblemListItem,
  Submission,
  SubmissionAccepted,
  SubmissionListItem,
  SubmissionMode,
  TopicDetail,
  TopicListItem,
  CourseKey,
  User,
  CoverTemplate,
  VisibleData,
  DaxReference,
  Lesson,
  Quiz,
  QuizAnswer,
  QuizAttemptResult,
  ProblemTimer, Enrollments, EnrollResult, TutorState, TutorReply,
  PaymentConfig, PaymentOrder, AdminPaymentOrder, AdminAnalytics, AnalyticsPeriod, PlanAudience, PlanMonths, BuyerInfo, Certificate, CertificateVerify } from "./models";

import { storedLang } from "../lang";

const BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "/api";

/** URL of the signed-in user's uploaded cover (owner only), or null when a drawn template is shown. */
export function coverSrc(user: Pick<User, "cover_version"> | null | undefined): string | null {
  return user?.cover_version ? `${BASE}/auth/me/cover?v=${user.cover_version}` : null;
}

/** URL of the signed-in user's photo (served to its owner only), or null when they have none. */
export function avatarSrc(user: Pick<User, "avatar_version"> | null | undefined): string | null {
  return user?.avatar_version ? `${BASE}/auth/me/avatar?v=${user.avatar_version}` : null;
}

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

async function request<T>(
  method: string,
  path: string,
  body?: unknown,
  query?: Query,
  opts: { keepalive?: boolean } = {},
): Promise<T> {
  let res: Response;
  try {
    res = await fetch(`${BASE}${withQuery(path, query)}`, {
      method,
      credentials: "include",
      headers: {
        // Problem titles / statements / editorials come back in the learner's language.
        "Accept-Language": storedLang(),
        ...(body === undefined ? {} : { "Content-Type": "application/json" }),
      },
      body: body === undefined ? undefined : JSON.stringify(body),
      cache: "no-store",
      keepalive: opts.keepalive, // survives the tab being hidden / closed (solve timer)
    });
  } catch {
    throw new ApiError(0, "network_error", "Cannot reach the server. Is the API running?");
  }
  // 401 is not redirected here: guests may browse most pages. Pages decide what to show
  // (sign-in prompt, AccessGate) from ApiError.status / ApiError.code.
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
  giveConsent: () => request<User>("POST", "/auth/me/consent", { agreed: true }),
  providers: () => request<AuthProviders>("GET", "/auth/providers"),
  myCertificates: () => request<Certificate[]>("GET", "/certificates"),
  /** Course certificates only (topic certificates withdrawn 2026-12-03). */
  issueCertificate: (course: string) => request<Certificate>("POST", `/certificates/course/${encodeURIComponent(course)}`),
  verifyCertificate: (id: string) => request<CertificateVerify>("GET", `/certificates/verify/${encodeURIComponent(id)}`),
  /** Profile photo: a square data URL re-encoded in the browser (components/profile/photo.ts). */
  uploadAvatar: (image: string) => request<User>("PUT", "/auth/me/avatar", { image }),
  deleteAvatar: () => request<User>("DELETE", "/auth/me/avatar"),
  /** Profile cover: a 3:1 data URL (components/profile/photo.ts) or one of the drawn templates. */
  uploadCover: (image: string) => request<User>("PUT", "/auth/me/cover", { image }),
  setCoverTemplate: (template: CoverTemplate) => request<User>("PUT", "/auth/me/cover-template", { template }),
  updateMe: (fullName: string, displayName?: string) =>
    request<User>("PATCH", "/auth/me", { full_name: fullName, ...(displayName !== undefined ? { display_name: displayName } : {}) }),
  changePassword: (currentPassword: string, newPassword: string) =>
    request<void>("POST", "/auth/password", { current_password: currentPassword, new_password: newPassword }),
  forgotPassword: (email: string) => request<void>("POST", "/auth/forgot-password", { email }),
  checkResetToken: (token: string) => request<ResetTokenStatus>("POST", "/auth/reset-password/check", { token }),
  resetPassword: (token: string, newPassword: string) =>
    request<void>("POST", "/auth/reset-password", { token, new_password: newPassword }),

  notes: () => request<NoteListItem[]>("GET", "/notes"),
  note: (slug: string) => request<Note>("GET", `/notes/${encodeURIComponent(slug)}`),
  saveNote: (slug: string, body: string) => request<Note>("PUT", `/notes/${encodeURIComponent(slug)}`, { body }),
  editorial: (slug: string) => request<Editorial>("GET", `/problems/${encodeURIComponent(slug)}/editorial`),
  insight: (slug: string) => request<Insight>("GET", `/problems/${encodeURIComponent(slug)}/insight`),
  // Premium checkout by bank transfer
  paymentConfig: () => request<PaymentConfig>("GET", "/payments/config"),
  createOrder: (audience: PlanAudience, months: PlanMonths, bankCode: string, buyer: BuyerInfo, studentProof?: string) =>
    request<PaymentOrder>("POST", "/payments/orders", {
      audience,
      months,
      bank_code: bankCode,
      student_proof: studentProof || null,
      ...buyer,
    }),
  myOrders: () => request<PaymentOrder[]>("GET", "/payments/orders"),
  markTransferred: (code: string) => request<PaymentOrder>("POST", `/payments/orders/${encodeURIComponent(code)}/transferred`),
  cancelOrder: (code: string) => request<PaymentOrder>("POST", `/payments/orders/${encodeURIComponent(code)}/cancel`),
  adminAnalytics: (period: AnalyticsPeriod, tz: string, lang: string) =>
    request<AdminAnalytics>("GET", "/admin/analytics", undefined, { period, tz, lang }),
  adminPayments: (status: "open" | "all") => request<AdminPaymentOrder[]>("GET", "/admin/payments", undefined, { status }),
  adminConfirmPayment: (code: string, note?: string) =>
    request<AdminPaymentOrder>("POST", `/admin/payments/${encodeURIComponent(code)}/confirm`, { note: note || null }),
  adminRejectPayment: (code: string, note?: string) =>
    request<AdminPaymentOrder>("POST", `/admin/payments/${encodeURIComponent(code)}/reject`, { note: note || null }),
  tutor: (slug: string) => request<TutorState>("GET", `/problems/${encodeURIComponent(slug)}/tutor`),
  askTutor: (slug: string, message: string, code?: string) =>
    request<TutorReply>("POST", `/problems/${encodeURIComponent(slug)}/tutor`, { message, code }),
  submitInsight: (slug: string, body: string) =>
    request<Insight>("POST", `/problems/${encodeURIComponent(slug)}/insight`, { body }),

  notifications: () => request<NotificationList>("GET", "/notifications"),
  readNotification: (id: number) => request<void>("POST", `/notifications/${id}/read`),
  readAllNotifications: () => request<void>("POST", "/notifications/read-all"),

  topics: (course?: CourseKey) => request<TopicListItem[]>("GET", "/topics", undefined, { course }),
  enrollments: () => request<Enrollments>("GET", "/courses/enrollments"),
  enroll: (course: CourseKey, on = true) => request<EnrollResult>(on ? "POST" : "DELETE", `/courses/${course}/enroll`),
  topic: (slug: string, query?: { difficulty?: string; status?: string; tag?: string }) =>
    request<TopicDetail>("GET", `/topics/${encodeURIComponent(slug)}`, undefined, query),
  problems: (query?: Query) => request<ProblemListItem[]>("GET", "/problems", undefined, query),
  problem: (slug: string) => request<ProblemDetail>("GET", `/problems/${encodeURIComponent(slug)}`),
  visibleData: (slug: string) => request<VisibleData>("GET", `/problems/${encodeURIComponent(slug)}/visible-data`),
  timerBeat: (slug: string, elapsedMs: number, keepalive = false) =>
    request<ProblemTimer>("POST", `/problems/${encodeURIComponent(slug)}/timer`, { elapsed_ms: elapsedMs }, undefined, {
      keepalive,
    }),
  bookmark: (slug: string, on: boolean) =>
    request<{ bookmarked: boolean }>(on ? "PUT" : "DELETE", `/problems/${encodeURIComponent(slug)}/bookmark`),

  submit: (problemSlug: string, code: string, mode: SubmissionMode) =>
    request<SubmissionAccepted>("POST", "/submissions", { problem_slug: problemSlug, code, mode }),
  activity: (query: { from: string; to: string; tz: string }) => request<Activity>("GET", "/me/activity", undefined, query),
  submission: (id: string, waitMs = 0) =>
    request<Submission>("GET", `/submissions/${encodeURIComponent(id)}`, undefined, waitMs ? { wait_ms: waitMs } : undefined),
  submissions: (query?: { problem_slug?: string; mode?: SubmissionMode; before?: string; limit?: number }) =>
    request<SubmissionListItem[]>("GET", "/submissions", undefined, query),

  rankings: (period: RankingPeriod, tz: string) => request<Rankings>("GET", "/rankings", undefined, { period, tz }),

  discussPosts: (query?: { category?: DiscussCategory; q?: string }) =>
    request<DiscussPostList>("GET", "/discuss/posts", undefined, query),
  discussPost: (id: number) => request<DiscussPost>("GET", `/discuss/posts/${id}`),
  createDiscussPost: (body: DiscussPostCreate) => request<DiscussPost>("POST", "/discuss/posts", body),
  addDiscussComment: (id: number, input: CommentInput) =>
    request<DiscussPost>("POST", `/discuss/posts/${id}/comments`, input),
  reactDiscussPost: (id: number, kind: ReactionKind | null) =>
    request<Reactions>("PUT", `/discuss/posts/${id}/reaction`, { kind }),
  reactDiscussComment: (id: number, kind: ReactionKind | null) =>
    request<Reactions>("PUT", `/discuss/comments/${id}/reaction`, { kind }),
  deleteDiscussPost: (id: number) => request<void>("DELETE", `/discuss/posts/${id}`),
  deleteDiscussComment: (id: number) => request<void>("DELETE", `/discuss/comments/${id}`),

  daxReference: () => request<DaxReference>("GET", "/reference/dax"),
  lesson: (topicSlug: string) => request<Lesson>("GET", `/topics/${encodeURIComponent(topicSlug)}/lesson`),
  setLearned: (topicSlug: string, on: boolean) =>
    request<{ learned: boolean }>(on ? "PUT" : "DELETE", `/topics/${encodeURIComponent(topicSlug)}/lesson/learned`),
  addLessonComment: (topicSlug: string, input: CommentInput) =>
    request<Lesson>("POST", `/topics/${encodeURIComponent(topicSlug)}/lesson/comments`, input),
  reactLessonComment: (id: number, kind: ReactionKind | null) =>
    request<Reactions>("PUT", `/lesson-comments/${id}/reaction`, { kind }),
  deleteLessonComment: (id: number) => request<void>("DELETE", `/lesson-comments/${id}`),
  quiz: (slug: string) => request<Quiz>("GET", `/quizzes/${encodeURIComponent(slug)}`),
  attemptQuiz: (slug: string, answers: QuizAnswer[]) =>
    request<QuizAttemptResult>("POST", `/quizzes/${encodeURIComponent(slug)}/attempts`, { answers }),
};

/** Flush the solve timer while the page is closing (keepalive survives unload). */
export function timerBeacon(slug: string, elapsedMs: number): void {
  if (elapsedMs <= 0) return;
  try {
    void fetch(`${BASE}/problems/${encodeURIComponent(slug)}/timer`, {
      method: "POST",
      credentials: "include",
      keepalive: true,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ elapsed_ms: Math.min(elapsedMs, 600000) }),
    });
  } catch {
    /* best effort */
  }
}

/** Wait for a submission to be done/failed (or `timeoutMs` passes). Speed (2026-12-16): long polling, the
 * API holds each request until grading ends (at most LONG_POLL_MS), so the result shows ~0.1 s after it is
 * ready instead of on the next one-second poll. `firstDelayMs` is kept for callers; it is no longer waited. */
const LONG_POLL_MS = 8000;
export async function waitForSubmission(
  id: string,
  firstDelayMs: number,
  onUpdate?: (s: Submission) => void,
  timeoutMs = 90_000,
): Promise<Submission> {
  void firstDelayMs;
  const started = Date.now();
  let failures = 0; // a dropped connection while waiting does not lose the result: ask again, up to 3 times in a row
  for (;;) {
    let sub: Submission;
    try {
      sub = await api.submission(id, LONG_POLL_MS);
      failures = 0;
    } catch (e) {
      const transient = e instanceof ApiError && (e.status === 0 || e.status >= 500);
      if (!transient || ++failures > 3) throw e;
      await new Promise((r) => setTimeout(r, 1000 * failures));
      continue;
    }
    onUpdate?.(sub);
    if (sub.status === "done" || sub.status === "failed") return sub;
    if (Date.now() - started > timeoutMs) {
      throw new ApiError(504, "grading_timeout", "Grading is taking too long. Check Submissions later.");
    }
  }
}
