// apps/web/src/app/rankings/page.tsx
// Leaderboard (redesigned 2026-12-03 after a "Ranks" reference layout): title + period switch, the period's top 3 as
// winner cards, then the ranking table (medals for the top 3, the learner's own row pinned when it is outside the
// visible list, "show more"). The points rule lives behind "How does it work?" (owner, 2026-12-03 round 3: no
// separate points card, no "N / M learners scored" line).
// Rules (audit 2026-12-03): reveal penalty, tie-break fewer submits → less time → who scored first, every learner
// a distinct rank, week falls back to All time when empty, avatars coloured by name, staff accounts not ranked.
// UI review 2026-12-07: the top 3 always shows three places; an empty place invites the learner to solve a problem.
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ChevronDown, Info, Star } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { ErrorBox } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { RankingEntry, RankingPeriod, Rankings } from "@/lib/api/models";
import { avatarColor } from "@/lib/avatar";
import { formatClock, formatDate, initials } from "@/lib/format";
import { POINTS, POINTS_AFTER_REVEAL } from "@/lib/points";
import { useI18n, type Key } from "@/lib/i18n";

const TABS: { id: RankingPeriod; label: Key; heading: Key }[] = [
  { id: "week", label: "rank.week", heading: "rank.h.week" },
  { id: "month", label: "rank.month", heading: "rank.h.month" },
  { id: "all", label: "rank.all", heading: "rank.h.all" },
];
const PAGE = 10;
// Gold, silver, bronze (fill, ring)
const MEDAL = [
  { fill: "#f2b92a", soft: "#fdf3d8", label: "rank.place1" },
  { fill: "#a8adb5", soft: "#eef0f2", label: "rank.place2" },
  { fill: "#c98a53", soft: "#f8ebdf", label: "rank.place3" },
] as const;

function Avatar({ entry, size = 34 }: { entry: RankingEntry; size?: number }) {
  return (
    <span
      className="grid shrink-0 place-items-center rounded-full font-bold text-white"
      style={{ background: avatarColor(entry.name), width: size, height: size, fontSize: size * 0.36 }}
      aria-hidden="true"
    >
      {initials(entry.name, entry.name)}
    </span>
  );
}

function MedalIcon({ place, size = 22 }: { place: number; size?: number }) {
  const m = MEDAL[place];
  return (
    <span className="grid shrink-0 place-items-center rounded-full text-white shadow-sm" style={{ background: m.fill, width: size, height: size }} aria-hidden="true">
      <Star className="fill-white" style={{ width: size * 0.5, height: size * 0.5 }} />
    </span>
  );
}

