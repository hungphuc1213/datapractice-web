// apps/web/src/components/InlineMarkdown.tsx
// Inline Markdown for short texts (quiz prompts / options, audit C2): `code`, **bold** and *italic* only.
// No links, images or HTML: the text is rendered as React text nodes, so it can never run code.
import { Fragment, type ReactNode } from "react";

const TOKEN = /(`[^`\n]+`|\*\*[^*\n]+\*\*|\*[^*\n]+\*)/g;

export function InlineMarkdown({ children }: { children: string }) {
  const lines = children.split("\n");
  return (
    <>
      {lines.map((line, li) => (
        <Fragment key={li}>
          {li > 0 && <br />}
          {renderLine(line)}
        </Fragment>
      ))}
    </>
  );
}

function renderLine(line: string): ReactNode[] {
  return line.split(TOKEN).map((part, i) => {
    if (i % 2 === 0) return part;
    if (part.startsWith("`"))
      return (
        <code key={i} className="rounded bg-brand-50 px-1 py-0.5 font-mono text-[12.5px] font-semibold text-brand-800">
          {part.slice(1, -1)}
        </code>
      );
    if (part.startsWith("**")) return <strong key={i}>{part.slice(2, -2)}</strong>;
    return <em key={i}>{part.slice(1, -1)}</em>;
  });
}
