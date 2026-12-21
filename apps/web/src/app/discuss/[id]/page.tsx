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
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import type { DiscussAuthor, DiscussPost } from "@/lib/api/models";
import { avatarColor } from "@/lib/avatar";
import { initials, timeAgo } from "@/lib/format";
import { useI18n } from "@/lib/i18n";
import { useAuth } from "@/lib/useUser";
import { useGate } from "@/components/AccessGate";

function AuthorLine({ author, at }: { author: DiscussAuthor; at: string }) {
  const { t } = useI18n();
  return (
    <div className="flex items-center gap-2.5 text-sm">
      <span
        className={clsx(
          "grid h-8 w-8 place-items-center rounded-full text-xs font-bold text-white",
          author.is_admin && "ring-2 ring-brand-300",
        )}
        style={{ background: avatarColor(author.name) }}
        aria-hidden="true"
      >
        {initials(author.name, author.name)}
      </span>
      <span className="font-semibold text-stone-800">{author.name}</span>
      {author.is_admin && (
        <span className="rounded bg-brand-100 px-1.5 py-0.5 text-[10px] font-semibold text-brand-700">{t("discuss.instructor")}</span>
      )}
      <span className="text-xs text-stone-400">{timeAgo(at, t)}</span>
    </div>
  );
}

export default function DiscussPostPage({ params }: { params: { id: string } }) {
  const id = Number(params.id);
  const { t } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  const router = useRouter();
  const [post, setPost] = useState<DiscussPost | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [comment, setComment] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    api.discussPost(id).then(setPost).catch((e: Error) => setError(e.message));
  }, [id]);

  const send = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!user) return openGate("login", `/discuss/${id}`);
    if (!comment.trim()) return;
    setBusy(true);
    try {
      setPost(await api.addDiscussComment(id, comment.trim()));
      setComment("");
    } catch (err) {
      setError(err instanceof ApiError ? err.message : t("discuss.commentError"));
    } finally {
      setBusy(false);
    }
  };

  const removePost = async () => {
    if (!post) return;
    await api.deleteDiscussPost(post.id);
    router.push("/discuss");
  };

  const removeComment = async (cid: number) => {
    await api.deleteDiscussComment(cid);
    setPost((p) => (p ? { ...p, comments: p.comments.filter((c) => c.id !== cid) } : p));
  };

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <Link href="/discuss" className="mb-5 inline-flex items-center gap-1.5 text-sm text-stone-500 hover:text-brand-700">
          <ArrowLeft className="h-4 w-4" /> Back to Discuss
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
                    <Trash2 className="h-3.5 w-3.5" /> Delete
                  </button>
                )}
              </div>
              <h1 className="text-2xl font-extrabold tracking-tight text-stone-900">{post.title}</h1>
              <div className="mt-3">
                <AuthorLine author={post.author} at={post.created_at} />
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
                <p className="mt-5 whitespace-pre-wrap text-sm leading-relaxed text-stone-700">{post.body}</p>
              )}
            </article>

            <h2 className="mb-3 mt-8 text-sm font-semibold uppercase tracking-wider text-stone-500">
              {post.comments.length} {post.comments.length === 1 ? "comment" : "comments"}
            </h2>
            <ul className="space-y-3">
              {post.comments.map((c) => (
                <li key={c.id} className="rounded-xl border border-stone-200 bg-white p-4">
                  <div className="flex items-start justify-between gap-3">
                    <AuthorLine author={c.author} at={c.created_at} />
                    {c.can_delete && (
                      <button onClick={() => removeComment(c.id)} className="text-stone-300 hover:text-rose-600" aria-label={t("discuss.deleteComment")}>
                        <Trash2 className="h-4 w-4" />
                      </button>
                    )}
                  </div>
                  <p className="mt-2 whitespace-pre-wrap pl-[42px] text-sm text-stone-700">{c.body}</p>
                </li>
              ))}
            </ul>

            {!post.locked && (
            <form onSubmit={send} className="mt-5 rounded-2xl border border-stone-200 bg-white p-4 shadow-sm">
              <textarea
                value={comment}
                onChange={(e) => setComment(e.target.value)}
                rows={3}
                maxLength={5000}
                placeholder={t("discuss.commentPh")}
                className="w-full resize-y text-sm outline-none"
              />
              <div className="flex justify-end">
                <button
                  disabled={busy || !comment.trim()}
                  className="flex items-center gap-2 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-50"
                >
                  {busy && <Spinner />} Comment
                </button>
              </div>
            </form>
            )}
          </>
        )}
      </main>
    </>
  );
}
