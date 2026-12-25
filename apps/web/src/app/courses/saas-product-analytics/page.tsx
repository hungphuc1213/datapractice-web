// apps/web/src/app/courses/saas-product-analytics/page.tsx
// SaaS & Product Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.saas.available) notFound();
  return <CourseHub course="saas" />;
}
