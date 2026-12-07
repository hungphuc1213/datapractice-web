// apps/web/src/components/MdTable.tsx
// Markdown tables (statement schemas, lessons) scroll sideways inside their own box instead of overflowing the
// panel, with a "swipe" hint on phones (UI review 2026-12-07: the Description column was cut at 375px).
"use client";

import type { ComponentPropsWithoutRef } from "react";
import { MoveHorizontal } from "lucide-react";
import { useI18n } from "@/lib/i18n";

// react-markdown also passes its AST `node`: dropped so it never reaches the DOM.
export function MdTable({ node: _node, ...props }: ComponentPropsWithoutRef<"table"> & { node?: unknown }) {
  const { t } = useI18n();
  return (
    <div className="my-4">
      <div className="overflow-x-auto rounded-lg [&>table]:my-0">
        <table {...props} />
      </div>
      <p className="not-prose mt-1 flex items-center gap-1 text-[11px] text-stone-400 sm:hidden">
        <MoveHorizontal className="h-3 w-3" aria-hidden="true" /> {t("table.swipe")}
      </p>
    </div>
  );
}
