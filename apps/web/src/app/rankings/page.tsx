// apps/web/src/app/rankings/page.tsx
// Leaderboard: points for solved problems (easy/medium/hard), this week / this month / all time.
// Audit 2026-12-03: the rules show the reveal penalty, ties are broken by fewer submits / less time / who scored
// first (every learner has a distinct rank), the week tab falls back to All time when nobody scored yet,
// avatars are coloured by name, dates follow the UI language, staff accounts are not ranked (said on the page).
"use client";

import { useEffect, useState } from "react";
import { Crown, Medal, Users } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { ErrorBox } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { RankingEntry, RankingPeriod, Rankings } from "@/lib/api/models";
import { avatarColor } from "@/lib/avatar";
import { formatClock, formatDate, initials } from "@/lib/format";
import { POINTS_AFTER_REVEAL } from "@/lib/points";
import { useI18n, type Key } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";

const TABS: { id: RankingPeriod; label: Key }[] = [
  { id: "week", label: "rank.week" },
  { id: "month", label: "rank.month" },
  { id: "all", label: "rank.all" },
];

const PODIUM = ["from-amber-300 to-amber-500", "from-stone-300 to-stone-400", "from-orange-300 to-orange-500"];

function Avatar({ entry, size = "h-9 w-9 text-xs" }: { entry: RankingEntry; size?: string }) {
  return (
    <span
      className={clsx(
        "grid shrink-0 place-items-center rounded-full font-bold text-white",
        size,
        entry.is_me && "ring-2 ring-brand-300 ring-offset-1",
      )}
      style={{ background: avatarColor(entry.name) }}
      aria-hidden="true"
    >
      {initials(entry.name, entry.name)}
    </span>
  );
}

export default function RankingsPage() {
  const { t, lang } = useI18n();
  const { user, ready } = useAuth();
  const [period, setPeriod] = useState<RankingPeriod>("week");
  const [fellBack, setFellBack] = useState(false); // week was empty -> showing All time
  const [data, setData] = useState<Rankings | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setData(null);
    setError(null);
    const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || "UTC";
    api
      .rankings(period, tz)
      .then((r) => {
        // First visit: an empty week is not a useful default, show All time instead (once, with a note).
        if (period === "week" && !fellBack && r.entries.length === 0) {
          setFellBack(true);
          setPeriod("all");
          return;
        }
        setData(r);
      })
      .catch((e: Error) => setError(e.message));
  }, [period]); // eslint-disable-line react-hooks/exhaustive-deps

  const top3 = data?.entries.slice(0, 3) ?? [];
  const meOutside = data?.me && !data.entries.some((e) => e.is_me);

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="mb-1 text-xs font-semibold uppercase tracking-[0.2em] text-brand-600">{t("rank.eyebrow")}</p>
            <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("rank.title")}</h1>
            <p className="mt-2 text-sm text-stone-500">
              {t("rank.rule")}{" "}
              <b className="text-emerald-600">{t("diff.easy")} +10</b> · <b className="text-amber-600">{t("diff.medium")} +20</b> ·{" "}
              <b className="text-rose-600">{t("diff.hard")} +30</b>
            </p>
            <p className="mt-1 text-xs text-stone-500">
              {t("rank.revealRule", { easy: POINTS_AFTER_REVEAL.easy, medium: POINTS_AFTER_REVEAL.medium, hard: POINTS_AFTER_REVEAL.hard })}
            </p>
            <p className="mt-1 text-xs text-stone-500">{t("rank.tieRule")}</p>
            <p className="mt-1 text-xs text-stone-400">{t("rank.staffNote")}</p>
          </div>
          <div className="flex items-center gap-2 rounded-2xl border border-stone-200 bg-white px-4 py-2.5 shadow-sm">
            <Users className="h-5 w-5 text-brand-600" />
            <div className="leading-tight">
              <div className="text-lg font-extrabold text-stone-900">
                {data ? data.total_learners : <span className="inline-block h-5 w-8 animate-pulse rounded bg-stone-200 align-middle" />}
              </div>
              <div className="text-[11px] text-stone-500">{t("rank.learners")}</div>
            </div>
          </div>
        </div>

        <div className="mt-6 flex items-center justify-between gap-3">
          <div className="inline-flex rounded-xl bg-stone-100 p-1">
            {TABS.map((tab) => (
              <button
                key={tab.id}
                onClick={() => {
                  setFellBack(true); // a deliberate choice: never auto-switch again
                  setPeriod(tab.id);
                }}
                className={clsx(
                  "rounded-lg px-4 py-1.5 text-sm font-medium transition",
                  period === tab.id ? "bg-white text-brand-700 shadow-sm" : "text-stone-500 hover:text-stone-800",
                )}
              >
                {t(tab.label)}
              </button>
            ))}
          </div>
          {data && (
            <span className="text-xs text-stone-500">
              {data.ranked_learners} {t("rank.scored", { total: data.total_learners })}
              {data.since ? ` ${t("rank.since")} ${formatDate(data.since, lang)}` : ""}
            </span>
          )}
        </div>

        {fellBack && period === "all" && data && (
          <p className="mt-4 rounded-xl bg-brand-50 px-4 py-2 text-sm text-brand-800">{t("rank.weekEmpty")}</p>
        )}
        {error && <div className="mt-6"><ErrorBox message={error} /></div>}
        {!data && !error && (
          <div className="mt-8 space-y-2" aria-busy="true">
            {[0, 1, 2, 3, 4].map((i) => (
              <div key={i} className="h-12 animate-pulse rounded-xl bg-stone-100" />
            ))}
          </div>
        )}

        {data && data.entries.length === 0 && (
          <div className="mt-8 rounded-2xl border border-dashed border-stone-300 bg-white p-10 text-center text-sm text-stone-500">
            {t("rank.empty")}
          </div>
        )}

        {top3.length > 0 && (
          <div className="mt-8 grid grid-cols-3 items-end gap-4">
            {[1, 0, 2].map((i) => {
              const e = top3[i];
              if (!e) return <div key={i} />;
              return (
                <div
                  key={i}
                  className={clsx(
                    "flex flex-col items-center rounded-2xl border bg-white p-4 text-center shadow-sm",
                    e.is_me ? "border-brand-300 ring-2 ring-brand-200" : "border-stone-200",
                    i === 0 ? "pb-7 pt-6" : "",
                  )}
                >
                  <span className={clsx("mb-2 grid h-8 w-8 place-items-center rounded-full bg-gradient-to-br text-white", PODIUM[i])}>
                    {i === 0 ? <Crown className="h-4 w-4" /> : <Medal className="h-4 w-4" />}
                  </span>
                  <Avatar entry={e} size={i === 0 ? "h-14 w-14 text-base" : "h-11 w-11 text-sm"} />
                  <div className="mt-2 max-w-full truncate font-semibold text-stone-900">{e.name}</div>
                  <div className="text-xl font-extrabold text-brand-700">{e.points}</div>
                  <div className="text-[11px] text-stone-500">{e.solved} {t("rank.solved").toLowerCase()}</div>
                </div>
              );
            })}
          </div>
        )}

        {data && data.entries.length > 0 && (
          <div className="mt-6 overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
            <div className={clsx(GRID, "border-b border-stone-100 bg-stone-50 px-4 py-2.5 text-xs font-semibold uppercase tracking-wider text-stone-500")}>
              <span>{t("rank.rank")}</span>
              <span>{t("rank.learner")}</span>
              <span className="text-right">{t("rank.solved")}</span>
              <span className="hidden text-right sm:block">{t("rank.submits")}</span>
              <span className="hidden text-right sm:block">{t("rank.time")}</span>
              <span className="text-right">{t("rank.points")}</span>
            </div>
            <ul className="divide-y divide-stone-100">
              {data.entries.map((e, i) => (
                <Row key={i} entry={e} />
              ))}
              {meOutside && data.me && (
                <>
                  <li className="px-4 py-1 text-center text-xs text-stone-400">…</li>
                  <Row entry={data.me} />
                </>
              )}
            </ul>
          </div>
        )}

        {data && ready && !data.me && data.entries.length > 0 && (
          <p className="mt-4 text-center text-sm text-stone-500">{t(user ? "rank.noPoints" : "rank.guest")}</p>
        )}
      </main>
    </>
  );
}

