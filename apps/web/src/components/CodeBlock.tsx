// apps/web/src/components/CodeBlock.tsx
"use client";

import { isValidElement, useRef, useState, type ComponentPropsWithoutRef, type ReactNode } from "react";
import { Check, Copy } from "lucide-react";
import { useI18n } from "@/lib/i18n";
import { highlight } from "@/lib/highlight";
import { PromptBlock, isPromptKind } from "./lessons/PromptBlock";
import { TableJoinDiagram } from "./lessons/TableJoinDiagram";

/**
 * <pre> of rendered markdown with a "Copy" button (lessons, statements, editorials); ```tablejoin -> diagram.
 * ```sql / ```python / ```bash are syntax-coloured by lib/highlight.ts (classes tok-* in globals.css).
 */
export function CodeBlock({ children, ...rest }: ComponentPropsWithoutRef<"pre"> & { node?: unknown }) {
  const { t } = useI18n();
  const ref = useRef<HTMLPreElement>(null);
  const plain = useRef(""); // text of a prompt block (it has no <pre>)
  const [copied, setCopied] = useState(false);
  const { node: _node, ...preProps } = rest;

  async function copy() {
    const text = ref.current?.innerText.replace(/\n$/, "") ?? plain.current;
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      // Fallback for non-secure origins (http on a LAN IP): a hidden textarea.
      const area = document.createElement("textarea");
      area.value = text;
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      document.execCommand("copy");
      area.remove();
    }
    setCopied(true);
    window.setTimeout(() => setCopied(false), 1500);
  }

  // ```tablejoin blocks in lessons render as a PK / FK diagram instead of code.
  const code = isValidElement<{ className?: string; children?: ReactNode }>(children) ? children.props : null;
  if (code?.className?.includes("language-tablejoin")) {
    return <TableJoinDiagram src={String(code.children ?? "").replace(/\n$/, "")} />;
  }

  const lang = /language-([\w-]+)/.exec(code?.className ?? "")?.[1] ?? "";
  const source = typeof code?.children === "string" ? code.children : Array.isArray(code?.children) && code.children.every((c) => typeof c === "string") ? code.children.join("") : null;
  if (source !== null && isPromptKind(lang)) {
    plain.current = source.replace(/\n$/, "");
    const button = (
      <button type="button" onClick={copy} className="flex items-center gap-1 rounded-md px-2 py-0.5 text-[11px] font-semibold text-stone-600 ring-1 ring-stone-300 transition hover:bg-stone-100" aria-label={t("code.copy")}>
        {copied ? <Check className="h-3 w-3 text-emerald-600" /> : <Copy className="h-3 w-3" />}
        {copied ? t("code.copied") : t("code.copy")}
      </button>
    );
    return <PromptBlock kind={lang} text={plain.current} copy={button} />;
  }
  const tokens = source !== null && lang ? highlight(source.replace(/\n$/, ""), lang) : null;
  const body = tokens ? (
    <code className={code?.className}>
      {tokens.map((tk, i) => (tk.kind === "plain" ? tk.text : <span key={i} className={`tok-${tk.kind}`}>{tk.text}</span>))}
    </code>
  ) : (
    children
  );

  return (
    <div className="group/code relative">
      <button
        type="button"
        onClick={copy}
        className="not-prose absolute right-2 top-2 z-10 flex items-center gap-1 rounded-md bg-white/10 px-2 py-1 text-[11px] font-semibold text-stone-200 opacity-80 ring-1 ring-white/15 transition hover:bg-white/20 hover:opacity-100"
        aria-label={t("code.copy")}
      >
        {copied ? <Check className="h-3.5 w-3.5 text-emerald-300" /> : <Copy className="h-3.5 w-3.5" />}
        {copied ? t("code.copied") : t("code.copy")}
      </button>
      <pre ref={ref} {...preProps}>
        {body}
      </pre>
    </div>
  );
}
