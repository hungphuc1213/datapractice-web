// apps/web/src/components/workspace/QuestionTab.tsx
"use client";

import { useState } from "react";
import { ChevronDown, ChevronRight } from "lucide-react";
import type { ProblemDetail, VisibleData } from "@/lib/api/models";
import { DataTable } from "../DataTable";
import { Markdown } from "../Markdown";
import { ErrorBox, Spinner } from "../ui/States";
import { TheoryLink } from "./TheoryLink";
import { useI18n, type Key } from "@/lib/i18n";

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
  const { t } = useI18n();
  const tables = Object.keys(problem.tables_schema ?? {});
  return (
    <div className="space-y-8 pb-10">
      {problem.topic.course === "ai" && (
        <section className="rounded-xl border border-brand-200 bg-brand-50/60 p-4 text-sm text-stone-700">
          <Markdown>{t("q.aiHow")}</Markdown>
        </section>
      )}

      <Markdown>{stripHeader(problem.statement_md)}</Markdown>

      <TheoryLink problem={problem} />

      {problem.type === "excel" && (
        <section className="rounded-xl border border-amber-200 bg-amber-50/60 p-4 text-sm text-stone-700">
          <Markdown>{t("q.excelHow")}</Markdown>
        </section>
      )}

      {problem.type === "pbi" && (
        <section className="rounded-xl border border-teal-200 bg-teal-50/60 p-4 text-sm text-stone-700">
          <Markdown>{t(problem.checker_public?.pbi?.mode === "pq" ? "q.pqHow" : "q.daxHow")}</Markdown>
        </section>
      )}

      {problem.type === "git" && (
        <section className="rounded-xl border border-orange-200 bg-orange-50/60 p-4 text-sm text-stone-700">
          <Markdown>{t("q.gitHow")}</Markdown>
        </section>
      )}

      {problem.checker_public?.function && (
        <section className="rounded-xl border border-stone-200 bg-stone-50 p-4">
          <p className="mb-2 text-sm text-stone-600">{t("q.signatureFn")}</p>
          <pre className="overflow-x-auto rounded-lg bg-ink-800 px-3 py-2 font-mono text-[13px] text-stone-100">
            {`def ${problem.checker_public.function.entry}(${Object.keys(problem.checker_public.function.args).join(", ")}):\n    ...\n    return ...`}
          </pre>
          <ul className="mt-2 space-y-0.5 text-[13px] text-stone-600">
            {Object.entries(problem.checker_public.function.args).map(([name, kind]) => (
              <li key={name}>
                <code className="font-mono font-semibold text-stone-800">{name}</code> — {t(`argkind.${kind}` as Key)}
              </li>
            ))}
          </ul>
        </section>
      )}

      {problem.type === "python" && !problem.checker_public?.function && tables.length > 0 && (
        <section className="rounded-xl border border-stone-200 bg-stone-50 p-4">
          <p className="mb-2 text-sm text-stone-600">{t("q.signature")}</p>
          <pre className="overflow-x-auto rounded-lg bg-ink-800 px-3 py-2 font-mono text-[13px] text-stone-100">
            {`def solve(${tables.join(", ")}):\n    ...\n    return result  # pandas.DataFrame`}
          </pre>
        </section>
      )}

      <section>
        <h2 className="mb-1 text-base font-semibold">{t("q.sample")}</h2>
        <p className="mb-3 text-sm text-stone-500">
          <b>{t("ws.run")}</b> {t("q.runUses")} <b>{t("ws.submit")}</b> {t(problem.type === "excel" ? "q.submitAlsoExcel" : "q.submitAlso")}
        </p>
        {dataError && <ErrorBox message={dataError} />}
        {!data && !dataError && (
          <div className="flex items-center gap-2 text-sm text-stone-500">
            <Spinner /> {t("q.loading")}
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
  const { t } = useI18n();
  const [open, setOpen] = useState(true);
  const [all, setAll] = useState(false);
  return (
    <div>
      <button onClick={() => setOpen((o) => !o)} className="mb-2 flex items-center gap-1 text-[15px] font-semibold">
        {open ? <ChevronDown className="h-4 w-4" /> : <ChevronRight className="h-4 w-4" />}
        <code className="rounded bg-stone-100 px-1.5 py-0.5 font-mono text-[13px]">{name}</code>
        <span className="text-sm font-normal text-stone-500">
          {table.rows.length}
          {table.truncated ? "+" : ""} {t("q.rows")}
        </span>
      </button>
      {open && (
        <>
          <DataTable data={table} maxRows={all ? undefined : PREVIEW_ROWS} />
          {table.rows.length > PREVIEW_ROWS && (
            <button onClick={() => setAll((a) => !a)} className="mt-1 text-xs font-medium text-brand-600 hover:underline">
              {all ? t("q.showLess") : t("q.showAll", { n: table.rows.length })}
            </button>
          )}
        </>
      )}
    </div>
  );
}
