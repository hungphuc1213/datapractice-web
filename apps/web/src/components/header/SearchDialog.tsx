// apps/web/src/components/header/SearchDialog.tsx
// Header search over courses, topics and problems (catalog is public, so guests can search too).
// Typed straight into the box in the header; results open in a dropdown right under it.
"use client";

import { useRouter } from "next/navigation";
import { forwardRef, useEffect, useImperativeHandle, useMemo, useRef, useState } from "react";
import { BookOpen, FileCode2, Layers, Lock, Search, X } from "lucide-react";
import clsx from "clsx";
import { DifficultyBadge } from "@/components/Badges";
import { api } from "@/lib/api/client";
import type { ProblemListItem, TopicListItem } from "@/lib/api/models";
import { COURSE, COURSES, courseHref, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";
import { useUser } from "@/lib/useUser";
import { useGate } from "../AccessGate";

type Hit =
  | { kind: "course"; key: string; title: string; sub: string; href: string | null }
  | { kind: "topic"; key: string; title: string; sub: string; href: string }
  | { kind: "problem"; key: string; title: string; sub: string; href: string; problem: ProblemListItem };

const norm = (s: string) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");

export type HeaderSearchHandle = { focus: () => void };

/** `variant="header"`: translucent pill on the gradient header. `variant="bar"`: full-width white field (phones). */
export const HeaderSearch = forwardRef<HeaderSearchHandle, { variant?: "header" | "bar"; onDone?: () => void; autoFocus?: boolean }>(
  function HeaderSearch({ variant = "header", onDone, autoFocus = false }, ref) {
    const { t } = useI18n();
    const router = useRouter();
    const user = useUser();
    const openGate = useGate();
    const [q, setQ] = useState("");
    const [open, setOpen] = useState(false);
    const [active, setActive] = useState(0);
    const [topics, setTopics] = useState<TopicListItem[] | null>(null);
    const [problems, setProblems] = useState<ProblemListItem[]>([]);
    const input = useRef<HTMLInputElement>(null);
    const box = useRef<HTMLDivElement>(null);

    useImperativeHandle(ref, () => ({ focus: () => input.current?.focus() }), []);

    // Load the catalog the first time the box is used.
    const load = () => {
      if (topics) return;
      setTopics([]);
      Promise.all([api.topics(), api.problems()])
        .then(([tp, pr]) => {
          setTopics(tp);
          setProblems(pr);
        })
        .catch(() => setTopics(null));
    };

    useEffect(() => {
      if (autoFocus) input.current?.focus();
    }, [autoFocus]);

    useEffect(() => {
      if (!open) return;
      const close = (e: MouseEvent) => box.current && !box.current.contains(e.target as Node) && setOpen(false);
      document.addEventListener("mousedown", close);
      return () => document.removeEventListener("mousedown", close);
    }, [open]);

    const hits = useMemo<Hit[]>(() => {
      const needle = norm(q.trim());
      if (!needle) return [];
      const has = (...xs: string[]) => xs.some((x) => norm(x).includes(needle));
      const list = topics ?? [];
      const topicTitle = new Map(list.map((tp) => [tp.slug, tp.title]));
      const courses: Hit[] = COURSES.map((c) => ({ c, text: courseText(t, c) }))
        .filter(({ text }) => has(text.title, text.tagline, ...text.skills))
        .map(({ c, text }) => ({
          kind: "course",
          key: c.slug,
          title: text.title,
          sub: text.tagline,
          href: c.available ? courseHref(c) : null,
        }));
      const tps: Hit[] = list
        .filter((tp) => has(tp.title, tp.description, tp.slug))
        .slice(0, 8)
        .map((tp) => ({
          kind: "topic",
          key: tp.slug,
          title: tp.title,
          sub: courseText(t, COURSE[tp.course ?? "sql"]).title,
          href: courseHref(COURSE[tp.course ?? "sql"], tp.slug),
        }));
      const prs: Hit[] = problems
        .filter((p) => has(p.title, p.slug, ...p.tags))
        .slice(0, 10)
        .map((p) => ({
          kind: "problem",
          key: p.slug,
          title: p.title,
          sub: topicTitle.get(p.topic_slug) ?? p.topic_slug,
          href: `/problems/${p.topic_slug}/${p.slug}`,
          problem: p,
        }));
      return [...courses, ...tps, ...prs];
    }, [q, topics, problems, t]);

    useEffect(() => setActive(0), [q]);

    const finish = () => {
      setOpen(false);
      setQ("");
      input.current?.blur();
      onDone?.();
    };

    const go = (h: Hit) => {
      if (!h.href) return;
      if (h.kind === "problem") {
        if (!user) return openGate("login", h.href);
        if (h.problem.access === "premium" && !user.has_premium) return openGate("premium");
      }
      finish();
      router.push(h.href);
    };

    const onKey = (e: React.KeyboardEvent) => {
      if (e.key === "Escape") finish();
      else if (e.key === "ArrowDown") {
        e.preventDefault();
        setActive((i) => Math.min(i + 1, hits.length - 1));
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        setActive((i) => Math.max(i - 1, 0));
      } else if (e.key === "Enter" && hits[active]) go(hits[active]);
    };

    const groups: { kind: Hit["kind"]; label: string; icon: typeof BookOpen }[] = [
      { kind: "course", label: t("search.courses"), icon: BookOpen },
      { kind: "topic", label: t("search.topics"), icon: Layers },
      { kind: "problem", label: t("search.problems"), icon: FileCode2 },
    ];
    const onHeader = variant === "header";

    return (
      <div ref={box} className={clsx("relative", onHeader ? "w-44 lg:w-56 xl:w-72" : "w-full")}>
        <label
          className={clsx(
            "flex h-9 items-center gap-2 rounded-full px-3 transition",
            onHeader
              ? "bg-white/15 text-white/85 ring-1 ring-white/20 focus-within:bg-white focus-within:text-stone-700 focus-within:ring-white"
              : "border border-stone-200 bg-white text-stone-600",
          )}
        >
          <Search className="h-4 w-4 flex-none" aria-hidden="true" />
          <input
            ref={input}
            value={q}
            onChange={(e) => {
              setQ(e.target.value);
              setOpen(true);
            }}
            onFocus={() => {
              load();
              setOpen(true);
            }}
            onKeyDown={onKey}
            placeholder={t("header.search")}
            aria-label={t("search.placeholder")}
            className={clsx(
              "h-full min-w-0 flex-1 bg-transparent text-sm outline-none",
              onHeader ? "placeholder:text-white/75 focus:placeholder:text-stone-400" : "text-stone-900 placeholder:text-stone-400",
            )}
          />
          {q && (
            <button type="button" onClick={() => setQ("")} aria-label={t("catalog.clear")} className="rounded-full p-0.5 opacity-70 hover:opacity-100">
              <X className="h-3.5 w-3.5" />
            </button>
          )}
        </label>

        {open && q.trim() && (
          <div
            className={clsx(
              "absolute top-full z-50 mt-2 overflow-hidden rounded-2xl border border-stone-200 bg-white text-left shadow-2xl",
              onHeader ? "right-0 w-[min(28rem,calc(100vw-2rem))]" : "inset-x-0",
            )}
          >
            <div className="max-h-[60vh] overflow-y-auto p-2">
              {hits.length === 0 && <p className="px-3 py-6 text-center text-sm text-stone-400">{t(topics && topics.length ? "search.none" : "search.hint")}</p>}
              {groups.map((g) => {
                const items = hits.filter((h) => h.kind === g.kind);
                if (!items.length) return null;
                return (
                  <div key={g.kind} className="mb-1">
                    <div className="px-3 pb-1 pt-2 text-[11px] font-semibold uppercase tracking-wider text-stone-400">{g.label}</div>
                    {items.map((h) => {
                      const i = hits.indexOf(h);
                      const locked = h.kind === "problem" && h.problem.access === "premium" && !(user && user.has_premium);
                      return (
                        <button
                          key={h.kind + h.key}
                          onMouseEnter={() => setActive(i)}
                          onClick={() => go(h)}
                          disabled={!h.href}
                          className={clsx("flex w-full items-center gap-3 rounded-lg px-3 py-2 text-left text-sm", i === active && "bg-brand-50", !h.href && "opacity-50")}
                        >
                          <g.icon className="h-4 w-4 shrink-0 text-brand-600" />
                          <span className="min-w-0 flex-1">
                            <span className="block truncate font-medium text-stone-800">{h.title}</span>
                            <span className="block truncate text-xs text-stone-400">{h.href ? h.sub : t("courses.soon")}</span>
                          </span>
                          {locked && <Lock className="h-3.5 w-3.5 text-amber-500" />}
                          {h.kind === "problem" && <DifficultyBadge difficulty={h.problem.difficulty} />}
                        </button>
                      );
                    })}
                  </div>
                );
              })}
            </div>
          </div>
        )}
      </div>
    );
  },
);
