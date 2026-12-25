// apps/web/src/app/admin/analytics/page.tsx
// Interactive admin learner dashboard (owner request 2026-12-15/16). Data: GET /api/admin/analytics, whose
// `records` holds every counted learner and their daily events per course; lib/adminAnalytics.ts re-aggregates
// them for the current filters, so a click on a KPI, a funnel step, an action, a day, a course or a learner
// filters every other panel. Charts: components/admin/AnalyticsCharts.tsx (no gridlines, brand colors).
"use client";

import Link from "next/link";
import { useCallback, useEffect, useMemo, useState } from "react";
import {
  Activity,
  ArrowDown,
  ArrowUp,
  BookOpen,
  CheckCircle2,
  Crown,
  Filter,
  Mail,
  MousePointerClick,
  Phone,
  RefreshCw,
  Search,
  Send,
  UserPlus,
  Users,
  Wallet,
  X,
  type LucideIcon,
} from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { Legend, TrendChart, type Point, type Series } from "@/components/admin/AnalyticsCharts";
import { ErrorBox, Spinner } from "@/components/ui/States";
import { MembersDialog, Nickname, type OpenList } from "@/components/admin/CourseMembers";
import { compute, NO_FILTERS, type MemberGroup, type Computed, type Filters, type LearnerRow, type StepKey } from "@/lib/adminAnalytics";
import { api, ApiError } from "@/lib/api/client";
import type { AdminAnalytics, AnalyticsPeriod, CourseKey } from "@/lib/api/models";
import { COURSE, courseText } from "@/lib/courses";
import { formatDate, formatDateTime } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import { usePageTitle } from "@/lib/usePageTitle";
import { useAuth } from "@/lib/useUser";

