// apps/web/src/app/courses/marketing-growth-analytics/page.tsx
// Marketing & Growth Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.mkt.available) notFound();
  return <CourseHub course="mkt" />;
}
