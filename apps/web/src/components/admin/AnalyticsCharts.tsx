// apps/web/src/components/admin/AnalyticsCharts.tsx
// Hand-drawn SVG charts for the admin analytics page (owner request 2026-12-15): no gridlines, brand colors
// (--viz-* in globals.css), one y-scale per chart, a baseline only, and a crosshair + tooltip on hover.
"use client";

import { useEffect, useMemo, useRef, useState } from "react";

export interface Series {
  key: string;
  label: string;
  color: string; // CSS color, usually var(--viz-1) / var(--viz-2)
  kind: "line" | "bar";
}

export interface Point {
  label: string; // x label (already formatted)
  long: string; // tooltip title
  values: Record<string, number>;
}

function useWidth<T extends HTMLElement>(fallback = 640) {
  const ref = useRef<T>(null);
  const [width, setWidth] = useState(fallback);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const ro = new ResizeObserver(([entry]) => setWidth(Math.max(240, Math.floor(entry.contentRect.width))));
    ro.observe(el);
    return () => ro.disconnect();
  }, []);
  return [ref, width] as const;
}

/** Round the top of the y-range to a readable number (1, 2, 5 × 10^n). */
function niceMax(v: number) {
  if (v <= 4) return 4;
  const p = 10 ** Math.floor(Math.log10(v));
  for (const m of [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]) if (m * p >= v) return m * p;
  return 10 * p;
}

