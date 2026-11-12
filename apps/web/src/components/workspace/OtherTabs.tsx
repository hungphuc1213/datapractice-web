// apps/web/src/components/workspace/OtherTabs.tsx
import { Lock, MessagesSquare } from "lucide-react";
import type { ProblemStatus } from "@/lib/api/models";

/** Reference solutions never leave the grader (architecture §8): this tab only gives guidance for now. */
export function SolutionTab({ status }: { status: ProblemStatus }) {
  return (
    <div className="rounded-xl border border-dashed border-slate-300 p-8 text-center">
      <Lock className="mx-auto mb-3 h-6 w-6 text-slate-400" />
      <h3 className="font-semibold">{status === "solved" ? "Nice work, you solved it!" : "Solve it first"}</h3>
      <p className="mx-auto mt-1 max-w-sm text-sm text-slate-500">
        {status === "solved"
          ? "Official solutions and explanations will be published here by your instructor."
          : "Try Run on the sample data, read the error or compare your output with the expected one, then Submit."}
      </p>
    </div>
  );
}

export function DiscussionTab() {
  return (
    <div className="rounded-xl border border-dashed border-slate-300 p-8 text-center">
      <MessagesSquare className="mx-auto mb-3 h-6 w-6 text-slate-400" />
      <h3 className="font-semibold">Discussion is coming soon</h3>
      <p className="mx-auto mt-1 max-w-sm text-sm text-slate-500">Ask your instructor or classmates in the course group for now.</p>
    </div>
  );
}
