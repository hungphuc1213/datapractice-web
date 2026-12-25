// apps/web/src/components/admin/CourseMembers.tsx
// Admin analytics: who is behind a number of the course table (owner request 2026-12-25). Lists the learners of
// one course by group (enrolled / started / with a result / completed) with nickname, contact and progress.
"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { createPortal } from "react-dom";
import { Crown, Search, X } from "lucide-react";
import clsx from "clsx";
import { inGroup, type CourseRow, type MemberGroup } from "@/lib/adminAnalytics";
import type { AnalyticsRecordLearner, CourseKey } from "@/lib/api/models";
import { formatDate } from "@/lib/format";

export interface OpenList {
  course: CourseKey;
  group: MemberGroup;
}

const VI = {
  groups: { enrolled: "Ghi danh", started: "Bắt đầu học", solvers: "Có kết quả", completed: "Hoàn thành" } as Record<MemberGroup, string>,
  notes: {
    enrolled: "Đã bấm Ghi danh khóa này.",
    started: "Đã chạy thử, nộp bài, học lý thuyết hoặc làm quiz.",
    solvers: "Đã giải đúng ít nhất 1 bài tập.",
    completed: "Đã giải đúng hết bài tập của khóa.",
  } as Record<MemberGroup, string>,
  theoryNotes: { solvers: "Đã học ít nhất 1 bài lý thuyết.", completed: "Đã học hết lý thuyết của khóa." },
  name: "Học viên",
  nick: "Biệt danh",
  solved: "Bài giải được",
  learned: "Bài đã học",
  quizzes: "Quiz",
  submits: "Lượt nộp",
  last: "Hoạt động cuối",
  search: "Tìm tên, biệt danh, email…",
  empty: "Không có học viên nào.",
  noNick: "Chưa đặt biệt danh. Web đang hiện tên rút gọn này.",
  close: "Đóng",
  hint: "Bấm một học viên để xem chi tiết.",
};
const EN: typeof VI = {
  groups: { enrolled: "Enrolled", started: "Started", solvers: "With a result", completed: "Completed" },
  notes: {
    enrolled: "Enrolled in this course.",
    started: "Ran or submitted code, learned a lesson or took a quiz.",
    solvers: "Solved at least 1 problem.",
    completed: "Solved every problem of the course.",
  },
  theoryNotes: { solvers: "Learned at least 1 lesson.", completed: "Learned every lesson of the course." },
  name: "Learner",
  nick: "Nickname",
  solved: "Problems solved",
  learned: "Lessons learned",
  quizzes: "Quizzes",
  submits: "Submissions",
  last: "Last activity",
  search: "Search name, nickname, email…",
  empty: "No learners.",
  noNick: "No nickname set. The site shows this short name.",
  close: "Close",
  hint: "Click a learner to see the details.",
};

/** The nickname a learner chose; otherwise, in grey, the short name the site shows instead. */
export function Nickname({ l, lang }: { l: AnalyticsRecordLearner; lang: string }) {
  if (l.nickname) return <span className="font-semibold text-brand-700">{l.nickname}</span>;
  return (
    <span className="text-stone-400" title={(lang === "vi" ? VI : EN).noNick}>
      {l.public_name}
    </span>
  );
}

