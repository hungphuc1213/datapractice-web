// apps/web/src/components/lessons/PromptBlock.tsx
// Text blocks of lessons that are not code: ```prompt, ```prompt-bad, ```prompt-good, ```ai (an assistant's reply) and
// ```formula. Long lines wrap; "Goal:" style labels at the start of a line stand out.
"use client";

import type { ReactNode } from "react";
import clsx from "clsx";
import { useI18n } from "@/lib/i18n";

const KINDS = {
  prompt: { tone: "prompt-neutral", label: "prompt.label" },
  "prompt-bad": { tone: "prompt-bad", label: "prompt.bad" },
  "prompt-good": { tone: "prompt-good", label: "prompt.good" },
  ai: { tone: "prompt-ai", label: "prompt.ai" },
  formula: { tone: "prompt-formula", label: "prompt.formula" },
} as const;

// The parts of a prompt taught in the course, plus the headings used in its examples.
const KEY =
  /^((?:Goal|Context|Rules|Output|Examples|Check|Task|Tables|Database|Note|Categories|Comments|Question|Observed|Suspicion|Expected|Mục tiêu|Bối cảnh|Quy tắc|Đầu ra|Ví dụ|Kiểm tra|Việc cần làm|Các bảng|Các nhãn|Lưu ý|Bình luận|Câu hỏi|Quan sát|Nghi ngờ|Mong đợi):)(.*)$/;

export type PromptKind = keyof typeof KINDS;
export const isPromptKind = (lang: string): lang is PromptKind => lang in KINDS;

export function PromptBlock({ kind, text, copy }: { kind: PromptKind; text: string; copy: ReactNode }) {
  const { t } = useI18n();
  const { tone, label } = KINDS[kind];
  return (
    <div className={clsx("prompt-card not-prose", tone)}>
      <div className="prompt-head">
        <span>{t(label)}</span>
        {kind !== "formula" && kind !== "ai" && kind !== "prompt-bad" && <span className="ml-auto">{copy}</span>}
      </div>
      <div className={clsx("prompt-text", kind === "formula" && "font-semibold", kind === "ai" && /^(SELECT|WITH)\b/.test(text) && "font-mono text-[13px]")}>
        {text.split("\n").map((ln, i) => {
          const m = kind.startsWith("prompt") ? KEY.exec(ln) : null;
          return (
            <div key={i} className="min-h-[1.1em] whitespace-pre-wrap">
              {m ? (
                <>
                  <strong className="prompt-key">{m[1]}</strong>
                  {m[2]}
                </>
              ) : (
                ln
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
