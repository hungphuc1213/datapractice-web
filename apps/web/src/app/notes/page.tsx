// apps/web/src/app/notes/page.tsx
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { NotebookPen, Search } from "lucide-react";
import { AppHeader } from "@/components/AppHeader";
import { DifficultyBadge } from "@/components/Badges";
import { ErrorBox, PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import type { NoteListItem } from "@/lib/api/models";
import { timeAgo } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

export default function NotesPage() {
  const { t } = useI18n();
  const [notes, setNotes] = useState<NoteListItem[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [q, setQ] = useState("");

  useEffect(() => {
    api.notes().then(setNotes).catch((e: Error) => setError(e.message));
  }, []);

  const shown = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return (notes ?? []).filter(
      (n) => !needle || n.body.toLowerCase().includes(needle) || n.problem_title.toLowerCase().includes(needle),
    );
  }, [notes, q]);

  return (
    <>
      <AppHeader />
      <main className="page-container py-10">
        <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight text-stone-900">{t("notes.title")}</h1>
            <p className="mt-1 text-sm text-stone-500">{t("notes.subtitle")}</p>
          </div>
          <div className="flex items-center gap-2 rounded-xl border border-stone-200 bg-white px-3 py-2 shadow-sm">
            <Search className="h-4 w-4 text-stone-400" />
            <input
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder={t("notes.search")}
              className="w-56 bg-transparent text-sm outline-none"
            />
          </div>
        </div>
        {error && <ErrorBox message={error} />}
        {!notes && !error && <PageLoading />}
        {notes && notes.length === 0 && (
          <div className="rounded-2xl border border-dashed border-stone-300 bg-white p-12 text-center">
            <NotebookPen className="mx-auto h-10 w-10 text-stone-300" />
            <p className="mt-3 text-sm text-stone-500">{t("notes.empty")}</p>
          </div>
        )}
        <ul className="space-y-3">
          {shown.map((n) => (
            <li key={n.problem_slug} className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
              <div className="flex flex-wrap items-center gap-2">
                <Link
                  href={`/problems/${n.topic_slug}/${n.problem_slug}`}
                  className="font-semibold text-stone-900 hover:text-brand-700"
                >
                  {n.problem_title}
                </Link>
                <DifficultyBadge difficulty={n.difficulty} />
                <span className="text-xs text-stone-400">{n.topic_title}</span>
                <span className="ml-auto text-xs text-stone-400">{timeAgo(n.updated_at, t)}</span>
              </div>
              <p className="mt-3 whitespace-pre-wrap font-mono text-[13px] leading-relaxed text-stone-700">{n.body}</p>
              <Link
                href={`/problems/${n.topic_slug}/${n.problem_slug}`}
                className="mt-3 inline-block text-xs font-medium text-brand-700 hover:underline"
              >
                {t("notes.open")} →
              </Link>
            </li>
          ))}
        </ul>
      </main>
    </>
  );
}