// ------------------------------------------------------------------ texts (admin page: local dictionary)
const VI = {
  title: "Thống kê học viên",
  subtitle: "Dashboard tương tác: bấm vào thẻ số liệu, bước phễu, ngày trên biểu đồ, khóa học hoặc một học viên để lọc toàn bộ trang.",
  forbidden: "Trang này chỉ dành cho tài khoản admin.",
  updated: "Cập nhật lúc",
  refresh: "Tải lại",
  periods: { "7d": "7 ngày", "30d": "30 ngày", "90d": "90 ngày", "365d": "12 tháng", all: "Từ ngày bắt đầu" } as Record<AnalyticsPeriod, string>,
  startNote: (d: string) =>
    `Dữ liệu được tính từ ${d}: chỉ đếm hoạt động từ ngày này. Tài khoản cũ quay lại học vẫn được tính; tài khoản test lehungphuc1407 và tài khoản admin không tính.`,
  filtering: "Đang lọc",
  noFilter: "Chưa lọc: bấm vào bất kỳ thẻ, cột, bước, ngày hoặc học viên nào để lọc.",
  clearAll: "Xóa tất cả bộ lọc",
  range: "Khoảng thời gian",
  plan: { premium: "Học viên Premium", free: "Học viên Miễn phí" },
  kpi: {
    visited: ["Học viên đã vào web", "Đăng ký, đăng nhập hoặc học"],
    signups: ["Học viên mới", "Đăng ký trong khoảng đang xem"],
    active: ["Học viên hoạt động", "Làm bài, học lý thuyết hoặc quiz"],
    enrollments: ["Lượt ghi danh", "Ghi danh khóa học"],
    submits: ["Lượt nộp bài", "Số lần bấm Nộp bài"],
    solves: ["Bài giải được", "Lần đầu giải đúng một bài"],
    premium: ["Học viên Premium", "Đang còn hạn Premium"],
    revenue: ["Doanh thu", "Đơn Premium đã xác nhận"],
  },
  part: "Học viên đã làm gì",
  partHelp: "Mỗi học viên đếm 1 lần cho mỗi việc. Bấm một dòng để chỉ xem những học viên đó.",
  colUsers: "Học viên",
  colShare: "% đã vào web",
  colActions: "Lượt",
  steps: {
    visited: ["Đã vào web", "Đăng ký, đăng nhập hoặc học"],
    signed_up: ["Đăng ký tài khoản", "Tạo tài khoản trong khoảng đang xem"],
    returning: ["Tài khoản cũ quay lại", "Có tài khoản từ trước"],
    started: ["Bắt đầu học", "Chạy thử / nộp bài, học lý thuyết hoặc quiz"],
    lessons: ["Học lý thuyết", "Đánh dấu đã học một bài"],
    quizzes: ["Làm quiz", "Làm ít nhất một quiz"],
    runs: ["Chạy thử code", "Bấm Chạy thử"],
    submits: ["Nộp bài", "Bấm Nộp bài để chấm"],
    solves: ["Giải đúng bài", "Ít nhất 1 bài đúng toàn bộ test"],
    solved10: ["Học viên tích cực", "Giải từ 10 bài trở lên"],
    enrollments: ["Ghi danh khóa học", "Bấm Ghi danh một khóa"],
    paid: ["Mua Premium", "Có đơn thanh toán đã xác nhận"],
  } as Record<StepKey, [string, string]>,
  funnel: "Phễu chuyển đổi",
  funnelHelp: "Học viên đăng ký trong khoảng đang xem: bao nhiêu người đi tới từng bước.",
  ofSignups: "so với đăng ký",
  stepConv: "từ bước trước",
  biggestDrop: "Rơi nhiều nhất",
  sideTitle: "Chuyển đổi khác (so với số đăng ký)",
  trendPeople: "Học viên mới và học viên hoạt động",
  trendWork: "Lượt nộp bài và bài giải được",
  clickDay: "Bấm một ngày để lọc",
  series: { signups: "Học viên mới", active: "Học viên hoạt động", submits: "Lượt nộp bài", solves: "Bài giải được" },
  courses: "Tham gia theo khóa học",
  coursesHelp: "Bấm vào con số ở cột Ghi danh, Bắt đầu, Có kết quả hoặc Hoàn thành để xem đó là những ai. Bấm tên khóa để lọc cả trang. % nhỏ = so với số người bắt đầu.",
  whoIs: "Xem danh sách học viên",
  col: {
    course: "Khóa học",
    bars: "Ghi danh → Bắt đầu → Kết quả",
    enrolled: "Ghi danh",
    started: "Bắt đầu",
    solvers: "Có kết quả",
    completed: "Hoàn thành",
    progress: "Tiến độ TB",
    accept: "Nộp đúng",
  },
  legend: { enrolled: "Ghi danh", started: "Bắt đầu học", solvers: "Có kết quả" },
  theoryTag: "Lý thuyết",
  people: "Toàn bộ học viên",
  peopleHelp: (n: number) => `${n} học viên theo bộ lọc hiện tại. Kéo thanh cuộn để xem hết, bấm tiêu đề cột để sắp xếp, bấm một học viên để xem chi tiết.`,
  search: "Tìm tên, biệt danh, email, SĐT…",
  colL: {
    name: "Học viên",
    nick: "Biệt danh",
    joined: "Ngày đăng ký",
    last: "Học gần nhất",
    courses: "Ghi danh",
    solves: "Bài giải",
    submits: "Lượt nộp",
    lessons: "Lý thuyết",
    plan: "Gói",
  },
  free: "Miễn phí",
  never: "Chưa học",
  detail: "Chi tiết học viên",
  pickLearner: "Bấm một học viên trong bảng để xem chi tiết: liên hệ, gói học, khóa đã ghi danh và hoạt động.",
  d: {
    contact: "Liên hệ",
    nick: "Biệt danh",
    joined: "Đăng ký",
    lastLogin: "Đăng nhập gần nhất",
    lastActive: "Học gần nhất",
    plan: "Gói học",
    until: "hết hạn",
    occupation: "Nghề nghiệp",
    goal: "Mục tiêu",
    paid: "Đã thanh toán",
    courses: "Khóa đã ghi danh",
    activity: "Hoạt động (khoảng đang xem)",
    none: "Chưa ghi danh khóa nào",
    months: (m: number) => `gói ${m} tháng`,
    solvedOf: (a: number, b: number) => `${a}/${b} bài`,
  },
  hardest: "Bài khó nhất với học viên",
  hardestHelp: "Theo khóa đang lọc (nếu có): tỷ lệ giải được thấp nhất trước, rồi đến bài cần nhiều lần nộp nhất.",
  solvedOf: (a: number, b: number) => `${a}/${b} học viên giải được`,
  avgTries: (n: number) => `TB ${n} lần nộp`,
  none: "Không có dữ liệu với bộ lọc này.",
  defsTitle: "Cách tính các chỉ số",
  defs: [
    "Chỉ đếm hoạt động từ 15/12/2026. Học viên được tính khi đăng ký, đăng nhập hoặc học trong khoảng đang xem. Tài khoản admin và tài khoản test lehungphuc1407 không tính.",
    "Lọc theo khóa: chỉ giữ học viên đã ghi danh hoặc học khóa đó, và chỉ đếm hoạt động của khóa đó.",
    "Phễu: học viên đăng ký trong khoảng đang xem; mỗi bước nằm trong bước trước. Ghi danh và mua Premium tính riêng, so với số đăng ký.",
    "Có kết quả: khóa có bài tập = giải được ít nhất 1 bài; khóa lý thuyết = học ít nhất 1 bài. Hoàn thành = giải hết bài (hoặc học hết lý thuyết).",
    "Biệt danh: tên học viên tự đặt trong hồ sơ. Ai chưa đặt thì hiện chữ xám, là tên rút gọn mà web đang cho người khác thấy (ví dụ Thảo N.).",
    "Đăng nhập: web lưu lần đăng nhập gần nhất của mỗi học viên.",
  ],
};
type Dict = typeof VI;
const EN: Dict = {
  ...VI,
  title: "Learner analytics",
  subtitle: "Interactive dashboard: click a KPI, a funnel step, a day, a course or a learner to filter the whole page.",
  forbidden: "This page is for admin accounts only.",
  updated: "Updated",
  refresh: "Reload",
  periods: { "7d": "7 days", "30d": "30 days", "90d": "90 days", "365d": "12 months", all: "Since start" },
  startNote: (d: string) => `Figures start on ${d}. Returning accounts count; the test account lehungphuc1407 and admins do not.`,
  filtering: "Filters",
  noFilter: "No filter: click any card, row, step, day or learner to filter.",
  clearAll: "Clear all filters",
  range: "Range",
  plan: { premium: "Premium learners", free: "Free learners" },
  part: "What learners did",
  partHelp: "Each learner counted once per row. Click a row to keep only those learners.",
  colUsers: "Learners",
  colShare: "% on site",
  colActions: "Actions",
  funnel: "Conversion funnel",
  funnelHelp: "Learners who signed up in the range: how many reached each step.",
  ofSignups: "of signups",
  stepConv: "from previous step",
  biggestDrop: "Biggest drop",
  sideTitle: "Other conversions (of signups)",
  trendPeople: "New and active learners",
  trendWork: "Submissions and problems solved",
  clickDay: "Click a day to filter",
  courses: "Participation by course",
  coursesHelp: "Click a number to see who those learners are. Click a course name to filter the page. Small % = of learners who started.",
  whoIs: "See the learners",
  people: "All learners",
  peopleHelp: (n: number) => `${n} learners with the current filters. Scroll to see all, click a header to sort, click a learner for details.`,
  search: "Search name, nickname, email, phone…",
  free: "Free",
  never: "Not yet",
  detail: "Learner details",
  pickLearner: "Click a learner in the table to see contact, plan, courses and activity.",
  hardest: "Hardest problems for learners",
  hardestHelp: "For the filtered course (if any): lowest solve rate first, then the most submissions needed.",
  solvedOf: (a: number, b: number) => `${a}/${b} learners solved it`,
  avgTries: (n: number) => `avg ${n} submissions`,
  none: "No data with these filters.",
};

const PERIODS: AnalyticsPeriod[] = ["7d", "30d", "90d", "365d", "all"];
const pct = (a: number, b: number) => (b > 0 ? Math.round((1000 * a) / b) / 10 : 0);
const BRAND_GRADIENT = "linear-gradient(90deg, #af445a 0%, #974c86 50%, #8054b3 100%)";

type SortKey = "name" | "nick" | "joined" | "last" | "courses" | "solves" | "submits" | "lessons";

