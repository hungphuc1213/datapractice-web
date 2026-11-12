// apps/web/src/components/Markdown.tsx
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

/** Problem statements (authored in problems/<topic>/<slug>/statement.md). Raw HTML is not rendered. */
export function Markdown({ children }: { children: string }) {
  return (
    <div className="prose prose-slate max-w-none text-[14.5px] leading-relaxed prose-headings:font-semibold prose-h1:text-xl prose-h2:text-base prose-h3:text-[15px] prose-code:rounded prose-code:bg-slate-100 prose-code:px-1 prose-code:py-0.5 prose-code:font-mono prose-code:text-[13px] prose-code:font-semibold prose-code:before:content-none prose-code:after:content-none prose-table:text-[13px] prose-th:border prose-th:border-slate-200 prose-th:bg-slate-50 prose-th:px-3 prose-th:py-1.5 prose-td:border prose-td:border-slate-200 prose-td:px-3 prose-td:py-1.5">
      <ReactMarkdown remarkPlugins={[remarkGfm]}>{children}</ReactMarkdown>
    </div>
  );
}