export function MembersDialog({
  row,
  group,
  title,
  range,
  lang,
  onGroup,
  onClose,
  onPick,
}: {
  row: CourseRow;
  group: MemberGroup;
  title: string;
  range: [string, string];
  lang: string;
  onGroup: (g: MemberGroup) => void;
  onClose: () => void;
  onPick: (learner: number) => void;
}) {
  const L = lang === "vi" ? VI : EN;
  const [q, setQ] = useState("");
  const closeRef = useRef<HTMLButtonElement>(null);

  const close = useRef(onClose);
  close.current = onClose;
  useEffect(() => {
    const before = document.activeElement as HTMLElement | null;
    const overflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    closeRef.current?.focus();
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && close.current();
    window.addEventListener("keydown", onKey);
    return () => {
      window.removeEventListener("keydown", onKey);
      document.body.style.overflow = overflow;
      before?.focus({ preventScroll: true });
    };
  }, []);

  const rows = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return row.members
      .filter(inGroup[group])
      .filter((m) => !needle || [m.l.name, m.l.public_name, m.l.email].some((v) => v.toLowerCase().includes(needle)));
  }, [row, group, q]);
  const note = (row.theory && (group === "solvers" || group === "completed") ? L.theoryNotes[group] : L.notes[group]) ?? "";
  const day = (d: string) => formatDate(`${d}T00:00:00`, lang);
  const th = "sticky top-0 z-10 bg-stone-50 px-3 py-2.5 font-semibold";

  return createPortal(
    <div className="fixed inset-0 z-50 grid place-items-center bg-stone-900/50 p-3 sm:p-6" onMouseDown={(e) => e.target === e.currentTarget && onClose()}>
      <div role="dialog" aria-modal="true" aria-labelledby="members-title" className="flex max-h-full w-full max-w-4xl flex-col overflow-hidden rounded-2xl bg-white shadow-2xl">
        <div className="flex items-start gap-3 px-5 pt-5">
          <div className="min-w-0">
            <h2 id="members-title" className="text-xl font-extrabold text-stone-900">
              {title}
            </h2>
            <p className="mt-0.5 text-sm text-stone-500">
              {note} {day(range[0])}
              {range[0] !== range[1] && ` → ${day(range[1])}`}
            </p>
          </div>
          <button ref={closeRef} onClick={onClose} aria-label={L.close} className="ml-auto rounded-lg p-1.5 text-stone-500 hover:bg-stone-100 hover:text-stone-900">
            <X className="h-5 w-5" aria-hidden="true" />
          </button>
        </div>
        <div className="flex flex-wrap items-center gap-2 px-5 py-4">
          {(Object.keys(L.groups) as MemberGroup[]).map((g) => (
            <button
              key={g}
              onClick={() => onGroup(g)}
              aria-pressed={g === group}
              className={clsx(
                "rounded-full px-3 py-1.5 text-sm font-semibold transition",
                g === group ? "bg-brand-gradient text-white" : "bg-stone-100 text-stone-600 hover:text-stone-900",
              )}
            >
              {L.groups[g]} <span className="tabular-nums">{row[g]}</span>
            </button>
          ))}
          <label className="flex w-full items-center gap-2 rounded-xl border border-stone-200 px-3 py-2 text-sm sm:ml-auto sm:w-60">
            <Search className="h-4 w-4 text-stone-400" aria-hidden="true" />
            <input value={q} onChange={(e) => setQ(e.target.value)} placeholder={L.search} aria-label={L.search} className="w-full bg-transparent outline-none" />
          </label>
        </div>
        <div className="scroll-thin min-h-0 flex-1 overflow-auto border-t border-stone-100">
          <table className="w-full min-w-[720px] text-sm">
            <thead className="whitespace-nowrap text-left text-[11px] uppercase tracking-wider text-stone-500">
              <tr>
                <th className={clsx(th, "pl-5")}>{L.name}</th>
                <th className={th}>{L.nick}</th>
                <th className={th}>{row.theory ? L.learned : L.solved}</th>
                <th className={clsx(th, "text-right")}>{L.quizzes}</th>
                {!row.theory && <th className={clsx(th, "text-right")}>{L.submits}</th>}
                <th className={clsx(th, "pr-5 text-right")}>{L.last}</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-stone-100">
              {rows.length === 0 && (
                <tr>
                  <td colSpan={6} className="px-5 py-8 text-center text-stone-400">
                    {L.empty}
                  </td>
                </tr>
              )}
              {rows.map((m) => (
                <tr key={m.l.i} onClick={() => onPick(m.l.i)} className="cursor-pointer transition hover:bg-stone-50">
                  <td className="max-w-[240px] py-2.5 pl-5 pr-3">
                    <button className="flex max-w-full items-center gap-1.5 text-left font-semibold text-stone-900 hover:text-brand-700">
                      <span className="truncate">{m.l.name}</span>
                      {m.l.premium && <Crown className="h-3.5 w-3.5 shrink-0 text-amber-500" aria-label="Premium" />}
                    </button>
                    <div className="truncate text-xs text-stone-400">{m.l.email}</div>
                  </td>
                  <td className="max-w-[170px] truncate px-3 py-2.5">
                    <Nickname l={m.l} lang={lang} />
                  </td>
                  <td className="px-3 py-2.5">
                    <div className="flex items-center gap-2">
                      <div className="h-1.5 w-20 overflow-hidden rounded-full" style={{ background: "var(--viz-track)" }}>
                        <div className="h-full rounded-full" style={{ width: `${m.total ? Math.min(100, (100 * m.done) / m.total) : 0}%`, background: "var(--viz-1)" }} />
                      </div>
                      <span className="text-xs tabular-nums text-stone-700">
                        {m.done}/{m.total}
                      </span>
                    </div>
                  </td>
                  <td className="px-3 py-2.5 text-right tabular-nums text-stone-700">{m.quizzes}</td>
                  {!row.theory && <td className="px-3 py-2.5 text-right tabular-nums text-stone-700">{m.submits}</td>}
                  <td className="whitespace-nowrap py-2.5 pl-3 pr-5 text-right text-stone-600">{m.last ? day(m.last) : "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="border-t border-stone-100 px-5 py-3 text-xs text-stone-400">{L.hint}</p>
      </div>
    </div>,
    document.body,
  );
}
