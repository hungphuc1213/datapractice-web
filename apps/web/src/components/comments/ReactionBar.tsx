// apps/web/src/components/comments/ReactionBar.tsx
"use client";

import { useEffect, useRef, useState } from "react";
import { SmilePlus, ThumbsUp } from "lucide-react";
import clsx from "clsx";
import type { ReactionKind, Reactions } from "@/lib/api/models";
import { useI18n, type Key } from "@/lib/i18n";
import { REACTIONS } from "./catalog";

/** The same reactions with the viewer's choice changed, shown while the server answers. */
function withMine(r: Reactions, kind: ReactionKind | null): Reactions {
  const counts = { ...r.counts };
  if (r.mine) counts[r.mine] = (counts[r.mine] ?? 1) - 1;
  if (kind) counts[kind] = (counts[kind] ?? 0) + 1;
  return { ...r, counts, mine: kind, total: r.total + (kind ? 1 : 0) - (r.mine ? 1 : 0) };
}

/** "👍❤️ 5": the most used reactions and the number of people, with their names as a tooltip. */
export function ReactionSummary({ reactions }: { reactions: Reactions }) {
  const { t } = useI18n();
  if (reactions.total < 1) return null;
  const top = REACTIONS.filter((r) => (reactions.counts[r.kind] ?? 0) > 0)
    .sort((a, b) => (reactions.counts[b.kind] ?? 0) - (reactions.counts[a.kind] ?? 0))
    .slice(0, 3);
  const more = reactions.total - reactions.names.length;
  const names = reactions.names.join(", ") + (reactions.names.length && more > 0 ? ` +${more}` : "");
  return (
    <span
      title={names}
      aria-label={t("cmt.reactedCount", { n: reactions.total })}
      className="inline-flex items-center gap-1 rounded-full border border-stone-200 bg-white px-2 py-0.5 text-xs text-stone-500"
    >
      <span aria-hidden="true">{top.map((r) => r.emoji).join("")}</span>
      {reactions.total}
    </span>
  );
}

export function ReactionBar({
  reactions,
  onReact,
  signedIn,
  onSignIn,
  children,
}: {
  reactions: Reactions;
  onReact: (kind: ReactionKind | null) => Promise<Reactions>;
  signedIn: boolean;
  onSignIn: () => void;
  children?: React.ReactNode; // more actions on the same line (Reply)
}) {
  const { t } = useI18n();
  const [shown, setShown] = useState(reactions);
  const [open, setOpen] = useState(false);
  const [failed, setFailed] = useState(false);
  const root = useRef<HTMLDivElement>(null);
  const timer = useRef<ReturnType<typeof setTimeout>>();
  const latest = useRef(0);
  const hovered = useRef(false);

  useEffect(() => setShown(reactions), [reactions]);
  useEffect(() => () => clearTimeout(timer.current), []);
  useEffect(() => {
    if (!open) return;
    const away = (e: PointerEvent) => !root.current?.contains(e.target as Node) && setOpen(false);
    const esc = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    document.addEventListener("pointerdown", away);
    document.addEventListener("keydown", esc);
    return () => {
      document.removeEventListener("pointerdown", away);
      document.removeEventListener("keydown", esc);
    };
  }, [open]);

  // Mouse only: hovering opens the palette after a moment, as on Facebook. Touch and keyboard use the smiley button.
  const hover = (over: boolean) => (e: React.PointerEvent) => {
    if (e.pointerType !== "mouse") return;
    hovered.current = over;
    clearTimeout(timer.current);
    timer.current = setTimeout(() => setOpen(over), over ? 350 : 300);
  };

  async function choose(kind: ReactionKind | null) {
    clearTimeout(timer.current);
    setOpen(false);
    if (!signedIn) return onSignIn();
    const before = shown;
    const turn = ++latest.current;
    setFailed(false);
    setShown(withMine(before, kind));
    try {
      const saved = await onReact(kind);
      if (turn === latest.current) setShown(saved);
    } catch {
      if (turn !== latest.current) return;
      setShown(before);
      setFailed(true);
    }
  }

  const mine = REACTIONS.find((r) => r.kind === shown.mine);
  return (
    <div className="flex flex-wrap items-center gap-x-1 gap-y-1 text-xs">
      <div ref={root} className="relative flex items-center" onPointerEnter={hover(true)} onPointerLeave={hover(false)}>
        <button
          type="button"
          onClick={() => choose(mine ? null : "like")}
          aria-pressed={!!mine}
          className={clsx("inline-flex items-center gap-1.5 rounded-lg px-2 py-1.5 font-semibold hover:bg-stone-100", mine ? mine.color : "text-stone-500")}
        >
          {mine ? <span aria-hidden="true">{mine.emoji}</span> : <ThumbsUp className="h-3.5 w-3.5" />}
          {t(`cmt.r.${mine?.kind ?? "like"}` as Key)}
        </button>
        <button
          type="button"
          onClick={() => setOpen((o) => hovered.current || !o)} // hovering already opened it: a click must not close it
          aria-expanded={open}
          aria-label={t("cmt.chooseReaction")}
          title={t("cmt.chooseReaction")}
          className="rounded-lg p-1.5 text-stone-400 hover:bg-stone-100 hover:text-stone-700"
        >
          <SmilePlus className="h-4 w-4" />
        </button>
        {open && (
          <div className="absolute bottom-full left-0 z-30 pb-1.5">
            <div role="group" aria-label={t("cmt.chooseReaction")} className="flex gap-0.5 rounded-full border border-stone-200 bg-white px-1.5 py-1 shadow-lg">
              {REACTIONS.map((r) => (
                <button
                  key={r.kind}
                  type="button"
                  onClick={() => choose(shown.mine === r.kind ? null : r.kind)}
                  aria-pressed={shown.mine === r.kind}
                  aria-label={t(`cmt.r.${r.kind}` as Key)}
                  title={t(`cmt.r.${r.kind}` as Key)}
                  className={clsx("grid h-8 w-8 place-items-center rounded-full text-[22px] sm:h-9 sm:w-9 sm:text-2xl leading-none transition hover:-translate-y-1 hover:scale-125", shown.mine === r.kind && "bg-brand-100")}
                >
                  {r.emoji}
                </button>
              ))}
            </div>
          </div>
        )}
      </div>
      {children}
      <span className="ml-auto flex items-center gap-2">
        {failed && <span role="alert" className="text-rose-600">{t("cmt.reactError")}</span>}
        <ReactionSummary reactions={shown} />
      </span>
    </div>
  );
}
