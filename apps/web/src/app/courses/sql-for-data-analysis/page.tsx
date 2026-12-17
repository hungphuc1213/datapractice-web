// apps/web/src/app/courses/sql-for-data-analysis/page.tsx
// SQL for Data Analysis was split into SQL Fundamentals and Intermediate SQL (owner decision 2026-12-17).
// Old links keep working: a link to one of the moved topics opens Intermediate SQL, anything else SQL Fundamentals.
import { redirect } from "next/navigation";
import { legacySqlHref } from "@/lib/courses";

export default function OldSqlCoursePage({ searchParams }: { searchParams: { topic?: string } }) {
  redirect(legacySqlHref(searchParams.topic ?? null));
}
