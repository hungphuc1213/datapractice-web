// apps/web/src/components/comments/CommentThread.tsx
// Comments with replies, reactions, stickers and GIFs: shared by Discuss posts and lessons.
"use client";

import { useEffect, useState } from "react";
import { ChevronDown, Trash2 } from "lucide-react";
import clsx from "clsx";
import { ConfirmDialog } from "@/components/ui/ConfirmDialog";
import { Spinner } from "@/components/ui/States";
import type { CommentInput, DiscussAuthor, DiscussComment, ReactionKind, Reactions } from "@/lib/api/models";
import { avatarColor } from "@/lib/avatar";
import { initials, timeAgo } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import { ReactionBar } from "./ReactionBar";
import { AttachmentView, RichInput } from "./RichInput";

export function Avatar({ author, small = false }: { author: DiscussAuthor; small?: boolean }) {
  return (
    <span
      className={clsx("grid shrink-0 place-items-center rounded-full font-bold text-white", small ? "h-7 w-7 text-[10px]" : "h-8 w-8 text-xs", author.is_admin && "ring-2 ring-brand-300")}
      style={{ background: avatarColor(author.name) }}
      aria-hidden="true"
    >
      {initials(author.name, author.name)}
    </span>
  );
}

export function AuthorName({ author, at }: { author: DiscussAuthor; at: string }) {
  const { t } = useI18n();
  return (
    <span className="flex min-w-0 flex-wrap items-center gap-x-2 text-sm">
      <span className="font-semibold text-stone-800">{author.name}</span>
      {author.is_admin && <span className="rounded bg-brand-100 px-1.5 py-0.5 text-[10px] font-semibold text-brand-700">{t("discuss.instructor")}</span>}
      <span className="text-xs text-stone-400">{timeAgo(at, t)}</span>
    </span>
  );
}

/** Comment or reply box. Keeps the text when sending fails. */
export function Composer({
  placeholder,
  submitLabel,
  initial = "",
  autoFocus = false,
  onSend,
  onCancel,
}: {
  placeholder: string;
  submitLabel: string;
  initial?: string;
  autoFocus?: boolean;
  onSend: (input: CommentInput) => Promise<void | false>; // false: not sent (sign in first), keep the text
  onCancel?: () => void;
}) {
  const { t } = useI18n();
  const [body, setBody] = useState(initial);
  const [attachment, setAttachment] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const empty = !body.trim() && !attachment;

  async function send() {
    if (empty || busy) return;
    setBusy(true);
    setError(null);
    try {
      if ((await onSend({ body: body.trim(), attachment })) === false) return;
      setBody("");
      setAttachment(null);
    } catch (e) {
      setError((e as Error).message || t("discuss.commentError"));
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="rounded-2xl border border-stone-200 bg-white p-3 shadow-sm focus-within:border-brand-400">
      <RichInput value={body} onChange={setBody} attachment={attachment} onAttachment={setAttachment} placeholder={placeholder} maxLength={5000} rows={onCancel ? 2 : 3} autoFocus={autoFocus} onSubmit={send}>
        {onCancel && (
          <button type="button" onClick={onCancel} className="rounded-lg px-3 py-2 text-sm font-semibold text-stone-500 hover:bg-stone-100">
            {t("cmt.cancel")}
          </button>
        )}
        <button type="button" onClick={send} disabled={busy || empty} className="flex items-center gap-2 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-50">
          {busy && <Spinner />} {submitLabel}
        </button>
      </RichInput>
      {error && <p role="alert" className="mt-2 text-xs text-rose-600">{error}</p>}
    </div>
  );
}

interface ThreadProps {
  comments: DiscussComment[];
  signedIn: boolean;
  onSignIn: () => void;
  onReply: (input: CommentInput) => Promise<void | false>;
  onReact: (id: number, kind: ReactionKind | null) => Promise<Reactions>;
  onDelete: (id: number) => Promise<void>;
}

export function CommentThread(props: ThreadProps) {
  const { comments, onDelete } = props;
  const { t } = useI18n();
  const [target, setTarget] = useState<number | null>(null); // comment a notification points to
  const [removing, setRemoving] = useState<DiscussComment | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const id = Number(/^#comment-(\d+)$/.exec(window.location.hash)?.[1]);
    if (!id) return;
    setTarget(id);
    const timer = setTimeout(() => document.getElementById(`comment-${id}`)?.scrollIntoView({ block: "center" }), 150);
    return () => clearTimeout(timer);
  }, []);

  async function remove() {
    if (!removing) return;
    setRemoving(null);
    setError(null);
    await onDelete(removing.id).catch((e: Error) => setError(e.message));
  }

  return (
    <>
      {error && <p role="alert" className="mb-3 text-sm text-rose-600">{error}</p>}
      <ul className="space-y-3">
        {comments.filter((c) => !c.parent_id).map((c) => (
          <Thread key={c.id} {...props} comment={c} replies={comments.filter((r) => r.parent_id === c.id)} target={target} onRemove={setRemoving} />
        ))}
      </ul>
      {removing && (
        <ConfirmDialog
          title={t("lesson.deleteConfirm")}
          body={comments.some((c) => c.parent_id === removing.id) ? t("cmt.deleteReplies") : undefined}
          confirmLabel={t("lesson.delete")}
          cancelLabel={t("cmt.cancel")}
          danger
          onConfirm={remove}
          onCancel={() => setRemoving(null)}
        />
      )}
    </>
  );
}

