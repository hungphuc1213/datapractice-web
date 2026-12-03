// apps/web/src/app/problems/page.tsx
// The problem list now lives inside its course: keep old links (and ?topic=) working.
import { redirect } from "next/navigation";
import { courseHref, SQL_COURSE } from "@/lib/courses";

export default function ProblemsRedirect({ searchParams }: { searchParams: { topic?: string } }) {
  redirect(courseHref(SQL_COURSE, searchParams.topic));
}