export function TrendChart({
  data,
  series,
  height = 220,
  locale,
  selected = null,
  onSelect,
}: {
  data: Point[];
  series: Series[];
  height?: number;
  locale: string;
  selected?: number | null; // highlighted bucket (cross-filter)
  onSelect?: (i: number) => void;
}) {
  const [ref, width] = useWidth<HTMLDivElement>();
  const [hover, setHover] = useState<number | null>(null);
  const pad = { top: 18, right: 12, bottom: 26, left: 34 };
  const w = width - pad.left - pad.right;
  const h = height - pad.top - pad.bottom;
  const max = useMemo(() => niceMax(Math.max(1, ...data.flatMap((d) => series.map((s) => d.values[s.key] ?? 0)))), [data, series]);
  const n = Math.max(1, data.length);
  const step = w / n;
  const x = (i: number) => pad.left + step * i + step / 2;
  const y = (v: number) => pad.top + h - (v / max) * h;
  const bars = series.filter((s) => s.kind === "bar");
  const barW = Math.max(2, Math.min(28, (step * 0.7) / Math.max(1, bars.length)) - 2);
  const fmt = (v: number) => v.toLocaleString(locale);
  // A few x labels only: first, last and evenly spaced ones that fit.
  const every = Math.max(1, Math.ceil(n / Math.max(2, Math.floor(w / 70))));

  return (
    <div ref={ref} className="relative w-full select-none">
      <svg width={width} height={height} role="img" className="block overflow-visible">
        {/* y: top value and zero only, no gridlines */}
        <text x={pad.left - 8} y={pad.top + 4} textAnchor="end" fontSize="11" fill="var(--viz-text)">
          {fmt(max)}
        </text>
        <text x={pad.left - 8} y={pad.top + h + 4} textAnchor="end" fontSize="11" fill="var(--viz-text)">
          0
        </text>
        <line x1={pad.left} x2={pad.left + w} y1={pad.top + h + 0.5} y2={pad.top + h + 0.5} stroke="var(--viz-axis)" />
        {selected !== null && selected >= 0 && selected < n && (
          <rect x={pad.left + step * selected} y={pad.top} width={step} height={h} fill="var(--viz-track)" rx={4} />
        )}
        {hover !== null && (
          <line x1={x(hover)} x2={x(hover)} y1={pad.top} y2={pad.top + h} stroke="var(--viz-axis)" strokeDasharray="3 3" />
        )}
        {bars.map((s, bi) =>
          data.map((d, i) => {
            const v = d.values[s.key] ?? 0;
            if (!v) return null;
            const bx = x(i) - (bars.length * (barW + 2)) / 2 + bi * (barW + 2) + 1;
            const top = y(v);
            const bh = pad.top + h - top;
            const r = Math.min(3, barW / 2, bh);
            return (
              <path
                key={`${s.key}-${i}`}
                d={`M${bx},${pad.top + h} V${top + r} Q${bx},${top} ${bx + r},${top} H${bx + barW - r} Q${bx + barW},${top} ${bx + barW},${top + r} V${pad.top + h} Z`}
                fill={s.color}
                opacity={selected !== null ? (selected === i ? 1 : 0.35) : hover === null || hover === i ? 1 : 0.55}
              />
            );
          }),
        )}
        {series
          .filter((s) => s.kind === "line")
          .map((s) => {
            const pts = data.map((d, i) => `${x(i).toFixed(1)},${y(d.values[s.key] ?? 0).toFixed(1)}`);
            return (
              <g key={s.key}>
                <polyline points={pts.join(" ")} fill="none" stroke={s.color} strokeWidth={2} strokeLinejoin="round" strokeLinecap="round" />
                {n <= 31 &&
                  data.map((d, i) =>
                    (d.values[s.key] ?? 0) > 0 || hover === i ? (
                      <circle key={i} cx={x(i)} cy={y(d.values[s.key] ?? 0)} r={hover === i ? 4.5 : 2.5} fill={s.color} stroke="#fff" strokeWidth={hover === i ? 2 : 0} />
                    ) : null,
                  )}
                {n > 31 && hover !== null && (
                  <circle cx={x(hover)} cy={y(data[hover].values[s.key] ?? 0)} r={4.5} fill={s.color} stroke="#fff" strokeWidth={2} />
                )}
              </g>
            );
          })}
        {data.map((d, i) =>
          // every Nth label, plus the last one; drop a label that would touch the last
          i === n - 1 || (i % every === 0 && n - 1 - i >= every * 0.7) ? (
            <text key={`x-${i}`} x={x(i)} y={height - 6} textAnchor="middle" fontSize="11" fill="var(--viz-text)">
              {d.label}
            </text>
          ) : null,
        )}
        {/* hit areas wider than the marks */}
        {data.map((_, i) => (
          <rect
            key={`hit-${i}`}
            x={pad.left + step * i}
            y={pad.top}
            width={step}
            height={h}
            fill="transparent"
            className={onSelect ? "cursor-pointer" : undefined}
            onMouseEnter={() => setHover(i)}
            onMouseLeave={() => setHover(null)}
            onClick={() => onSelect?.(i)}
          />
        ))}
      </svg>
      {hover !== null && data[hover] && (
        <div
          className="pointer-events-none absolute z-10 min-w-[150px] rounded-xl border border-stone-200 bg-white px-3 py-2 text-xs shadow-lg"
          style={{ left: Math.min(Math.max(x(hover) - 75, 0), width - 160), top: 0 }}
        >
          <div className="mb-1 font-semibold text-stone-800">{data[hover].long}</div>
          {series.map((s) => (
            <div key={s.key} className="flex items-center justify-between gap-4 text-stone-600">
              <span className="flex items-center gap-1.5">
                <span className="inline-block h-2 w-2 rounded-full" style={{ background: s.color }} />
                {s.label}
              </span>
              <b className="tabular-nums text-stone-900">{fmt(data[hover].values[s.key] ?? 0)}</b>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export function Legend({ series }: { series: Series[] }) {
  return (
    <div className="flex flex-wrap items-center gap-4 text-xs text-stone-600">
      {series.map((s) => (
        <span key={s.key} className="flex items-center gap-1.5">
          {s.kind === "line" ? (
            <span className="inline-block h-0.5 w-4 rounded" style={{ background: s.color }} />
          ) : (
            <span className="inline-block h-2.5 w-2.5 rounded-sm" style={{ background: s.color }} />
          )}
          {s.label}
        </span>
      ))}
    </div>
  );
}
