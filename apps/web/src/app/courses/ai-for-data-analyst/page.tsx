// apps/web/src/app/courses/ai-for-data-analyst/page.tsx
// Power BI Fundamentals: lessons, quizzes and problems practised in the browser with DAX and Power Query (CourseHub).
import { notFound } from "next/navigation";
import { CourseHub } from "@/components/courses/CourseHub";
import { COURSE } from "@/lib/courses";

export default function Page() {
  if (!COURSE.ai.available) notFound();
  return <CourseHub course="ai" />;
}
