// apps/web/src/app/discuss/page.tsx
// Discuss board: category tabs, search, post list and a "new post" form.
"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import { MessageSquare, Pin, Plus, Search, X } from "lucide-react";
import clsx from "clsx";
import { AppHeader } from "@/components/AppHeader";
import { TopicPicker, TopicTag } from "@/components/discuss/TopicPicker";
import { CATEGORIES, CATEGORY } from "@/components/discuss/categories";
import { ReactionBar, ReactionSummary } from "@/components/comments/ReactionBar";
import { RichInput } from "@/components/comments/RichInput";
import { ErrorBox, PageLoading, Spinner } from "@/components/ui/States";
import { api, ApiError } from "@/lib/api/client";
import type { DiscussCategory, DiscussPostList } from "@/lib/api/models";
import { timeAgo } from "@/lib/format";
import { useAuth, useUser } from "@/lib/useUser";
import { useI18n, type Key } from "@/lib/i18n";
import { useGate } from "@/components/AccessGate";
import { SecurityContact } from "@/components/legal/LegalPage";

function DiscussBoard() {
  const { t } = useI18n();
  const { user } = useAuth();
  const openGate = useGate();
  const params = useSearchParams();
  const router = useRouter();
  const category = (params.get("category") as DiscussCategory | null) ?? undefined;
  const [q, setQ] = useState(params.get("q") ?? "");
  const [query, setQuery] = useState(params.get("q") ?? "");
  const [data, setData] = useState<DiscussPostList | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [composing, setComposing] = useState(params.get("new") === "1");

  useEffect(() => {
    setError(null);
    api.discussPosts({ category, q: query || undefined }).then(setData).catch((e: Error) => setError(e.message));
  }, [category, query]);

  const tab = (id?: DiscussCategory) => router.push(id ? `/discuss?category=${id}` : "/discuss");

  return (
    <>
      <AppHeader />
      <main className="page-container grid gap-6 py-10 lg:grid-cols-[220px_minmax(0,1fr)]">
        <aside className="space-y-1 lg:sticky lg:top-20 lg:self-start">
          <button
            onClick={() => (user ? setComposing(true) : openGate("login", "/discuss?new=1"))}
            className="mb-4 flex w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-4 py-2.5 text-sm font-semibold text-white shadow-sm hover:opacity-95"
          >
            <Plus className="h-4 w-4" /> {t("discuss.new")}
          </button>
          {[{ id: undefined, key: "discuss.all" as Key }, ...CATEGORIES].map((c) => {
            const active = category === c.id;
            const n = data?.counts[(c.id ?? "all") as keyof DiscussPostList["counts"]];
            return (
              <button
                key={c.key}
                onClick={() => tab(c.id)}
                className={clsx(
                  "flex w-full items-center justify-between rounded-lg px-3 py-2 text-sm transition",
                  active ? "bg-brand-50 font-semibold text-brand-700" : "text-stone-600 hover:bg-stone-100",
                )}
              >
                {t(c.key)}
                {/* A row of zeros makes the forum look dead: counts only when there is something (UI review 2026-12-07). */}
                <span className="text-xs text-stone-400">{n ? n : ""}</span>
              </button>
            );
          })}
        </aside>

        <section className="min-w-0">
          <div className="mb-5 flex flex-wrap items-end justify-between gap-4">
            <div>
              <p className="mb-1 text-xs font-semibold uppercase tracking-[0.2em] text-brand-600">{t("discuss.eyebrow")}</p>
              <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">
                {category ? t(CATEGORY[category].key) : t("discuss.title")}
              </h1>
            </div>
            <form
              onSubmit={(e) => {
                e.preventDefault();
                setQuery(q.trim());
              }}
              className="flex items-center gap-2 rounded-xl border border-stone-200 bg-white px-3 py-2 shadow-sm"
            >
              <Search className="h-4 w-4 text-stone-400" />
              <input
                value={q}
                onChange={(e) => setQ(e.target.value)}
                placeholder={t("discuss.search")}
                className="w-56 bg-transparent text-sm outline-none"
              />
            </form>
          </div>

          {composing && user && (
            <NewPostForm
              initialCategory={category && category !== "announcement" ? category : "problem"}
              initialProblem={params.get("problem") ?? ""}
              onClose={() => setComposing(false)}
              onCreated={(id) => router.push(`/discuss/${id}`)}
            />
          )}

          {error && <ErrorBox message={error} />}
          {!data && !error && <PageLoading />}
          {data && data.items.length === 0 && (
            <div className="rounded-2xl border border-dashed border-stone-300 bg-white p-10 text-center text-sm text-stone-500">
              {t("discuss.empty")}
            </div>
          )}

          <ul className="space-y-3">
            {data?.items.map((p) => (
              <li key={p.id}>
                {/* The title link covers the card; the reaction bar sits above it. */}
                <div
                  className={clsx(
                    "relative rounded-2xl border bg-white p-4 shadow-sm transition hover:border-brand-200 hover:shadow-md",
                    p.category === "announcement" ? "border-brand-200" : "border-stone-200",
                  )}
                >
                  <div className="flex items-center gap-2 text-xs">
                    {p.category === "announcement" && <Pin className="h-3.5 w-3.5 text-brand-600" />}
                    <span className={clsx("rounded-full px-2 py-0.5 font-semibold", CATEGORY[p.category].badge)}>
                      {t(CATEGORY[p.category].key)}
                    </span>
                    {p.problem_slug && (
                      <TopicTag slug={p.problem_slug} />
                    )}
                  </div>
                  <h3 className="mt-2 font-semibold text-stone-900">
                    <Link href={`/discuss/${p.id}`} className="after:absolute after:inset-0 after:rounded-2xl">{p.title}</Link>
                  </h3>
                  <p className="mt-1 line-clamp-2 text-sm text-stone-500">{p.locked ? t("discuss.lockedShort") : p.excerpt}</p>
                  <div className="mt-3 flex items-center gap-4 text-xs text-stone-400">
                    <span>
                      <b className="font-medium text-stone-600">{p.author.name}</b>
                      {p.author.is_admin && <span className="ml-1 text-brand-600">· {t("discuss.instructor")}</span>}
                    </span>
                    <span>{timeAgo(p.created_at, t)}</span>
                    <span className="ml-auto flex items-center gap-1">
                      <MessageSquare className="h-3.5 w-3.5" /> {p.comment_count}
                    </span>
                  </div>
                  <div className="relative z-10 -mx-2 -mb-2 mt-2 w-fit">
                    {p.locked ? (
                      <ReactionSummary reactions={p.reactions} />
                    ) : (
                      <ReactionBar
                        reactions={p.reactions}
                        signedIn={!!user}
                        onSignIn={() => openGate("login", "/discuss")}
                        onReact={(kind) => api.reactDiscussPost(p.id, kind)}
                      />
                    )}
                  </div>
                </div>
              </li>
            ))}
          </ul>
        </section>
      </main>
    </>
  );
}

