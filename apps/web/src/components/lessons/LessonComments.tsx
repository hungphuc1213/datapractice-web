// apps/web/src/components/lessons/LessonComments.tsx
"use client";

import { MessageSquare } from "lucide-react";
import { CommentThread, Composer } from "@/components/comments/CommentThread";
import { api } from "@/lib/api/client";
import type { CommentInput, DiscussComment, Lesson } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";

/** Comments under a theory lesson: replies, reactions, stickers; the author or an admin can delete. */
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
  const send = async (input: CommentInput) => onChange(await api.addLessonComment(topicSlug, input));

  return (
    <section className="mt-10">
      <h2 className="mb-4 flex items-center gap-2 text-lg font-bold text-stone-900">
        <MessageSquare className="h-5 w-5 text-brand-600" /> {t("lesson.comments")}
        <span className="text-sm font-normal text-stone-400">({comments.length})</span>
      </h2>

      {signedIn ? (
        <Composer placeholder={t("lesson.commentPlaceholder")} submitLabel={t("lesson.post")} onSend={send} />
      ) : (
        <button onClick={onSignIn} className="text-sm font-medium text-brand-700 hover:underline">
          {t("lesson.signInToTrack")}
        </button>
      )}

      <div className="mt-5">
        {comments.length === 0 && <p className="text-sm text-stone-500">{t("lesson.noComments")}</p>}
        <CommentThread
          comments={comments}
          signedIn={signedIn}
          onSignIn={onSignIn}
          onReply={send}
          onReact={api.reactLessonComment}
          onDelete={async (id) => {
            await api.deleteLessonComment(id);
            onChange(null, id);
          }}
        />
      </div>
    </section>
  );
}
