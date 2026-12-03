// apps/web/src/components/discuss/categories.ts
import type { DiscussCategory } from "@/lib/api/models";
import type { Key } from "@/lib/i18n";

export const CATEGORIES: { id: DiscussCategory; label: string; key: Key; badge: string }[] = [
  { id: "announcement", key: "discuss.announcement", label: "Announcements", badge: "bg-brand-100 text-brand-700" },
  { id: "bug", key: "discuss.bug", label: "Bug reports", badge: "bg-rose-100 text-rose-700" },
  { id: "idea", key: "discuss.idea", label: "Ideas", badge: "bg-amber-100 text-amber-700" },
  { id: "problem", key: "discuss.problem", label: "Problem discussion", badge: "bg-sky-100 text-sky-700" },
];

export const CATEGORY = Object.fromEntries(CATEGORIES.map((c) => [c.id, c])) as Record<
  DiscussCategory,
  (typeof CATEGORIES)[number]
>;