export default function AdminAnalyticsPage() {
  const { t, lang } = useI18n();
  const L = lang === "vi" ? VI : EN;
  const locale = lang === "vi" ? "vi-VN" : "en-GB";
  const { user, ready } = useAuth();
  const [period, setPeriod] = useState<AnalyticsPeriod>("all");
  const [data, setData] = useState<AdminAnalytics | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [f, setF] = useState<Filters>(NO_FILTERS);
  const [list, setList] = useState<OpenList | null>(null); // learners behind a number of the course table
  usePageTitle(L.title);

  const load = useCallback(() => {
    setLoading(true);
    setError(null);
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "Asia/Ho_Chi_Minh";
    api
      .adminAnalytics("all", tz, lang) // every record once; periods are applied in the browser
      .then(setData)
      .catch((e) => setError(e instanceof ApiError ? e.message : String(e)))
      .finally(() => setLoading(false));
  }, [lang]);

  useEffect(() => {
    if (user?.role === "admin") load();
  }, [user, load]);

  const c = useMemo(() => (data ? compute(data, period, f) : null), [data, period, f]);
  const num = (v: number) => v.toLocaleString(locale);
  const courseName = useCallback((k: CourseKey) => (COURSE[k] ? courseText(t, COURSE[k]).title : k), [t]);
  const toggle = <K extends keyof Filters>(key: K, value: Filters[K]) => setF((cur) => ({ ...cur, [key]: cur[key] === value ? null : value }));

  return (
    <>
      <AppHeader />
      <main className="page-container py-8">
        <div className="flex flex-wrap items-end gap-4">
          <div>
            <p className="text-xs font-bold uppercase tracking-[0.18em] text-brand-600">Admin</p>
            <h1 className="mt-1 text-3xl font-extrabold tracking-tight text-stone-900">{L.title}</h1>
            <p className="mt-1 max-w-2xl text-sm text-stone-500">{L.subtitle}</p>
          </div>
          <div className="flex min-w-0 max-w-full flex-wrap items-center gap-2 sm:ml-auto">
            <div className="scroll-thin inline-flex max-w-full overflow-x-auto whitespace-nowrap rounded-xl border border-stone-200 bg-white p-1 shadow-sm">
              {PERIODS.map((p) => (
                <button
                  key={p}
                  onClick={() => {
                    setPeriod(p);
                    setF((cur) => ({ ...cur, day: null }));
                  }}
                  className={clsx(
                    "rounded-lg px-3 py-1.5 text-sm font-semibold transition",
                    period === p ? "bg-brand-gradient text-white shadow-sm" : "text-stone-600 hover:text-stone-900",
                  )}
                >
                  {L.periods[p]}
                </button>
              ))}
            </div>
            <button
              onClick={load}
              disabled={loading}
              className="flex items-center gap-1.5 rounded-xl border border-stone-200 bg-white px-3 py-2 text-sm font-semibold text-stone-600 shadow-sm hover:text-brand-700 disabled:opacity-50"
            >
              <RefreshCw className={clsx("h-4 w-4", loading && "animate-spin")} /> {L.refresh}
            </button>
          </div>
        </div>

        {!ready && <Spinner />}
        {ready && user?.role !== "admin" && (
          <div className="mt-6">
            <ErrorBox message={L.forbidden} />
          </div>
        )}
        {error && (
          <div className="mt-6">
            <ErrorBox message={error} />
          </div>
        )}
        {user?.role === "admin" && !data && !error && (
          <div className="mt-10">
            <Spinner />
          </div>
        )}

        {data && c && (
          <div className={clsx("transition-opacity", loading && "opacity-60")}>
            <p className="mt-2 text-xs text-stone-400">
              {L.updated} {formatDateTime(data.generated_at, lang)} · {L.startNote(formatDate(data.data_start, lang))}
            </p>
            <FilterBar f={f} setF={setF} c={c} L={L} lang={lang} data={data} courseName={courseName} />
            <Kpis c={c} f={f} setF={setF} L={L} num={num} />
            <div className="mt-6 grid gap-6 xl:grid-cols-2">
              <Participation c={c} f={f} toggle={toggle} L={L} num={num} />
              <Funnel c={c} f={f} toggle={toggle} L={L} num={num} />
            </div>
            <Trends c={c} f={f} toggle={toggle} L={L} locale={locale} lang={lang} />
            <Courses c={c} f={f} toggle={toggle} L={L} num={num} courseName={courseName} onOpen={(course, group) => setList({ course, group })} />
            {list && (
              <MembersDialog
                row={c.courses.find((r) => r.course === list.course)!}
                group={list.group}
                title={courseName(list.course)}
                range={[c.from, c.to]}
                lang={lang}
                onGroup={(group) => setList({ ...list, group })}
                onClose={() => setList(null)}
                onPick={(i) => {
                  setList(null);
                  setF((cur) => ({ ...cur, learner: i }));
                  requestAnimationFrame(() => document.getElementById("learner-detail")?.scrollIntoView({ behavior: "smooth", block: "center" }));
                }}
              />
            )}
            <div id="learner-detail" className="mt-6 grid scroll-mt-32 gap-6 xl:grid-cols-[minmax(0,1fr)_320px]">
              <LearnerTable c={c} f={f} toggle={toggle} L={L} lang={lang} />
              <LearnerDetail data={data} c={c} f={f} L={L} lang={lang} num={num} courseName={courseName} />
            </div>
            <Hardest data={data} f={f} L={L} courseName={courseName} />
            <section className="mt-6 rounded-2xl border border-stone-200 bg-white p-5 text-sm text-stone-600 shadow-sm">
              <h2 className="font-bold text-stone-900">{L.defsTitle}</h2>
              <ul className="mt-2 list-disc space-y-1 pl-5">
                {L.defs.map((d) => (
                  <li key={d}>{d}</li>
                ))}
              </ul>
            </section>
          </div>
        )}
      </main>
    </>
  );
}

type Toggle = <K extends keyof Filters>(key: K, value: Filters[K]) => void;

