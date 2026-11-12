// apps/web/src/components/DataTable.tsx
import type { TableData } from "@/lib/api/models";

export function DataTable({ data, maxRows }: { data: TableData; maxRows?: number }) {
  const rows = maxRows ? data.rows.slice(0, maxRows) : data.rows;
  const hidden = data.rows.length - rows.length;
  if (data.columns.length === 0) return <p className="text-sm text-slate-500">(no columns)</p>;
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
                (0 rows)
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
        <p className="mt-1 text-xs text-slate-500">
          {hidden > 0 ? `${hidden} more row(s) not shown.` : "Output truncated."}
        </p>
      )}
    </div>
  );
}

/** Column name / type table for a problem's input table. */
export function SchemaTable({ columns }: { columns: Record<string, string> }) {
  return (
    <table className="data-table">
      <thead>
        <tr>
          <th className="min-w-[160px]">Column Name</th>
          <th className="min-w-[90px]">Type</th>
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