const GRID = "grid grid-cols-[44px_minmax(0,1fr)_56px_64px] sm:grid-cols-[56px_minmax(0,1fr)_72px_72px_96px_72px]";

function Row({ entry }: { entry: RankingEntry }) {
  const { t } = useI18n();
  return (
    <li
      className={clsx(
        GRID,
        "items-center px-4 py-3 text-sm",
        entry.is_me && "bg-brand-50/60",
      )}
    >
      <span className={clsx("font-bold", entry.rank <= 3 ? "text-brand-700" : "text-stone-500")}>#{entry.rank}</span>
      <span className="flex min-w-0 items-center gap-3">
        <Avatar entry={entry} />
        <span className="truncate font-medium text-stone-800">
          {entry.name}
          {entry.is_me && <span className="ml-2 rounded bg-brand-100 px-1.5 py-0.5 text-[10px] font-semibold text-brand-700">{t("rank.you")}</span>}
        </span>
      </span>
      <span className="text-right text-stone-600">{entry.solved}</span>
      <span className="hidden text-right tabular-nums text-stone-500 sm:block">{entry.submits}</span>
      <span className="hidden text-right tabular-nums text-stone-500 sm:block" title={entry.total_ms === null ? t("rank.noTime") : undefined}>
        {entry.total_ms === null ? t("rank.noTimeShort") : formatClock(Math.floor(entry.total_ms / 1000))}
      </span>
      <span className="text-right font-bold text-stone-900" title={entry.revealed > 0 ? t("rank.revealedHint", { n: entry.revealed }) : undefined}>
        {entry.points}
        {entry.revealed > 0 && <span className="ml-0.5 align-super text-[10px] font-semibold text-amber-600">*</span>}
      </span>
    </li>
  );
}
