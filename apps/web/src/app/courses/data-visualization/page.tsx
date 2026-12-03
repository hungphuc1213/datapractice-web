// apps/web/src/app/courses/data-visualization/page.tsx
// Theory-only course hub (lessons + quizzes), same hub as Data Foundations.
import { FoundationsHub } from "@/components/courses/FoundationsHub";

export default function Page() {
  return <FoundationsHub course="viz" />;
}
