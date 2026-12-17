// apps/web/src/app/problems/page.tsx
// The problem list now lives inside its course: keep old links (and ?topic=) working.
import { redirect } from "next/navigation";
import { legacySqlHref } from "@/lib/courses";

export default function ProblemsRedirect({ searchParams }: { searchParams: { topic?: string } }) {
  redirect(legacySqlHref(searchParams.topic));
}
