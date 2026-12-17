// apps/web/src/app/problems/[topic]/page.tsx
// Old topic links -> the topic opened inside the course hub.
import { redirect } from "next/navigation";
import { legacySqlHref } from "@/lib/courses";

export default function TopicRedirect({ params }: { params: { topic: string } }) {
  redirect(legacySqlHref(params.topic));
}
