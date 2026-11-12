// apps/web/src/components/workspace/QuestionTab.tsx
"use client";

import { useState } from "react";
import { ChevronDown, ChevronRight } from "lucide-react";
import type { ProblemDetail, VisibleData } from "@/lib/api/models";
import { DataTable } from "../DataTable";
import { Markdown } from "../Markdown";
import { ErrorBox, Spinner } from "../ui/States";

const PREVIEW_ROWS = 8;

/** statement.md starts with "# Title" and a "> Topic · Difficulty" line: the header already shows both. */
function stripHeader(md: string): string {
  const lines = md.split(/\r?\n/);
  let i = 0;
  while (i < lines.length && (lines[i].trim() === "" || lines[i].startsWith("# ") || lines[i].startsWith(">"))) i++;
  return lines.slice(i).join("\n");
}

export function QuestionTab({
  problem,
  data,
  dataError,
}: {
  problem: ProblemDetail;
  data: VisibleData | null;
  dataError: string | null;
}) {
  return (
    <div className="space-y-8 pb-10">
      <Markdown>{stripHeader(problem.statement_md)}</Markdown>

      <section>
        <h2 className="mb-1 text-base font-semibold">Sample data</h2>
        <p className="mb-3 text-sm text-slate-500">
          <b>Run</b> uses this data. <b>Submit</b> also grades your query on hidden datasets.
        </p>
        {dataError && <ErrorBox message={dataError} />}
        {!data && !dataError && (
          <div className="flex items-center gap-2 text-sm text-slate-500">
            <Spinner /> Loading sample data…
          </div>
        )}
        {data && (
          <div className="space-y-5">
            {Object.entries(data.tables).map(([name, table]) => (
              <SampleTable key={name} name={name} table={table} />
            ))}
          </div>
        )}
      </section>
    </div>
  );
}

function SampleTable({ name, table }: { name: string; table: VisibleData["tables"][string] }) {
  const [open, setOpen] = useState(true);
  const [all, setAll] = useState(false);
  return (
    <div>
      <button onClick={() => setOpen((o) => !o)} className="mb-2 flex items-center gap-1 text-[15px] font-semibold">
        {open ? <ChevronDown className="h-4 w-4" /> : <ChevronRight className="h-4 w-4" />}
        <code className="rounded bg-slate-100 px-1.5 py-0.5 font-mono text-[13px]">{name}</code>
        <span className="text-sm font-normal text-slate-500">
          {table.rows.length}
          {table.truncated ? "+" : ""} rows
        </span>
      </button>
      {open && (
        <>
          <DataTable data={table} maxRows={all ? undefined : PREVIEW_ROWS} />
          {table.rows.length > PREVIEW_ROWS && (
            <button onClick={() => setAll((a) => !a)} className="mt-1 text-xs font-medium text-brand-600 hover:underline">
              {all ? "Show less" : `Show all ${table.rows.length} rows`}
            </button>
          )}
        </>
      )}
    </div>
  );
}