// ------------------------------------------------------------------ active filters
function FilterBar({
  f,
  setF,
  c,
  L,
  lang,
  data,
  courseName,
}: {
  f: Filters;
  setF: (f: Filters | ((cur: Filters) => Filters)) => void;
  c: Computed;
  L: Dict;
  lang: string;
  data: AdminAnalytics;
  courseName: (k: CourseKey) => string;
}) {
  const chips: { label: string; clear: () => void }[] = [];
  if (f.day) chips.push({ label: formatDate(`${f.day}T00:00:00`, lang), clear: () => setF((x) => ({ ...x, day: null })) });
  if (f.course) chips.push({ label: courseName(f.course), clear: () => setF((x) => ({ ...x, course: null })) });
  if (f.step) chips.push({ label: L.steps[f.step][0], clear: () => setF((x) => ({ ...x, step: null })) });
  if (f.plan) chips.push({ label: L.plan[f.plan], clear: () => setF((x) => ({ ...x, plan: null })) });
  if (f.learner !== null) {
    const who = data.records.learners.find((l) => l.i === f.learner);
    chips.push({ label: who?.name ?? "—", clear: () => setF((x) => ({ ...x, learner: null })) });
  }
  return (
    <div className="sticky top-14 z-20 mt-4 flex flex-wrap items-center gap-2 rounded-2xl border border-stone-200 bg-white/95 px-4 py-2.5 shadow-sm backdrop-blur">
      <span className="flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-stone-500">
        <Filter className="h-3.5 w-3.5" aria-hidden="true" /> {L.filtering}
      </span>
      <span className="rounded-full bg-stone-100 px-2.5 py-1 text-xs text-stone-600">
        {L.range}: {formatDate(`${c.from}T00:00:00`, lang)}
        {c.from !== c.to && ` → ${formatDate(`${c.to}T00:00:00`, lang)}`}
      </span>
      {chips.length === 0 && (
        <span className="flex items-center gap-1.5 text-xs text-stone-400">
          <MousePointerClick className="h-3.5 w-3.5" aria-hidden="true" /> {L.noFilter}
        </span>
      )}
      {chips.map((ch) => (
        <button
          key={ch.label}
          onClick={ch.clear}
          className="flex items-center gap-1 rounded-full bg-brand-gradient px-2.5 py-1 text-xs font-semibold text-white hover:brightness-110"
        >
          {ch.label} <X className="h-3 w-3" aria-hidden="true" />
        </button>
      ))}
      {chips.length > 0 && (
        <button onClick={() => setF(NO_FILTERS)} className="ml-auto text-xs font-semibold text-brand-700 hover:underline">
          {L.clearAll}
        </button>
      )}
    </div>
  );
}

// ------------------------------------------------------------------ KPI tiles (clickable)
function Kpis({
  c,
  f,
  setF,
  L,
  num,
}: {
  c: Computed;
  f: Filters;
  setF: (f: Filters | ((cur: Filters) => Filters)) => void;
  L: Dict;
  num: (v: number) => string;
}) {
  const tiles: { key: keyof Dict["kpi"]; icon: LucideIcon; value: string; step?: StepKey; plan?: "premium" }[] = [
    { key: "visited", icon: Users, value: num(c.kpi.visited) },
    { key: "signups", icon: UserPlus, value: num(c.kpi.signups), step: "signed_up" },
    { key: "active", icon: Activity, value: num(c.kpi.active), step: "started" },
    { key: "enrollments", icon: BookOpen, value: num(c.kpi.enrollments), step: "enrollments" },
    { key: "submits", icon: Send, value: num(c.kpi.submits), step: "submits" },
    { key: "solves", icon: CheckCircle2, value: num(c.kpi.solves), step: "solves" },
    { key: "premium", icon: Crown, value: num(c.kpi.premium), plan: "premium" },
    { key: "revenue", icon: Wallet, value: `${num(c.kpi.revenue)} ₫`, step: "paid" },
  ];
  return (
    <section className="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
      {tiles.map(({ key, icon: Icon, value, step, plan }) => {
        const active = (step && f.step === step) || (plan && f.plan === plan);
        const clickable = Boolean(step || plan);
        return (
          <button
            key={key}
            disabled={!clickable}
            onClick={() =>
              setF((cur) =>
                step ? { ...cur, step: cur.step === step ? null : step } : plan ? { ...cur, plan: cur.plan === plan ? null : plan } : cur,
              )
            }
            className={clsx(
              "rounded-2xl border bg-white p-4 text-left shadow-sm transition",
              active ? "border-brand-500 ring-2 ring-brand-200" : "border-stone-200",
              clickable && "hover:border-brand-300 hover:shadow-md",
            )}
          >
            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-stone-500">
              <span className={clsx("grid h-7 w-7 place-items-center rounded-lg", active ? "bg-brand-gradient text-white" : "bg-brand-50 text-brand-700")}>
                <Icon className="h-4 w-4" aria-hidden="true" />
              </span>
              {L.kpi[key][0]}
            </div>
            <p className="mt-3 text-[28px] font-extrabold leading-none tabular-nums text-stone-900">{value}</p>
            <p className="mt-2 text-xs text-stone-400">{L.kpi[key][1]}</p>
          </button>
        );
      })}
    </section>
  );
}

// ------------------------------------------------------------------ participation (clickable rows)
function Participation({ c, f, toggle, L, num }: { c: Computed; f: Filters; toggle: Toggle; L: Dict; num: (v: number) => string }) {
  const base = Math.max(1, c.kpi.visited);
  return (
    <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
      <h2 className="text-lg font-bold text-stone-900">{L.part}</h2>
      <p className="text-sm text-stone-500">{L.partHelp}</p>
      <div className="mt-3 divide-y divide-stone-100">
        {c.participation.map((s) => {
          const share = pct(s.users, base);
          const active = f.step === s.key;
          return (
            <button
              key={s.key}
              onClick={() => toggle("step", s.key)}
              className={clsx(
                "grid w-full grid-cols-[minmax(0,1fr)_56px_minmax(0,0.9fr)_56px] items-center gap-3 rounded-lg px-2 py-2.5 text-left transition",
                active ? "bg-brand-50" : "hover:bg-stone-50",
              )}
            >
              <span className="min-w-0">
                <span className="block truncate font-semibold text-stone-900">{L.steps[s.key][0]}</span>
                <span className="block truncate text-xs text-stone-400">{L.steps[s.key][1]}</span>
              </span>
              <span className="text-right text-lg font-extrabold tabular-nums text-stone-900">{num(s.users)}</span>
              <span className="flex items-center gap-2">
                <span className="h-2.5 flex-1 overflow-hidden rounded-full" style={{ background: "var(--viz-track)" }}>
                  <span
                    className="block h-full rounded-full"
                    style={{ width: `${Math.min(100, share)}%`, background: s.key === "paid" ? "var(--viz-2)" : "var(--viz-1)" }}
                  />
                </span>
                <span className="w-11 text-right text-xs tabular-nums text-stone-600">{share}%</span>
              </span>
              <span className="text-right text-xs tabular-nums text-stone-500">
                {num(s.actions)} <span className="text-stone-300">{L.colActions.toLowerCase()}</span>
              </span>
            </button>
          );
        })}
      </div>
    </section>
  );
}

