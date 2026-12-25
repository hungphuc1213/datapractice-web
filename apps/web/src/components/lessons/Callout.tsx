// apps/web/src/components/lessons/Callout.tsx
// The few boxes a lesson needs, written as a quote whose first paragraph is a marker (GitHub style):
//   > [!TRY]
//   >
//   > Any markdown.
// TRY is an exercise, ANSWER stays folded until the learner opens it, WARNING needs a title ("> [!WARNING] Title"),
// HINT is folded too and shows its own title ("> [!HINT] Hint 1"; exercises of AI for Data Analyst).
// Everything else in a lesson is plain text; other quotes stay quotes.
"use client";

import { Children, isValidElement, type ReactNode } from "react";
import { ChevronDown } from "lucide-react";
import { useI18n } from "@/lib/i18n";

const MARK = /^\s*\[!(TRY|ANSWER|WARNING|HINT)\]\s*/;

export function Callout({ children }: { children?: ReactNode }) {
  const { t } = useI18n();
  const parts = Children.toArray(children).filter((c) => c !== "\n");
  const first = parts[0];
  const inner = isValidElement<{ children?: ReactNode }>(first) ? Children.toArray(first.props.children) : [];
  const head = typeof inner[0] === "string" ? inner[0] : "";
  const mark = MARK.exec(head);
  if (!mark) return <blockquote>{children}</blockquote>;

  const body = <div className="callout-body">{parts.slice(1)}</div>;
  const rest = head.slice(mark[0].length);
  if (mark[1] === "ANSWER" || mark[1] === "HINT") {
    return (
      <details className={`callout callout-answer group ${mark[1] === "HINT" ? "callout-hint" : ""}`}>
        <summary>
          {mark[1] === "HINT" ? rest : t("callout.answer")}
          <ChevronDown className="h-4 w-4 transition group-open:rotate-180" aria-hidden="true" />
        </summary>
        {body}
      </details>
    );
  }
  return (
    <div className={`callout ${mark[1] === "TRY" ? "callout-try" : "callout-warning"}`} role="note">
      <p className="callout-title">{mark[1] === "TRY" ? t("callout.try") : [rest, ...inner.slice(1)]}</p>
      {body}
    </div>
  );
}
