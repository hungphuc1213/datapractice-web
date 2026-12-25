// apps/web/src/components/Markdown.tsx
import { createElement, type ReactNode } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { headingId } from "@/lib/headingId";
import { safeInternalPath, safeUrl } from "@/lib/safeUrl";
import { CodeBlock } from "./CodeBlock";
import { Callout } from "./lessons/Callout";
import { MdTable } from "./MdTable";
import { ZoomImage } from "./ZoomImage";

/**
 * Lesson illustrations (`![caption](/lessons/...svg)`; screenshots .webp open full screen) on a white card, so diagrams stay readable in dark mode.
 * Only images served by this site are shown (no third-party tracking pixels from user or AI text).
 */
function LessonImage({ src, alt }: { src?: string | Blob; alt?: string }) {
  const path = typeof src === "string" ? safeInternalPath(src) : null;
  if (!path) return null;
  return (
    <span className="not-prose my-5 block">
      {path.endsWith(".webp") ? (
        <ZoomImage src={path} alt={alt ?? ""} />
      ) : (
      /* eslint-disable-next-line @next/next/no-img-element -- static SVGs from /public, no optimisation needed */
      <img src={path} alt={alt ?? ""} loading="lazy" className="mx-auto block h-auto w-full max-w-[680px] rounded-2xl bg-white" />
      )}
      {alt ? <span className="mt-2 block text-center text-[12.5px] text-stone-500">{alt}</span> : null}
    </span>
  );
}

function textOf(node: ReactNode): string {
  if (typeof node === "string" || typeof node === "number") return String(node);
  if (Array.isArray(node)) return node.map(textOf).join("");
  if (node && typeof node === "object" && "props" in node) return textOf((node.props as { children?: ReactNode }).children);
  return "";
}

/** Lessons only: headings get an anchor for the table of contents. */
const anchored = (tag: "h2" | "h3") =>
  function Heading({ children }: { children?: ReactNode }) {
    return createElement(tag, { id: headingId(textOf(children)), className: "scroll-mt-24" }, children);
  };
const LESSON = { h2: anchored("h2"), h3: anchored("h3") };

/**
 * Statements, editorials and AI tutor answers. Text only: raw HTML in the source is dropped (skipHtml) and
 * link/image URLs pass safeUrl (no javascript:/data:), so Markdown can never run code.
 */
export function Markdown({ children, lesson = false }: { children: string; lesson?: boolean }) {
  return (
    <div className={`${lesson ? "lesson-prose " : ""}prose prose-stone max-w-none text-[14.5px] leading-relaxed prose-headings:font-semibold prose-h1:text-xl prose-h2:text-base prose-h2:border-l-[3px] prose-h2:border-brand-500 prose-h2:pl-2.5 prose-h3:text-[15px] prose-code:rounded prose-code:bg-brand-50 prose-code:text-brand-800 prose-code:px-1 prose-code:py-0.5 prose-code:font-mono prose-code:text-[13px] prose-code:font-semibold prose-code:before:content-none prose-code:after:content-none prose-table:text-[13px] prose-th:border prose-th:border-stone-200 prose-th:bg-stone-50 prose-th:px-3 prose-th:py-1.5 prose-td:border prose-td:border-stone-200 prose-td:px-3 prose-td:py-1.5 prose-pre:rounded-xl prose-pre:bg-ink-800 prose-pre:pr-20 [&_pre_code]:bg-transparent [&_pre_code]:p-0 [&_pre_code]:font-normal [&_pre_code]:text-stone-100`}>
      <ReactMarkdown remarkPlugins={[remarkGfm]} components={{ pre: CodeBlock, img: LessonImage, table: MdTable, blockquote: Callout, ...(lesson ? LESSON : {}) }} skipHtml urlTransform={safeUrl}>
        {children}
      </ReactMarkdown>
    </div>
  );
}
