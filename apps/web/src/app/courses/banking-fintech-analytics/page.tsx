// apps/web/src/app/courses/banking-fintech-analytics/page.tsx
// Banking & Fintech Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.bank.available) notFound();
  return <CourseHub course="bank" />;
}
