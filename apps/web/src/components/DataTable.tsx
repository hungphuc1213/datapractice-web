// apps/web/src/components/DataTable.tsx
"use client";

import type { TableData } from "@/lib/api/models";
import { useI18n } from "@/lib/i18n";

export function DataTable({ data, maxRows }: { data: TableData; maxRows?: number }) {
  const { t } = useI18n();
  const rows = maxRows ? data.rows.slice(0, maxRows) : data.rows;
  const hidden = data.rows.length - rows.length;
  if (data.columns.length === 0) return <p className="text-sm text-stone-500">{t("table.noColumns")}</p>;
  return (
    <div className="max-w-full overflow-x-auto scroll-thin">
      <table className="data-table">
        <thead>
          <tr>
            {data.columns.map((c, i) => (
              <th key={`${c}-${i}`}>{c}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.length === 0 ? (
            <tr>
              <td colSpan={data.columns.length} className="null">
                {t("table.zeroRows")}
              </td>
            </tr>
          ) : (
            rows.map((row, r) => (
              <tr key={r}>
                {row.map((cell, c) =>
                  cell === null ? (
                    <td key={c} className="null">
                      NULL
                    </td>
                  ) : (
                    <td key={c}>{String(cell)}</td>
                  ),
                )}
              </tr>
            ))
          )}
        </tbody>
      </table>
      {(hidden > 0 || data.truncated) && (
        <p className="mt-1 text-xs text-stone-500">
          {hidden > 0 ? t("table.more", { n: hidden }) : t("table.truncated")}
        </p>
      )}
    </div>
  );
}

/** Column name / type table for a problem's input table. */
export function SchemaTable({ columns }: { columns: Record<string, string> }) {
  const { t } = useI18n();
  return (
    <table className="data-table">
      <thead>
        <tr>
          <th className="min-w-[160px]">{t("table.column")}</th>
          <th className="min-w-[90px]">{t("table.type")}</th>
        </tr>
      </thead>
      <tbody>
        {Object.entries(columns).map(([name, type]) => (
          <tr key={name}>
            <td className="!font-sans">{name}</td>
            <td className="!font-sans lowercase">{type}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