function Thread({
  comment,
  replies,
  target,
  onRemove,
  signedIn,
  onSignIn,
  onReply,
  onReact,
}: ThreadProps & { comment: DiscussComment; replies: DiscussComment[]; target: number | null; onRemove: (c: DiscussComment) => void }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  const [answering, setAnswering] = useState<DiscussComment | null>(null);
  const hasTarget = replies.some((r) => r.id === target);
  useEffect(() => {
    if (hasTarget) setOpen(true);
  }, [hasTarget]);

  function answer(c: DiscussComment) {
    if (!signedIn) return onSignIn();
    setOpen(true);
    setAnswering(c);
  }

  const item = (c: DiscussComment, small: boolean) => (
    <div id={`comment-${c.id}`} className={clsx("flex scroll-mt-24 gap-2.5", c.id === target && "rounded-xl ring-2 ring-brand-400 ring-offset-4 ring-offset-white")}>
      <Avatar author={c.author} small={small} />
      <div className="min-w-0 flex-1">
        <div className="flex items-start justify-between gap-3">
          <AuthorName author={c.author} at={c.created_at} />
          {c.can_delete && (
            <button type="button" onClick={() => onRemove(c)} className="rounded p-1 text-stone-400 hover:text-rose-600" aria-label={t("discuss.deleteComment")} title={t("discuss.deleteComment")}>
              <Trash2 className="h-4 w-4" />
            </button>
          )}
        </div>
        {c.body && <p className="mt-1 whitespace-pre-wrap break-words text-sm text-stone-700">{c.body}</p>}
        {c.attachment && <div className="mt-1"><AttachmentView attachment={c.attachment} size={small ? 110 : 140} /></div>}
        <div className="-ml-2 mt-1">
          <ReactionBar reactions={c.reactions} signedIn={signedIn} onSignIn={onSignIn} onReact={(kind) => onReact(c.id, kind)}>
            <button type="button" onClick={() => answer(c)} className="rounded-lg px-2 py-1.5 font-semibold text-stone-500 hover:bg-stone-100">
              {t("cmt.reply")}
            </button>
          </ReactionBar>
        </div>
      </div>
    </div>
  );

  return (
    <li className="rounded-xl border border-stone-200 bg-white p-4">
      {item(comment, false)}
      {replies.length > 0 && (
        <button type="button" onClick={() => setOpen((o) => !o)} aria-expanded={open} className="ml-10 mt-1 inline-flex items-center gap-1 rounded-lg px-2 py-1.5 text-xs font-semibold text-brand-700 hover:bg-brand-50">
          <ChevronDown className={clsx("h-4 w-4 transition-transform", open && "rotate-180")} />
          {open ? t("cmt.hideReplies") : t("cmt.showReplies", { n: replies.length })}
        </button>
      )}
      {open && (replies.length > 0 || answering) && (
        <div className="ml-4 mt-3 space-y-4 border-l-2 border-stone-200 pl-3 sm:ml-10 sm:pl-4">
          {replies.map((r) => <div key={r.id}>{item(r, true)}</div>)}
          {answering && (
            <Composer
              key={answering.id}
              autoFocus
              initial={answering.parent_id ? `@${answering.author.name} ` : ""}
              placeholder={t("cmt.replyTo", { name: answering.author.name })}
              submitLabel={t("cmt.reply")}
              onCancel={() => setAnswering(null)}
              onSend={async (input) => {
                if ((await onReply({ ...input, parent_id: answering.id })) === false) return false;
                setAnswering(null);
              }}
            />
          )}
        </div>
      )}
    </li>
  );
}
