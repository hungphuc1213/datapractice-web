// apps/web/src/app/courses/healthcare-analytics/page.tsx
// Healthcare Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.health.available) notFound();
  return <CourseHub course="health" />;
}
