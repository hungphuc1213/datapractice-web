// apps/web/src/app/discuss/[id]/page.tsx
// One post with its comments.
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { ArrowLeft, Trash2 } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { TopicTag } from "@/components/discuss/TopicPicker";
import { CATEGORY } from "@/components/discuss/categories";
import { AuthorName, Avatar, CommentThread, Composer } from "@/components/comments/CommentThread";
import { ReactionBar, ReactionSummary } from "@/components/comments/ReactionBar";
import { AttachmentView } from "@/components/comments/RichInput";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { CommentInput, DiscussPost } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";
import { useGate } from "@/components/AccessGate";

export default function DiscussPostPage({ params }: { params: { id: string } }) {
  const id = Number(params.id);
  const { t } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  const router = useRouter();
  const [post, setPost] = useState<DiscussPost | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api.discussPost(id).then(setPost).catch((e: Error) => setError(e.message));
  }, [id]);

  const signIn = () => openGate("login", `/discuss/${id}`);
  const send = async (input: CommentInput) => {
    if (!user) {
      signIn();
      return false;
    }
    setPost(await api.addDiscussComment(id, input));
  };

  const removePost = async () => {
    if (!post) return;
    await api.deleteDiscussPost(post.id);
    router.push("/discuss");
  };

  const removeComment = async (cid: number) => {
    await api.deleteDiscussComment(cid);
    setPost((p) => (p ? { ...p, comments: p.comments.filter((c) => c.id !== cid && c.parent_id !== cid) } : p));
  };

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <Link href="/discuss" className="mb-5 inline-flex items-center gap-1.5 text-sm text-stone-500 hover:text-brand-700">
          <ArrowLeft className="h-4 w-4" /> {t("cmt.back")}
        </Link>
        {error && <ErrorBox message={error} />}
        {!post && !error && <PageLoading />}
        {post && (
          <>
            <article className="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm">
              <div className="mb-3 flex items-center gap-2 text-xs">
                <span className={clsx("rounded-full px-2 py-0.5 font-semibold", CATEGORY[post.category].badge)}>
                  {t(CATEGORY[post.category].key)}
                </span>
                {post.problem_slug && (
                  <TopicTag slug={post.problem_slug} />
                )}
                {post.can_delete && (
                  <button onClick={removePost} className="ml-auto flex items-center gap-1 text-stone-400 hover:text-rose-600">
                    <Trash2 className="h-3.5 w-3.5" /> {t("lesson.delete")}
                  </button>
                )}
              </div>
              <h1 className="text-2xl font-extrabold tracking-tight text-stone-900">{post.title}</h1>
              <div className="mt-3 flex items-center gap-2.5">
                <Avatar author={post.author} />
                <AuthorName author={post.author} at={post.created_at} />
              </div>
              {post.locked ? (
                <div className="mt-5 rounded-xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-900">
                  <p className="font-semibold">{t("discuss.lockedTitle")}</p>
                  <p className="mt-1">{t("discuss.lockedBody")}</p>
                  {post.problem && (
                    <Link href={`/problems/${post.problem.topic_slug}/${post.problem.slug}`} className="mt-2 inline-block font-semibold text-brand-700 underline">
                      {t("discuss.lockedCta")}
                    </Link>
                  )}
                </div>
              ) : (
                <>
                  <p className="mt-5 whitespace-pre-wrap break-words text-sm leading-relaxed text-stone-700">{post.body}</p>
                  {post.attachment && <div className="mt-3"><AttachmentView attachment={post.attachment} size={160} /></div>}
                </>
              )}
              <div className="-mb-2 mt-4 border-t border-stone-100 pt-2">
                {post.locked ? (
                  <ReactionSummary reactions={post.reactions} />
                ) : (
                  <ReactionBar reactions={post.reactions} signedIn={!!user} onSignIn={signIn} onReact={(kind) => api.reactDiscussPost(post.id, kind)} />
                )}
              </div>
            </article>

            {!post.locked && (
              <>
                <h2 className="mb-3 mt-8 text-sm font-semibold uppercase tracking-wider text-stone-500">
                  {t("cmt.count", { n: post.comments.length })}
                </h2>
                <CommentThread
                  comments={post.comments}
                  signedIn={!!user}
                  onSignIn={signIn}
                  onReply={send}
                  onReact={api.reactDiscussComment}
                  onDelete={removeComment}
                />
                <div className="mt-5">
                  <Composer placeholder={t("discuss.commentPh")} submitLabel={t("cmt.send")} onSend={send} />
                </div>
              </>
            )}
          </>
        )}
      </main>
    </>
  );
}