// ------------------------------------------------------------------ funnel (clickable steps)
function Funnel({ c, f, toggle, L, num }: { c: Computed; f: Filters; toggle: Toggle; L: Dict; num: (v: number) => string }) {
  const first = Math.max(1, c.funnel[0]?.count ?? 0);
  let drop = -1;
  let worst = 2;
  c.funnel.forEach((s, i) => {
    if (i === 0) return;
    const prev = c.funnel[i - 1].count;
    if (prev < 2) return;
    const rate = s.count / prev;
    if (rate < worst) {
      worst = rate;
      drop = i;
    }
  });
  return (
    <section className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
      <h2 className="text-lg font-bold text-stone-900">{L.funnel}</h2>
      <p className="text-sm text-stone-500">{L.funnelHelp}</p>
      <ol className="mt-3 space-y-1.5">
        {c.funnel.map((s, i) => {
          const share = pct(s.count, first);
          const prev = i > 0 ? c.funnel[i - 1].count : null;
          const step = prev ? pct(s.count, prev) : null;
          const active = f.step === s.key;
          return (
            <li key={s.key}>
              <button
                onClick={() => toggle("step", s.key)}
                className={clsx("grid w-full grid-cols-[150px_minmax(0,1fr)_118px] items-center gap-3 rounded-lg px-2 py-1.5 text-left transition", active ? "bg-brand-50" : "hover:bg-stone-50")}
              >
                <span className="truncate text-sm font-semibold text-stone-900">
                  <span className="mr-1 text-stone-400">{i + 1}.</span>
                  {L.steps[s.key][0]}
                </span>
                <span className="relative h-8 overflow-hidden rounded-lg" style={{ background: "var(--viz-track)" }}>
                  <span
                    className="flex h-full items-center rounded-lg px-2.5 text-sm font-bold text-white"
                    style={{ width: `${s.count ? Math.max(share, 3) : 0}%`, background: BRAND_GRADIENT, opacity: 1 - i * 0.1 }}
                  >
                    {share >= 14 ? num(s.count) : ""}
                  </span>
                  {share < 14 && (
                    <span className="absolute inset-y-0 flex items-center text-sm font-bold text-stone-800" style={{ left: `calc(${Math.max(share, 3)}% + 6px)` }}>
                      {num(s.count)}
                    </span>
                  )}
                </span>
                <span className="text-right text-xs">
                  <span className="block font-semibold text-stone-800">
                    {share}% <span className="font-normal text-stone-400">{L.ofSignups}</span>
                  </span>
                  {step !== null && (
                    <span className={clsx("mt-0.5 inline-block rounded-full px-1.5 py-0.5 font-semibold", drop === i ? "bg-amber-100 text-amber-800" : "bg-stone-100 text-stone-600")}>
                      {drop === i && `${L.biggestDrop} · `}
                      {step}%
                    </span>
                  )}
                </span>
              </button>
            </li>
          );
        })}
      </ol>
      <p className="mt-4 text-xs font-semibold uppercase tracking-wider text-stone-500">{L.sideTitle}</p>
      <div className="mt-2 grid gap-2 sm:grid-cols-2">
        {c.side.map((s) => (
          <button
            key={s.key}
            onClick={() => toggle("step", s.key)}
            className={clsx("rounded-xl border p-3 text-left transition", f.step === s.key ? "border-brand-500 bg-brand-50" : "border-stone-200 hover:bg-stone-50")}
          >
            <p className="text-sm font-semibold text-stone-900">{L.steps[s.key][0]}</p>
            <p className="mt-1 flex items-baseline gap-2">
              <span className="text-2xl font-extrabold tabular-nums text-stone-900">{num(s.count)}</span>
              <span className="text-sm font-semibold text-brand-700">{pct(s.count, first)}%</span>
            </p>
          </button>
        ))}
      </div>
    </section>
  );
}

// ------------------------------------------------------------------ trends (click a day)
function Trends({ c, f, toggle, L, locale, lang }: { c: Computed; f: Filters; toggle: Toggle; L: Dict; locale: string; lang: string }) {
  const points: Point[] = c.series.map((s) => {
    const d = new Date(`${s.date}T00:00:00`);
    return {
      label: formatDate(d, lang, { day: "2-digit", month: "2-digit" }),
      long: formatDate(d, lang, { weekday: "short", day: "2-digit", month: "2-digit", year: "numeric" }),
      values: { signups: s.signups, active: s.active, submits: s.submits, solves: s.solves },
    };
  });
  const selected = f.day ? c.series.findIndex((s) => s.date === f.day) : null;
  const people: Series[] = [
    { key: "active", label: L.series.active, color: "var(--viz-1)", kind: "line" },
    { key: "signups", label: L.series.signups, color: "var(--viz-2)", kind: "line" },
  ];
  const work: Series[] = [
    { key: "submits", label: L.series.submits, color: "var(--viz-1)", kind: "bar" },
    { key: "solves", label: L.series.solves, color: "var(--viz-2)", kind: "line" },
  ];
  return (
    <section className="mt-6 grid gap-6 lg:grid-cols-2">
      {[
        { title: L.trendPeople, series: people },
        { title: L.trendWork, series: work },
      ].map((ch) => (
        <div key={ch.title} className="min-w-0 rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
          <div className="mb-3 flex flex-wrap items-baseline justify-between gap-2">
            <h2 className="text-lg font-bold text-stone-900">
              {ch.title} <span className="text-xs font-normal text-stone-400">· {L.clickDay}</span>
            </h2>
            <Legend series={ch.series} />
          </div>
          <TrendChart
            data={points}
            series={ch.series}
            locale={locale}
            selected={selected !== null && selected >= 0 ? selected : null}
            onSelect={(i) => toggle("day", c.series[i].date)}
          />
        </div>
      ))}
    </section>
  );
}

