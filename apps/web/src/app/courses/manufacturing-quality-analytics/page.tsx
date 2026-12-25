// apps/web/src/app/courses/manufacturing-quality-analytics/page.tsx
// Manufacturing & Quality Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.mfg.available) notFound();
  return <CourseHub course="mfg" />;
}
