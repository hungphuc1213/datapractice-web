// apps/web/src/components/lessons/LessonComments.tsx
"use client";

import { useState } from "react";
import { MessageSquare, Trash2 } from "lucide-react";
import { api } from "@/lib/api/client";
import type { DiscussComment, Lesson } from "@/lib/api/models";
import { initials, timeAgo } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

/** Comments under a theory lesson: the author or an admin can delete. */
export function LessonComments({
  topicSlug,
  comments,
  signedIn,
  onChange,
  onSignIn,
}: {
  topicSlug: string;
  comments: DiscussComment[];
  signedIn: boolean;
  onChange: (lesson: Lesson | null, removedId?: number) => void;
  onSignIn: () => void;
}) {
  const { t } = useI18n();
  const [body, setBody] = useState("");
  const [sending, setSending] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function post() {
    const text = body.trim();
    if (!text || sending) return;
    setSending(true);
    setError(null);
    try {
      onChange(await api.addLessonComment(topicSlug, text));
      setBody("");
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setSending(false);
    }
  }

  async function remove(id: number) {
    if (!window.confirm(t("lesson.deleteConfirm"))) return;
    await api.deleteLessonComment(id).then(() => onChange(null, id)).catch((e: Error) => setError(e.message));
  }

  return (
    <section className="mt-10">
      <h2 className="mb-4 flex items-center gap-2 text-lg font-bold text-stone-900">
        <MessageSquare className="h-5 w-5 text-brand-600" /> {t("lesson.comments")}
        <span className="text-sm font-normal text-stone-400">({comments.length})</span>
      </h2>

      {signedIn ? (
        <div className="rounded-2xl border border-stone-200 bg-white p-3 shadow-sm">
          <textarea
            value={body}
            onChange={(e) => setBody(e.target.value)}
            maxLength={5000}
            rows={3}
            placeholder={t("lesson.commentPlaceholder")}
            className="w-full resize-y rounded-xl border-0 bg-transparent p-2 text-sm text-stone-800 outline-none placeholder:text-stone-400"
          />
          <div className="flex items-center justify-between">
            <span className="text-xs text-rose-600">{error}</span>
            <button
              onClick={post}
              disabled={sending || !body.trim()}
              className="rounded-xl bg-brand-gradient px-4 py-1.5 text-sm font-semibold text-white disabled:opacity-50"
            >
              {t("lesson.post")}
            </button>
          </div>
        </div>
      ) : (
        <button onClick={onSignIn} className="text-sm font-medium text-brand-700 hover:underline">
          {t("lesson.signInToTrack")}
        </button>
      )}

      <ul className="mt-5 space-y-4">
        {comments.length === 0 && <li className="text-sm text-stone-500">{t("lesson.noComments")}</li>}
        {comments.map((c) => (
          <li key={c.id} className="flex gap-3">
            <span className="grid h-9 w-9 shrink-0 place-items-center rounded-full bg-brand-gradient-diag text-xs font-bold text-white">
              {initials(c.author.name, "")}
            </span>
            <div className="min-w-0 flex-1">
              <div className="flex items-center gap-2 text-sm">
                <span className="font-semibold text-stone-900">{c.author.name}</span>
                {c.author.is_admin && (
                  <span className="rounded bg-brand-100 px-1.5 py-0.5 text-[10px] font-bold uppercase text-brand-700">Admin</span>
                )}
                <span className="text-xs text-stone-400">{timeAgo(c.created_at, t)}</span>
                {c.can_delete && (
                  <button
                    onClick={() => remove(c.id)}
                    className="ml-auto rounded p-1 text-stone-300 hover:bg-rose-50 hover:text-rose-500"
                    title={t("lesson.delete")}
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </button>
                )}
              </div>
              <p className="mt-0.5 whitespace-pre-wrap text-sm text-stone-700">{c.body}</p>
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}
