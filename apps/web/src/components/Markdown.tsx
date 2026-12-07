// apps/web/src/components/Markdown.tsx
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { safeInternalPath, safeUrl } from "@/lib/safeUrl";
import { CodeBlock } from "./CodeBlock";
import { MdTable } from "./MdTable";

/**
 * Lesson illustrations (`![caption](/lessons/...svg)`) on a white card, so diagrams stay readable in dark mode.
 * Only images served by this site are shown (no third-party tracking pixels from user or AI text).
 */
function LessonImage({ src, alt }: { src?: string | Blob; alt?: string }) {
  const path = typeof src === "string" ? safeInternalPath(src) : null;
  if (!path) return null;
  return (
    <span className="not-prose my-5 block">
      {/* eslint-disable-next-line @next/next/no-img-element -- static SVGs from /public, no optimisation needed */}
      <img src={path} alt={alt ?? ""} loading="lazy" className="mx-auto block h-auto w-full max-w-[680px] rounded-2xl bg-white" />
      {alt ? <span className="mt-2 block text-center text-[12.5px] text-stone-500">{alt}</span> : null}
    </span>
  );
}

/**
 * Statements, editorials and AI tutor answers. Text only: raw HTML in the source is dropped (skipHtml) and
 * link/image URLs pass safeUrl (no javascript:/data:), so Markdown can never run code.
 */
export function Markdown({ children }: { children: string }) {
  return (
    <div className="prose prose-stone max-w-none text-[14.5px] leading-relaxed prose-headings:font-semibold prose-h1:text-xl prose-h2:text-base prose-h2:border-l-[3px] prose-h2:border-brand-500 prose-h2:pl-2.5 prose-h3:text-[15px] prose-code:rounded prose-code:bg-brand-50 prose-code:text-brand-800 prose-code:px-1 prose-code:py-0.5 prose-code:font-mono prose-code:text-[13px] prose-code:font-semibold prose-code:before:content-none prose-code:after:content-none prose-table:text-[13px] prose-th:border prose-th:border-stone-200 prose-th:bg-stone-50 prose-th:px-3 prose-th:py-1.5 prose-td:border prose-td:border-stone-200 prose-td:px-3 prose-td:py-1.5 prose-pre:rounded-xl prose-pre:bg-ink-800 prose-pre:pr-20 [&_pre_code]:bg-transparent [&_pre_code]:p-0 [&_pre_code]:font-normal [&_pre_code]:text-stone-100">
      <ReactMarkdown remarkPlugins={[remarkGfm]} components={{ pre: CodeBlock, img: LessonImage, table: MdTable }} skipHtml urlTransform={safeUrl}>
        {children}
      </ReactMarkdown>
    </div>
  );
}