export default function RankingsPage() {
  const { t, lang } = useI18n();
  const [period, setPeriod] = useState<RankingPeriod>("week");
  const [fellBack, setFellBack] = useState(false); // week was empty -> showing All time
  const [data, setData] = useState<Rankings | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [shown, setShown] = useState(PAGE);
  const [rulesOpen, setRulesOpen] = useState(false);

  useEffect(() => {
    setData(null);
    setError(null);
    setShown(PAGE);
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

  const entries = data?.entries ?? [];
  const visible = entries.slice(0, shown);
  const me = data?.me ?? entries.find((e) => e.is_me) ?? null;
  const pinMe = me && !visible.some((e) => e.is_me);
  const heading = TABS.find((x) => x.id === period)!.heading;


  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        {/* Title + period switch */}
        <div className="flex flex-wrap items-center justify-between gap-4">
          <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("rank.title")}</h1>
          <div className="inline-flex rounded-xl border border-stone-200 bg-white p-1 shadow-sm" role="tablist">
            {TABS.map((tab) => (
              <button
                key={tab.id}
                role="tab"
                aria-selected={period === tab.id}
                onClick={() => {
                  setFellBack(true); // a deliberate choice: never auto-switch again
                  setPeriod(tab.id);
                }}
                className={clsx(
                  "rounded-lg px-4 py-1.5 text-sm font-semibold transition",
                  period === tab.id ? "bg-brand-gradient text-white shadow-sm" : "text-stone-500 hover:text-stone-800",
                )}
              >
                {t(tab.label)}
              </button>
            ))}
          </div>
        </div>

        {/* Sub heading + how it works */}
        <div className="mt-6 flex flex-wrap items-center justify-between gap-3">
          <div className="flex items-baseline gap-3">
            <h2 className="text-lg font-bold text-stone-800">{t(heading)}</h2>
            <button onClick={() => setRulesOpen((o) => !o)} aria-expanded={rulesOpen} className="flex items-center gap-1 text-sm font-semibold text-brand-700 hover:underline">
              <Info className="h-3.5 w-3.5" /> {t("rank.how")}
            </button>
          </div>
        </div>
        {rulesOpen && (
          <div className="mt-3 rounded-xl border border-stone-200 bg-white px-5 py-4 text-sm leading-relaxed text-stone-600 shadow-sm">
            <p>
              {t("rank.rule")} <b className="text-emerald-600">{t("diff.easy")} +{POINTS.easy}</b> ·{" "}
              <b className="text-amber-600">{t("diff.medium")} +{POINTS.medium}</b> · <b className="text-rose-600">{t("diff.hard")} +{POINTS.hard}</b>
            </p>
            <p className="mt-1">{t("rank.revealRule", { easy: POINTS_AFTER_REVEAL.easy, medium: POINTS_AFTER_REVEAL.medium, hard: POINTS_AFTER_REVEAL.hard })}</p>
            <p className="mt-1">{t("rank.tieRule")}</p>
            <p className="mt-1 text-stone-400">{t("rank.staffNote")}</p>
          </div>
        )}
        {fellBack && period === "all" && data && (
          <p className="mt-3 rounded-xl bg-brand-50 px-4 py-2 text-sm text-brand-800">{t("rank.weekEmpty")}</p>
        )}

        {error && (
          <div className="mt-6">
            <ErrorBox message={error} />
          </div>
        )}
        {!data && !error && (
          <div className="mt-6 space-y-2" aria-busy="true">
            {[0, 1, 2, 3, 4].map((i) => (
              <div key={i} className="h-12 animate-pulse rounded-xl bg-stone-100" />
            ))}
          </div>
        )}
        {data && entries.length === 0 && <p className="mt-6 text-center text-sm text-stone-500">{t("rank.empty")}</p>}

        {/* Winners: the period's top 3, always three places (empty ones invite to solve a problem) */}
        {data && (
          <section className="mt-5">
            <h2 className="text-lg font-bold text-stone-800">{t("rank.winners")}</h2>
            <div className="mt-3 grid gap-4 sm:grid-cols-3">
              {[0, 1, 2].map((i) => entries[i] ?? i).map((e, i) =>
                typeof e === "number" ? (
                  <div key={`empty-${i}`} className="flex items-center gap-4 rounded-2xl border border-dashed border-stone-300 bg-white/60 p-5">
                    <span className="grid h-[52px] w-[52px] shrink-0 place-items-center rounded-full border-2 border-dashed border-stone-300 text-lg font-extrabold text-stone-300">
                      {i + 1}
                    </span>
                    <div className="min-w-0 flex-1">
                      <p className="font-bold text-stone-500">{t("rank.podium.empty")}</p>
                      <Link href="/courses" className="mt-2 inline-block text-sm font-bold text-brand-700 hover:underline">
                        {t("rank.podium.cta")} →
                      </Link>
                    </div>
                    <span className="opacity-30">
                      <MedalIcon place={i} size={36} />
                    </span>
                  </div>
                ) : (
                <div key={e.name + e.rank} className="flex items-center gap-4 rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
                  <Avatar entry={e} size={52} />
                  <div className="min-w-0 flex-1">
                    <p className="truncate font-bold text-brand-800">
                      {e.name} {e.is_me && <span className="text-xs font-semibold text-stone-500">({t("rank.you")})</span>}
                    </p>
                    {e.last_solved_at && <p className="text-xs text-stone-400">{formatDate(e.last_solved_at, lang)}</p>}
                    <p className="mt-2 text-lg font-extrabold text-emerald-700">
                      {e.points} {t("rank.pts")}
                    </p>
                    <p className="text-xs text-stone-500">{t(MEDAL[i].label)}</p>
                  </div>
                  <MedalIcon place={i} size={36} />
                </div>
                ),
              )}
            </div>
          </section>
        )}
        {/* Ranking table */}
        {entries.length > 0 && (
          <section className="mt-6 overflow-hidden rounded-2xl border border-stone-200 bg-white shadow-sm">
            <div className={clsx(GRID, "bg-stone-100 px-5 py-3 text-[11px] font-bold uppercase tracking-wider text-stone-500")}>
              <span>{t("rank.position")}</span>
              <span>{t("rank.learner")}</span>
              <span className="text-right">{t("rank.solved")}</span>
              <span className="hidden text-right sm:block">{t("rank.submits")}</span>
              <span className="hidden text-right md:block">{t("rank.time")}</span>
              <span className="text-right">{t("rank.points")}</span>
            </div>
            <ol>
              {visible.map((e, i) => (
                <Row key={`${e.rank}-${e.name}`} entry={e} zebra={i % 2 === 1} lang={lang} />
              ))}
              {pinMe && me && (
                <>
                  <li className="border-t border-dashed border-stone-200 py-1 text-center text-xs text-stone-300" aria-hidden="true">
                    •••
                  </li>
                  <Row entry={me} pinned lang={lang} />
                </>
              )}
            </ol>
            {entries.length > shown && (
              <button onClick={() => setShown((n) => n + PAGE)} className="flex w-full items-center justify-center gap-1 border-t border-stone-100 py-3 text-sm font-semibold text-brand-700 hover:bg-brand-50">
                {t("rank.more")} <ChevronDown className="h-4 w-4" />
              </button>
            )}
          </section>
        )}

      </main>
      <AppFooter />
    </>
  );
}

