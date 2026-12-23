// apps/web/src/components/comments/RichInput.tsx
// Text box with an emoji / sticker / GIF panel, used for posts, comments and replies.
"use client";

import { useEffect, useRef, useState } from "react";
import { ImagePlay, Smile, Sticker, X } from "lucide-react";
import clsx from "clsx";
import { useI18n, type Key } from "@/lib/i18n";
import { EMOJI, findMedia, fold, MEDIA, mediaSrc, type MediaKind } from "./catalog";

type Panel = "emoji" | MediaKind;
const PANELS: { id: Panel; icon: typeof Smile }[] = [
  { id: "emoji", icon: Smile },
  { id: "sticker", icon: Sticker },
  { id: "gif", icon: ImagePlay },
];

/** A sticker or GIF under a post or comment. */
export function AttachmentView({ attachment, size = 140 }: { attachment: string | null | undefined; size?: number }) {
  const { lang } = useI18n();
  const found = findMedia(attachment);
  if (!found) return null;
  // eslint-disable-next-line @next/next/no-img-element -- small SVG from /public
  return <img src={found.src} alt={lang === "vi" ? found.item.vi : found.item.en} width={size} height={size} loading="lazy" />;
}

export function RichInput({
  value,
  onChange,
  attachment,
  onAttachment,
  placeholder,
  maxLength,
  rows = 3,
  autoFocus = false,
  onSubmit,
  children,
}: {
  value: string;
  onChange: (value: string) => void;
  attachment: string | null;
  onAttachment: (attachment: string | null) => void;
  placeholder: string;
  maxLength: number;
  rows?: number;
  autoFocus?: boolean;
  onSubmit?: () => void; // Ctrl/Cmd + Enter
  children: React.ReactNode; // buttons on the right of the toolbar
}) {
  const { t, lang } = useI18n();
  const box = useRef<HTMLTextAreaElement>(null);
  const [panel, setPanel] = useState<Panel | null>(null);
  const [query, setQuery] = useState("");

  useEffect(() => {
    if (!autoFocus || !box.current) return;
    box.current.focus();
    box.current.setSelectionRange(box.current.value.length, box.current.value.length);
  }, [autoFocus]);

  function insert(emoji: string) {
    const el = box.current;
    const from = el?.selectionStart ?? value.length;
    const to = el?.selectionEnd ?? value.length;
    const next = value.slice(0, from) + emoji + value.slice(to);
    if (next.length > maxLength) return;
    onChange(next);
    requestAnimationFrame(() => el?.setSelectionRange(from + emoji.length, from + emoji.length));
  }

  const words = fold(query.trim());
  const emojis = Object.values(EMOJI).flat().filter((e) => e.words.includes(words));
  const items = panel && panel !== "emoji"
    ? MEDIA[panel].filter((m) => fold(`${m.en} ${m.vi} ${m.words}`).includes(words))
    : [];
  const emojiButton = (e: { emoji: string }) => (
    <button key={e.emoji} type="button" onClick={() => insert(e.emoji)} aria-label={e.emoji} className="grid h-9 w-9 place-items-center rounded-lg text-xl hover:bg-stone-100">
      {e.emoji}
    </button>
  );

  return (
    <div>
      <textarea
        ref={box}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter" && (e.ctrlKey || e.metaKey) && onSubmit) {
            e.preventDefault();
            onSubmit();
          }
        }}
        rows={rows}
        maxLength={maxLength}
        placeholder={placeholder}
        aria-label={placeholder}
        className="w-full resize-y bg-transparent p-1 text-sm text-stone-800 outline-none placeholder:text-stone-400"
      />
      {attachment && (
        <div className="relative mb-2 inline-block">
          <AttachmentView attachment={attachment} size={110} />
          <button type="button" onClick={() => onAttachment(null)} aria-label={t("cmt.removeAttachment")} title={t("cmt.removeAttachment")} className="absolute -right-2 top-0 rounded-full border border-stone-200 bg-white p-1 text-stone-500 shadow hover:text-rose-600">
            <X className="h-3.5 w-3.5" />
          </button>
        </div>
      )}
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-0.5">
          {PANELS.map(({ id, icon: Icon }) => (
            <button
              key={id}
              type="button"
              onClick={() => {
                setPanel(panel === id ? null : id);
                setQuery("");
              }}
              aria-expanded={panel === id}
              title={t(`cmt.${id}` as Key)}
              className={clsx("inline-flex items-center gap-1 rounded-lg px-2 py-1.5 text-xs font-semibold", panel === id ? "bg-brand-50 text-brand-700" : "text-stone-500 hover:bg-stone-100")}
            >
              <Icon className="h-4 w-4" />
              <span className="hidden sm:inline">{t(`cmt.${id}` as Key)}</span>
              <span className="sr-only sm:hidden">{t(`cmt.${id}` as Key)}</span>
            </button>
          ))}
        </div>
        <div className="ml-auto flex items-center gap-2">{children}</div>
      </div>
      {panel && (
        <div
          className="mt-2 rounded-xl border border-stone-200 bg-white p-2"
          onKeyDown={(e) => {
            if (e.key === "Escape") {
              setPanel(null);
              box.current?.focus();
            } else if (e.key === "Enter" && (e.target as HTMLElement).tagName === "INPUT") {
              e.preventDefault(); // searching must not send the form around it
            }
          }}
        >
          <div className="mb-2 flex items-center gap-2">
            <input value={query} onChange={(e) => setQuery(e.target.value)} placeholder={t("cmt.search")} aria-label={t("cmt.search")} className="w-full rounded-lg border border-stone-200 bg-transparent px-2.5 py-1.5 text-sm outline-none focus:border-brand-400" />
            <button type="button" onClick={() => setPanel(null)} aria-label={t("discuss.close")} className="rounded-lg p-1.5 text-stone-400 hover:bg-stone-100 hover:text-stone-700">
              <X className="h-4 w-4" />
            </button>
          </div>
          <div className="max-h-72 overflow-y-auto overscroll-contain">
            {panel === "emoji" ? (
              words ? (
                <div className="flex flex-wrap">{emojis.map(emojiButton)}</div>
              ) : (
                (Object.keys(EMOJI) as (keyof typeof EMOJI)[]).map((group) => (
                  <div key={group}>
                    <p className="px-1.5 pt-1 text-xs font-semibold text-stone-500">{t(`cmt.g.${group}` as Key)}</p>
                    <div className="flex flex-wrap">{EMOJI[group].map(emojiButton)}</div>
                  </div>
                ))
              )
            ) : (
              [...new Set(items.map((m) => m.pack))].map((pack) => (
                <div key={pack}>
                  <p className="px-1.5 pt-1 text-xs font-semibold text-stone-500">{t(`cmt.p.${pack}` as Key)}</p>
                  <div className="grid grid-cols-[repeat(auto-fill,minmax(84px,1fr))] gap-1">
                    {items.filter((m) => m.pack === pack).map((m) => (
                      <button
                        key={m.id}
                        type="button"
                        title={lang === "vi" ? m.vi : m.en}
                        onClick={() => {
                          onAttachment(`${panel}/${m.id}`);
                          setPanel(null);
                          box.current?.focus();
                        }}
                        className="grid place-items-center rounded-xl p-1 hover:bg-stone-100"
                      >
                        {/* eslint-disable-next-line @next/next/no-img-element -- small SVG from /public */}
                        <img src={mediaSrc(panel, m.id)} alt={lang === "vi" ? m.vi : m.en} width={84} height={84} loading="lazy" />
                      </button>
                    ))}
                  </div>
                </div>
              ))
            )}
            {(panel === "emoji" ? emojis : items).length === 0 && <p className="p-3 text-center text-sm text-stone-500">{t("cmt.noMatch")}</p>}
          </div>
        </div>
      )}
    </div>
  );
}