// ------------------------------------------------------------------ courses (click a row)
function Courses({
  c,
  f,
  toggle,
  L,
  num,
  courseName,
  onOpen,
}: {
  c: Computed;
  f: Filters;
  toggle: Toggle;
  L: Dict;
  num: (v: number) => string;
  courseName: (k: CourseKey) => string;
  onOpen: (course: CourseKey, group: MemberGroup) => void;
}) {
  const rows = [...c.courses].sort((a, b) => b.started - a.started || b.enrolled - a.enrolled);
  const max = Math.max(1, ...rows.map((r) => Math.max(r.enrolled, r.started)));
  // A count that opens the list of its learners.
  const count = (r: (typeof rows)[number], group: MemberGroup, label: string) =>
    r[group] === 0 ? (
      <span className="px-2 text-stone-400">0</span>
    ) : (
      <button
        onClick={(e) => {
          e.stopPropagation();
          onOpen(r.course, group);
        }}
        title={L.whoIs}
        aria-label={`${courseName(r.course)}, ${label}: ${r[group]}. ${L.whoIs}`}
        className="rounded-lg px-2 py-0.5 font-semibold text-brand-700 underline decoration-brand-300 decoration-dotted underline-offset-4 transition hover:bg-brand-50 hover:decoration-solid"
      >
        {num(r[group])}
      </button>
    );
  return (
    <section className="mt-6 overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
      <div className="flex flex-wrap items-end justify-between gap-3 p-5 pb-3">
        <div>
          <h2 className="text-lg font-bold text-stone-900">{L.courses}</h2>
          <p className="text-sm text-stone-500">{L.coursesHelp}</p>
        </div>
        <div className="flex flex-wrap gap-4 text-xs text-stone-600">
          {[
            { label: L.legend.enrolled, color: "var(--viz-1-soft)" },
            { label: L.legend.started, color: "var(--viz-1-mid)" },
            { label: L.legend.solvers, color: "var(--viz-1)" },
          ].map((x) => (
            <span key={x.label} className="flex items-center gap-1.5">
              <span className="inline-block h-2.5 w-2.5 rounded-sm" style={{ background: x.color }} /> {x.label}
            </span>
          ))}
        </div>
      </div>
      <div className="overflow-x-auto">
        <table className="w-full min-w-[860px] text-sm">
          <thead className="whitespace-nowrap bg-stone-50 text-left text-[11px] uppercase tracking-wider text-stone-500">
            <tr>
              <th className="px-5 py-2.5 font-semibold">{L.col.course}</th>
              <th className="w-[24%] px-3 py-2.5 font-semibold">{L.col.bars}</th>
              <th className="px-3 py-2.5 text-right font-semibold">{L.col.enrolled}</th>
              <th className="px-3 py-2.5 text-right font-semibold">{L.col.started}</th>
              <th className="px-3 py-2.5 text-right font-semibold">{L.col.solvers}</th>
              <th className="px-3 py-2.5 text-right font-semibold">{L.col.completed}</th>
              <th className="px-3 py-2.5 text-right font-semibold">{L.col.progress}</th>
              <th className="px-5 py-2.5 text-right font-semibold">{L.col.accept}</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-stone-100">
            {rows.map((r) => {
              const active = f.course === r.course;
              const dim = f.course !== null && !active;
              return (
                <tr
                  key={r.course}
                  onClick={() => toggle("course", r.course)}
                  className={clsx("cursor-pointer transition", active ? "bg-brand-50" : "hover:bg-stone-50", dim && "opacity-45")}
                >
                  <td className="whitespace-nowrap px-5 py-3">
                    <span className={clsx("font-semibold", active ? "text-brand-800" : "text-stone-900")}>{courseName(r.course)}</span>
                    {r.theory && <span className="ml-2 rounded-full bg-stone-100 px-1.5 py-0.5 text-[10px] font-semibold text-stone-500">{L.theoryTag}</span>}
                  </td>
                  <td className="px-3 py-3">
                    <div className="relative h-3 rounded-full" style={{ background: "var(--viz-track)" }}>
                      <div className="absolute inset-y-0 left-0 rounded-full" style={{ width: `${(100 * r.enrolled) / max}%`, background: "var(--viz-1-soft)" }} />
                      <div className="absolute inset-y-0.5 left-0 rounded-full" style={{ width: `${(100 * r.started) / max}%`, background: "var(--viz-1-mid)" }} />
                      <div className="absolute inset-y-1 left-0 rounded-full" style={{ width: `${(100 * r.solvers) / max}%`, background: "var(--viz-1)" }} />
                    </div>
                  </td>
                  <td className="px-3 py-3 text-right tabular-nums">{count(r, "enrolled", L.col.enrolled)}</td>
                  <td className="px-3 py-3 text-right tabular-nums">{count(r, "started", L.col.started)}</td>
                  <td className="px-3 py-3 text-right tabular-nums">
                    {count(r, "solvers", L.col.solvers)}
                    {r.started > 0 && <span className="block pr-2 text-[11px] text-stone-400">{pct(r.solvers, r.started)}%</span>}
                  </td>
                  <td className="px-3 py-3 text-right tabular-nums">
                    {count(r, "completed", L.col.completed)}
                    {r.started > 0 && <span className="block pr-2 text-[11px] text-stone-400">{pct(r.completed, r.started)}%</span>}
                  </td>
                  <td className="px-3 py-3 text-right">
                    <div className="ml-auto flex w-24 items-center gap-2">
                      <div className="h-1.5 flex-1 overflow-hidden rounded-full" style={{ background: "var(--viz-track)" }}>
                        <div className="h-full rounded-full" style={{ width: `${r.avgProgress}%`, background: "var(--viz-1)" }} />
                      </div>
                      <span className="w-10 text-right text-xs tabular-nums text-stone-700">{r.avgProgress}%</span>
                    </div>
                  </td>
                  <td className="px-5 py-3 text-right tabular-nums text-stone-700">{r.theory || !r.submits ? "—" : `${pct(r.accepted, r.submits)}%`}</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </section>
  );
}

// ------------------------------------------------------------------ every learner (scroll, search, sort, click)
function LearnerTable({ c, f, toggle, L, lang }: { c: Computed; f: Filters; toggle: Toggle; L: Dict; lang: string }) {
  const [q, setQ] = useState("");
  const [sort, setSort] = useState<{ key: SortKey; desc: boolean }>({ key: "joined", desc: true });
  const rows = useMemo(() => {
    const needle = q.trim().toLowerCase();
    const list = needle
      ? c.learners.filter((r) => [r.l.name, r.l.public_name, r.l.email, r.l.phone ?? "", r.l.occupation ?? ""].some((v) => v.toLowerCase().includes(needle)))
      : c.learners;
    const val = (r: LearnerRow): string | number => {
      switch (sort.key) {
        case "name":
          return r.l.name.toLowerCase();
        case "nick":
          return (r.l.nickname ?? "").toLowerCase();
        case "joined":
          return r.l.joined_at;
        case "last":
          return r.lastActive ?? "";
        case "courses":
          return r.courses.length;
        case "solves":
          return r.solves;
        case "submits":
          return r.submits;
        case "lessons":
          return r.lessons;
      }
    };
    return [...list].sort((a, b) => {
      const x = val(a);
      const y = val(b);
      const cmp = x < y ? -1 : x > y ? 1 : 0;
      return sort.desc ? -cmp : cmp;
    });
  }, [c.learners, q, sort]);
  const head = (key: SortKey, label: string, right = false) => (
    <th className={clsx("sticky top-0 z-10 bg-stone-50 px-2 py-2.5 font-semibold", right ? "text-right" : key === "name" && "pl-4")}>
      <button
        onClick={() => setSort((s) => ({ key, desc: s.key === key ? !s.desc : true }))}
        className={clsx("inline-flex items-center gap-1 uppercase tracking-wider hover:text-brand-700", sort.key === key && "text-brand-700")}
      >
        {label}
        {sort.key === key && (sort.desc ? <ArrowDown className="h-3 w-3" /> : <ArrowUp className="h-3 w-3" />)}
      </button>
    </th>
  );
  return (
    <section className="overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
      <div className="flex flex-wrap items-end justify-between gap-3 p-5 pb-3">
        <div>
          <h2 className="text-lg font-bold text-stone-900">{L.people}</h2>
          <p className="text-sm text-stone-500">{L.peopleHelp(rows.length)}</p>
        </div>
        <label className="flex w-full items-center gap-2 rounded-xl border border-stone-200 bg-white px-3 py-2 text-sm sm:w-64">
          <Search className="h-4 w-4 text-stone-400" aria-hidden="true" />
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder={L.search} className="w-full bg-transparent outline-none" />
        </label>
      </div>
      {/* Scroll area: drag the scrollbar (both directions) to browse every learner; the header stays on top. */}
      <div className="scroll-thin max-h-[560px] overflow-auto border-t border-stone-100">
        <table className="w-full min-w-[760px] text-sm">
          <thead className="whitespace-nowrap text-left text-[11px] text-stone-500">
            <tr>
              {head("name", L.colL.name)}
              {head("nick", L.colL.nick)}
              {head("joined", L.colL.joined)}
              {head("last", L.colL.last)}
              {head("courses", L.colL.courses, true)}
              {head("lessons", L.colL.lessons, true)}
              {head("submits", L.colL.submits, true)}
              {head("solves", L.colL.solves, true)}
              <th className="sticky top-0 z-10 bg-stone-50 px-2 py-2.5 font-semibold uppercase tracking-wider">{L.colL.plan}</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-stone-100">
            {rows.length === 0 && (
              <tr>
                <td colSpan={9} className="px-5 py-6 text-center text-stone-400">
                  {L.none}
                </td>
              </tr>
            )}
            {rows.map((r) => {
              const active = f.learner === r.l.i;
              return (
                <tr key={r.l.i} onClick={() => toggle("learner", r.l.i)} className={clsx("cursor-pointer transition", active ? "bg-brand-50" : "hover:bg-stone-50")}>
                  <td className="max-w-[200px] pl-4 pr-2 py-2.5">
                    <div className="truncate font-semibold text-stone-900">{r.l.name}</div>
                    <div className="truncate text-xs text-stone-400">{r.l.email}</div>
                  </td>
                  <td className="max-w-[130px] truncate px-2 py-2.5">
                    <Nickname l={r.l} lang={lang} />
                  </td>
                  <td className="whitespace-nowrap px-2 py-2.5 text-stone-600">{formatDate(r.l.joined_at, lang)}</td>
                  <td className="whitespace-nowrap px-2 py-2.5 text-stone-600" title={r.lastActive ? formatDateTime(r.lastActive, lang) : undefined}>
                    {r.lastActive ? formatDate(r.lastActive, lang) : <span className="text-stone-300">{L.never}</span>}
                  </td>
                  <td className="px-2 py-2.5 text-right tabular-nums text-stone-700">{r.courses.length}</td>
                  <td className="px-2 py-2.5 text-right tabular-nums text-stone-700">{r.lessons}</td>
                  <td className="px-2 py-2.5 text-right tabular-nums text-stone-700">{r.submits}</td>
                  <td className="px-2 py-2.5 text-right font-bold tabular-nums text-brand-700">{r.solves}</td>
                  <td className="whitespace-nowrap px-2 py-2.5">
                    {r.l.premium ? (
                      <span className="inline-flex items-center gap-1 rounded-full bg-amber-50 px-1.5 py-0.5 text-[11px] font-semibold text-amber-700">
                        <Crown className="h-3 w-3" aria-hidden="true" /> Premium
                      </span>
                    ) : (
                      <span className="text-xs text-stone-400">{L.free}</span>
                    )}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </section>
  );
}

// ------------------------------------------------------------------ one learner
function LearnerDetail({
  data,
  c,
  f,
  L,
  lang,
  num,
  courseName,
}: {
  data: AdminAnalytics;
  c: Computed;
  f: Filters;
  L: Dict;
  lang: string;
  num: (v: number) => string;
  courseName: (k: CourseKey) => string;
}) {
  const row = f.learner !== null ? c.learners.find((r) => r.l.i === f.learner) : undefined;
  if (!row) {
    return (
      <aside className="flex items-center justify-center rounded-2xl border border-dashed border-stone-300 bg-white/60 p-6 text-center text-sm text-stone-500">
        <span>
          <MousePointerClick className="mx-auto mb-2 h-6 w-6 text-brand-400" aria-hidden="true" />
          {L.pickLearner}
        </span>
      </aside>
    );
  }
  const l = row.l;
  // Per-course progress of this learner since the start date.
  const ev = data.records.events.filter((e) => e[0] === l.i);
  const perCourse = row.courses.map((k) => {
    const m = data.courses.find((x) => x.course === k);
    const done = ev.filter((e) => e[2] === k && e[3] === (m?.theory ? "l" : "v")).reduce((n, e) => n + e[4], 0);
    const total = (m?.theory ? m?.lessons : m?.problems) ?? 0;
    return { k, done, total };
  });
  const lastPaid = l.paid[l.paid.length - 1];
  const item = (label: string, value: React.ReactNode) => (
    <div className="flex justify-between gap-3 py-1.5">
      <dt className="text-stone-400">{label}</dt>
      <dd className="text-right text-stone-800">{value}</dd>
    </div>
  );
  return (
    <aside className="rounded-2xl border border-brand-200 bg-white p-5 shadow-sm">
      <p className="text-xs font-bold uppercase tracking-wider text-brand-600">{L.detail}</p>
      <h3 className="mt-1 flex items-center gap-1.5 text-xl font-extrabold text-stone-900">
        {l.name} {l.premium && <Crown className="h-4 w-4 text-amber-500" aria-label="Premium" />}
      </h3>
      <div className="mt-2 space-y-1 text-sm">
        <a href={`mailto:${l.email}`} className="flex items-center gap-1.5 text-brand-700 hover:underline">
          <Mail className="h-3.5 w-3.5" aria-hidden="true" /> {l.email}
        </a>
        {l.phone && (
          <a href={`tel:${l.phone}`} className="flex items-center gap-1.5 text-stone-600 hover:underline">
            <Phone className="h-3.5 w-3.5" aria-hidden="true" /> {l.phone}
          </a>
        )}
      </div>
      <dl className="mt-3 divide-y divide-stone-100 border-y border-stone-100 text-sm">
        {item(L.d.nick, <Nickname l={l} lang={lang} />)}
        {item(L.d.joined, formatDateTime(l.joined_at, lang))}
        {item(L.d.lastLogin, l.last_login ? formatDateTime(l.last_login, lang) : "—")}
        {item(L.d.lastActive, l.last_active ? formatDateTime(l.last_active, lang) : L.never)}
        {item(
          L.d.plan,
          l.premium ? (
            <span>
              Premium{lastPaid ? ` · ${L.d.months(lastPaid[2])}` : ""}
              {l.premium_until && <span className="block text-xs text-stone-500">{L.d.until} {formatDate(l.premium_until, lang)}</span>}
            </span>
          ) : (
            L.free
          ),
        )}
        {l.paid.length > 0 && item(L.d.paid, l.paid.map((p) => `${num(p[1])} ₫ (${formatDate(`${p[0]}T00:00:00`, lang)})`).join(", "))}
        {l.occupation && item(L.d.occupation, l.occupation)}
        {l.goal && item(L.d.goal, <span className="italic">“{l.goal}”</span>)}
      </dl>
      <p className="mt-4 text-xs font-semibold uppercase tracking-wider text-stone-500">{L.d.courses}</p>
      {perCourse.length === 0 ? (
        <p className="mt-1 text-sm text-stone-400">{L.d.none}</p>
      ) : (
        <ul className="mt-2 space-y-2">
          {perCourse.map((p) => (
            <li key={p.k}>
              <div className="flex justify-between text-sm">
                <span className="truncate font-medium text-stone-800">{courseName(p.k)}</span>
                <span className="shrink-0 text-xs tabular-nums text-stone-500">{L.d.solvedOf(p.done, p.total)}</span>
              </div>
              <div className="mt-1 h-1.5 overflow-hidden rounded-full" style={{ background: "var(--viz-track)" }}>
                <div className="h-full rounded-full" style={{ width: `${p.total ? Math.min(100, (100 * p.done) / p.total) : 0}%`, background: "var(--viz-1)" }} />
              </div>
            </li>
          ))}
        </ul>
      )}
      <p className="mt-4 text-xs font-semibold uppercase tracking-wider text-stone-500">{L.d.activity}</p>
      <div className="mt-2 grid grid-cols-3 gap-2 text-center">
        {[
          [L.steps.lessons[0], row.lessons],
          [L.steps.quizzes[0], row.quizzes],
          [L.steps.runs[0], row.runs],
          [L.steps.submits[0], row.submits],
          [L.steps.solves[0], row.solves],
          [L.col.accept, row.accepted],
        ].map(([label, v]) => (
          <div key={String(label)} className="rounded-xl bg-stone-50 px-2 py-2">
            <p className="text-lg font-extrabold tabular-nums text-stone-900">{num(Number(v))}</p>
            <p className="text-[11px] leading-tight text-stone-500">{label}</p>
          </div>
        ))}
      </div>
    </aside>
  );
}

// ------------------------------------------------------------------ hardest problems (course filter)
function Hardest({ data, f, L, courseName }: { data: AdminAnalytics; f: Filters; L: Dict; courseName: (k: CourseKey) => string }) {
  const rows = data.hardest.filter((h) => !f.course || h.course === f.course).slice(0, 8);
  return (
    <section className="mt-6 rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
      <h2 className="text-lg font-bold text-stone-900">{L.hardest}</h2>
      <p className="text-sm text-stone-500">{L.hardestHelp}</p>
      {rows.length === 0 && <p className="mt-4 text-sm text-stone-400">{L.none}</p>}
      <ol className="mt-4 grid gap-x-8 gap-y-3 lg:grid-cols-2">
        {rows.map((h) => {
          const rate = pct(h.solved, h.attempted);
          return (
            <li key={h.slug} className="min-w-0">
              <div className="flex items-baseline justify-between gap-3">
                <Link href={`/problems/${h.topic_slug}/${h.slug}`} className="truncate text-sm font-semibold text-stone-900 hover:text-brand-700">
                  {h.title}
                </Link>
                <span className="shrink-0 text-sm font-bold tabular-nums text-stone-900">{rate}%</span>
              </div>
              <div className="mt-1 h-2 overflow-hidden rounded-full" style={{ background: "var(--viz-track)" }}>
                <div className="h-full rounded-full" style={{ width: `${Math.max(rate, 2)}%`, background: "var(--viz-2)" }} />
              </div>
              <p className="mt-0.5 text-xs text-stone-400">
                {courseName(h.course)} · {L.solvedOf(h.solved, h.attempted)} · {L.avgTries(h.avg_attempts)}
              </p>
            </li>
          );
        })}
      </ol>
    </section>
  );
}

