// apps/web/src/app/courses/ecommerce-retail-analytics/page.tsx
// E-commerce & Retail Analytics: domain knowledge, with sql, python and excel problems (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.ecom.available) notFound();
  return <CourseHub course="ecom" />;
}
