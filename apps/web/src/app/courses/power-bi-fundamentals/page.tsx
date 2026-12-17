// apps/web/src/app/courses/power-bi-fundamentals/page.tsx
// Power BI Fundamentals: lessons, quizzes and problems practised in the browser with DAX and Power Query (CourseHub).
// Not released yet in production (lib/courses.ts `available`): the page answers 404 there.
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.pbi.available) notFound();
  return <CourseHub course="pbi" />;
}