function NewPostForm({
  initialCategory,
  initialProblem,
  onClose,
  onCreated,
}: {
  initialCategory: DiscussCategory;
  initialProblem: string;
  onClose: () => void;
  onCreated: (id: number) => void;
}) {
  const user = useUser();
  const { t } = useI18n();
  const [category, setCategory] = useState<DiscussCategory>(initialProblem ? "problem" : initialCategory);
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");
  const [attachment, setAttachment] = useState<string | null>(null);
  const [problem, setProblem] = useState(initialProblem);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const choices = CATEGORIES.filter((c) => c.id !== "announcement" || user?.role === "admin");

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const post = await api.createDiscussPost({
        category,
        title: title.trim(),
        body: body.trim(),
        attachment,
        problem_slug: category === "problem" || category === "bug" ? problem.trim() || null : null,
      });
      onCreated(post.id);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : t("discuss.createError"));
      setBusy(false);
    }
  };

  return (
    <form onSubmit={submit} className="mb-6 rounded-2xl border border-brand-200 bg-white p-5 shadow-sm">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="font-bold text-stone-900">{t("discuss.newPost")}</h2>
        <button type="button" onClick={onClose} className="text-stone-400 hover:text-stone-700" aria-label={t("discuss.close")}>
          <X className="h-5 w-5" />
        </button>
      </div>
      <div className="mb-3 flex flex-wrap gap-2">
        {choices.map((c) => (
          <button
            type="button"
            key={c.id}
            onClick={() => setCategory(c.id)}
            className={clsx(
              "rounded-full border px-3 py-1 text-xs font-medium transition",
              category === c.id ? "border-brand-400 bg-brand-50 text-brand-700" : "border-stone-200 text-stone-600",
            )}
          >
            {t(c.key)}
          </button>
        ))}
      </div>
      <input
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        maxLength={200}
        placeholder={t("discuss.titlePh")}
        className="mb-3 w-full rounded-lg border border-stone-200 px-3 py-2 text-sm outline-none focus:border-brand-400"
      />
      {category === "bug" && (
        <p className="rounded-lg bg-amber-50 px-3 py-2 text-xs text-amber-900">
          {t("discuss.securityNote")} <SecurityContact />
        </p>
      )}
      {(category === "problem" || category === "bug") && (
        <TopicPicker value={problem} onChange={setProblem} />
      )}
      <div className="mt-3 rounded-lg border border-stone-200 p-2 focus-within:border-brand-400">
        <RichInput
          value={body}
          onChange={setBody}
          attachment={attachment}
          onAttachment={setAttachment}
          maxLength={10000}
          rows={5}
          placeholder={category === "problem" ? t("discuss.bodyProblemPh") : t("discuss.bodyPh")}
        >
          <button
            disabled={busy || title.trim().length < 3 || !body.trim()}
            className="flex items-center gap-2 rounded-lg bg-brand-gradient px-4 py-2 text-sm font-semibold text-white disabled:opacity-50"
          >
            {busy && <Spinner />} {t("cmt.publish")}
          </button>
        </RichInput>
      </div>
      {error && <div className="mt-3"><ErrorBox message={error} /></div>}
    </form>
  );
}

export default function DiscussPage() {
  return (
    <Suspense>
      <DiscussBoard />
    </Suspense>
  );
}
