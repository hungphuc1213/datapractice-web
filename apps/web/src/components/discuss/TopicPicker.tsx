// apps/web/src/components/discuss/TopicPicker.tsx
// Discuss: pick the topic a post is about (searchable dropdown grouped by course, each option shows its course),
// and show that topic on posts. The value is stored in discuss_posts.problem_slug: a topic slug, or a problem slug
// when the post was started from a problem page (/discuss?new=1&problem=<slug>).
"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { Check, ChevronDown, Search, X } from "lucide-react";
import clsx from "clsx";
import { api } from "@/lib/api/client";
import type { TopicListItem } from "@/lib/api/models";
import { AVAILABLE_COURSES, COURSE, COURSE_META, TYPE_COLOR, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";

let topicsOnce: Promise<TopicListItem[]> | null = null;
/** One GET /topics per page load, shared by every picker and tag. */
export function useTopicList(): TopicListItem[] | null {
  const [topics, setTopics] = useState<TopicListItem[] | null>(null);
  useEffect(() => {
    topicsOnce ??= api.topics().catch(() => {
      topicsOnce = null;
      return [];
    });
    let alive = true;
    topicsOnce.then((list) => alive && setTopics(list));
    return () => {
      alive = false;
    };
  }, []);
  return topics;
}

function CourseDot({ courseKey }: { courseKey: TopicListItem["course"] }) {
  const ty = COURSE_META[courseKey]?.types[0];
  return <span className="h-2 w-2 flex-none rounded-full" style={{ background: ty ? TYPE_COLOR[ty] : "#999" }} aria-hidden="true" />;
}

/** Small tag on a post: "Course · Topic" when the slug is a topic, the raw slug otherwise. */
export function TopicTag({ slug }: { slug: string }) {
  const { t } = useI18n();
  const topics = useTopicList();
  const topic = topics?.find((tp) => tp.slug === slug);
  if (!topic) {
    return <span className="rounded bg-stone-100 px-1.5 py-0.5 font-mono text-[11px] text-stone-500">{slug}</span>;
  }
  return (
    <span className="flex items-center gap-1.5 rounded-full bg-stone-100 px-2 py-0.5 text-[11px] text-stone-600">
      <CourseDot courseKey={topic.course} />
      <span className="font-semibold">{courseText(t, COURSE[topic.course]).short}</span>
      <span className="text-stone-400">·</span>
      {topic.title}
    </span>
  );
}

export function TopicPicker({ value, onChange }: { value: string; onChange: (slug: string) => void }) {
  const { t } = useI18n();
  const topics = useTopicList();
  const [open, setOpen] = useState(false);
  const [q, setQ] = useState("");
  const box = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    const close = (e: MouseEvent) => box.current && !box.current.contains(e.target as Node) && setOpen(false);
    const esc = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    document.addEventListener("mousedown", close);
    document.addEventListener("keydown", esc);
    return () => {
      document.removeEventListener("mousedown", close);
      document.removeEventListener("keydown", esc);
    };
  }, [open]);

  const groups = useMemo(() => {
    const needle = q.trim().toLowerCase();
    return AVAILABLE_COURSES.map((course) => {
      const title = courseText(t, course).title;
      const items = (topics ?? []).filter(
        (tp) => tp.course === course.key && (!needle || tp.title.toLowerCase().includes(needle) || title.toLowerCase().includes(needle)),
      );
      return { course, title, items };
    }).filter((g) => g.items.length > 0);
  }, [topics, q, t]);

  const selected = topics?.find((tp) => tp.slug === value);
  const pick = (slug: string) => {
    onChange(slug);
    setOpen(false);
    setQ("");
  };

  return (
    <div ref={box} className="relative mb-3">
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        aria-haspopup="listbox"
        aria-expanded={open}
        className="flex w-full items-center gap-2 rounded-lg border border-stone-200 bg-white px-3 py-2 text-left text-sm outline-none focus:border-brand-400"
      >
        {selected ? (
          <>
            <CourseDot courseKey={selected.course} />
            <span className="min-w-0 flex-1 truncate">
              <span className="font-medium text-stone-800">{selected.title}</span>
              <span className="ml-2 text-xs text-stone-400">{courseText(t, COURSE[selected.course]).title}</span>
            </span>
          </>
        ) : value ? (
          <span className="min-w-0 flex-1 truncate font-mono text-xs text-stone-600">{value}</span>
        ) : (
          <span className="flex-1 text-stone-400">{t("discuss.topicPh")}</span>
        )}
        {value && (
          <span
            role="button"
            tabIndex={0}
            aria-label={t("discuss.topicClear")}
            onClick={(e) => {
              e.stopPropagation();
              onChange("");
            }}
            onKeyDown={(e) => e.key === "Enter" && onChange("")}
            className="rounded p-0.5 text-stone-400 hover:bg-stone-100 hover:text-stone-700"
          >
            <X className="h-3.5 w-3.5" />
          </span>
        )}
        <ChevronDown className={clsx("h-4 w-4 flex-none text-stone-400 transition", open && "rotate-180")} />
      </button>

      {open && (
        <div className="absolute inset-x-0 top-full z-30 mt-1 overflow-hidden rounded-xl border border-stone-200 bg-white shadow-xl">
          <label className="flex items-center gap-2 border-b border-stone-100 px-3 py-2">
            <Search className="h-4 w-4 text-stone-400" aria-hidden="true" />
            <input
              autoFocus
              value={q}
              onChange={(e) => setQ(e.target.value)}
              placeholder={t("discuss.topicSearch")}
              className="w-full bg-transparent text-sm outline-none"
            />
          </label>
          <ul role="listbox" className="max-h-72 overflow-y-auto py-1">
            {value && !selected && (
              <li>
                <button type="button" onClick={() => pick(value)} className="flex w-full items-center gap-2 px-3 py-2 text-left text-sm hover:bg-stone-50">
                  <Check className="h-4 w-4 text-brand-600" />
                  <span className="font-mono text-xs text-stone-600">{value}</span>
                  <span className="ml-auto text-[11px] text-stone-400">{t("discuss.thisProblem")}</span>
                </button>
              </li>
            )}
            {!topics && <li className="px-3 py-3 text-sm text-stone-400">…</li>}
            {topics && groups.length === 0 && <li className="px-3 py-3 text-sm text-stone-400">{t("discuss.topicNone")}</li>}
            {groups.map((g) => (
              <li key={g.course.key}>
                <div className="sticky top-0 flex items-center gap-2 bg-stone-50 px-3 py-1.5 text-[11px] font-bold uppercase tracking-wider text-stone-500">
                  <CourseDot courseKey={g.course.key} /> {g.title}
                </div>
                <ul>
                  {g.items.map((tp, i) => (
                    <li key={tp.slug}>
                      <button
                        type="button"
                        role="option"
                        aria-selected={tp.slug === value}
                        onClick={() => pick(tp.slug)}
                        className={clsx(
                          "flex w-full items-center gap-3 px-3 py-2 text-left text-sm hover:bg-brand-50",
                          tp.slug === value && "bg-brand-50",
                        )}
                      >
                        <span className="w-5 flex-none text-right text-xs tabular-nums text-stone-400">{i + 1}</span>
                        <span className="min-w-0 flex-1">
                          <span className="block truncate font-medium text-stone-800">{tp.title}</span>
                          <span className="block truncate text-[11px] text-stone-400">{g.title}</span>
                        </span>
                        {tp.slug === value && <Check className="h-4 w-4 flex-none text-brand-600" />}
                      </button>
                    </li>
                  ))}
                </ul>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
