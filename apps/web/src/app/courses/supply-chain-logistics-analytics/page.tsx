// apps/web/src/app/courses/supply-chain-logistics-analytics/page.tsx
// Supply Chain & Logistics Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.scm.available) notFound();
  return <CourseHub course="scm" />;
}