const GRID = "grid grid-cols-[56px_minmax(0,1fr)_56px_64px] sm:grid-cols-[72px_minmax(0,1fr)_72px_72px_72px] md:grid-cols-[80px_minmax(0,1fr)_80px_80px_100px_88px]";

function Row({ entry, zebra = false, pinned = false, lang }: { entry: RankingEntry; zebra?: boolean; pinned?: boolean; lang: string }) {
  const { t } = useI18n();
  const place = entry.rank <= 3 ? entry.rank - 1 : -1;
  return (
    <li
      className={clsx(
        GRID,
        "items-center px-5 py-3 text-sm",
        zebra && "bg-stone-50/70",
        entry.is_me && "bg-brand-50/80",
        pinned && "relative shadow-[0_-6px_16px_-10px_rgba(0,0,0,0.25)]",
      )}
      aria-current={entry.is_me ? "true" : undefined}
    >
      <span className="flex items-center gap-2 font-semibold text-stone-700">
        {entry.rank}.{place >= 0 && <MedalIcon place={place} size={20} />}
      </span>
      <span className="flex min-w-0 items-center gap-3">
        <Avatar entry={entry} />
        <span className="min-w-0">
          <span className="block truncate font-semibold text-brand-800">
            {entry.name}
            {entry.is_me && <span className="ml-1.5 rounded-full bg-brand-gradient px-1.5 py-0.5 text-[10px] font-bold text-white">{t("rank.you")}</span>}
          </span>
          <span className="block text-xs text-stone-400">
            {entry.last_solved_at ? formatDate(entry.last_solved_at, lang) : t("rank.solvedCount", { n: entry.solved })}
          </span>
        </span>
      </span>
      <span className="text-right text-stone-600">{entry.solved}</span>
      <span className="hidden text-right tabular-nums text-stone-500 sm:block">{entry.submits}</span>
      <span className="hidden text-right tabular-nums text-stone-500 md:block" title={entry.total_ms === null ? t("rank.noTime") : undefined}>
        {entry.total_ms === null ? t("rank.noTimeShort") : formatClock(Math.floor(entry.total_ms / 1000))}
      </span>
      <span className="text-right font-bold text-emerald-700" title={entry.revealed > 0 ? t("rank.revealedHint", { n: entry.revealed }) : undefined}>
        {entry.points} <span className="text-xs font-semibold text-emerald-600/80">{t("rank.pts")}</span>
        {entry.revealed > 0 && <span className="ml-0.5 align-super text-[10px] font-semibold text-amber-600">*</span>}
      </span>
    </li>
  );
}
