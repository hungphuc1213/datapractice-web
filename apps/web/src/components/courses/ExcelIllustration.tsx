// apps/web/src/components/courses/ExcelIllustration.tsx
// Original illustration for the "Excel For Data Analysis" course card: a formula bar, a small grid with
// highlighted answer cells and a KPI bar chart. Generic spreadsheet shapes only (no product branding).

const ROWS: [string, string, string][] = [
  ["Books", "12,480", "38%"],
  ["Toys", "8,215", "25%"],
  ["Games", "6,930", "21%"],
  ["Music", "5,102", "16%"],
];

export function ExcelIllustration({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 280" className={className} role="img" aria-label="Spreadsheet with a formula bar and a KPI chart">
      <defs>
        <linearGradient id="xlBg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#8054b3" />
          <stop offset="0.55" stopColor="#974c86" />
          <stop offset="1" stopColor="#af445a" />
        </linearGradient>
        <filter id="xlShadow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#2a0f2a" floodOpacity="0.28" />
        </filter>
      </defs>

      <rect width="480" height="280" fill="url(#xlBg)" />
      <circle cx="420" cy="36" r="90" fill="#ffffff" opacity="0.07" />
      <circle cx="40" cy="260" r="110" fill="#ffffff" opacity="0.06" />
      <g opacity="0.1" stroke="#fff">
        {Array.from({ length: 9 }, (_, i) => (
          <line key={`h${i}`} x1="0" x2="480" y1={i * 32} y2={i * 32} strokeWidth="0.6" />
        ))}
        {Array.from({ length: 16 }, (_, i) => (
          <line key={`v${i}`} y1="0" y2="280" x1={i * 32} x2={i * 32} strokeWidth="0.6" />
        ))}
      </g>

      {/* formula bar */}
      <g filter="url(#xlShadow)" transform="translate(32 28)">
        <rect width="416" height="34" rx="10" fill="#1f1530" />
        <rect x="8" y="7" width="38" height="20" rx="5" fill="#33244a" />
        <text x="27" y="21" textAnchor="middle" fontFamily="ui-monospace, Menlo, monospace" fontSize="10" fill="#c9b6ea">B2</text>
        <text x="58" y="21" fontFamily="ui-monospace, Menlo, monospace" fontSize="11" fontStyle="italic" fill="#9d8bbd">fx</text>
        <text x="78" y="21" fontFamily="ui-monospace, SFMono-Regular, Menlo, monospace" fontSize="11">
          <tspan fill="#e9defa">=</tspan>
          <tspan fill="#b79bff">SUMIFS</tspan>
          <tspan fill="#e9defa">(orders!D:D, orders!C:C, </tspan>
          <tspan fill="#ffd27a">A2</tspan>
          <tspan fill="#e9defa">)</tspan>
        </text>
      </g>

      {/* grid */}
      <g filter="url(#xlShadow)" transform="translate(32 78)">
        <rect width="236" height="140" rx="10" fill="#ffffff" />
        <rect width="236" height="24" rx="10" fill="#f3e8f5" />
        <rect y="14" width="236" height="10" fill="#f3e8f5" />
        <g fontFamily="ui-monospace, Menlo, monospace" fontSize="10">
          <text x="12" y="16" fill="#6b4b7a" fontWeight="700">category</text>
          <text x="96" y="16" fill="#6b4b7a" fontWeight="700">revenue</text>
          <text x="172" y="16" fill="#6b4b7a" fontWeight="700">share</text>
          {ROWS.map(([cat, rev, share], i) => (
            <g key={cat}>
              <rect x="88" y={30 + i * 27} width="140" height="22" rx="4" fill="#fff4dc" />
              {i === 0 && <rect x="88" y="30" width="72" height="22" rx="4" fill="none" stroke="#974c86" strokeWidth="2" />}
              <text x="12" y={45 + i * 27} fill="#3b2a44">{cat}</text>
              <text x="152" y={45 + i * 27} textAnchor="end" fill="#3b2a44">{rev}</text>
              <text x="220" y={45 + i * 27} textAnchor="end" fill="#3b2a44">{share}</text>
            </g>
          ))}
        </g>
      </g>

      {/* KPI chart */}
      <g filter="url(#xlShadow)" transform="translate(284 78)">
        <rect width="164" height="140" rx="12" fill="#ffffff" opacity="0.96" />
        <text x="14" y="22" fontFamily="ui-sans-serif, system-ui" fontSize="11" fontWeight="700" fill="#6b4b7a">Revenue share</text>
        {[96, 64, 54, 40].map((h, i) => (
          <rect key={i} x={20 + i * 34} y={124 - h} width="22" height={h} rx="4" fill={i === 0 ? "#974c86" : "#d9c3e3"} />
        ))}
        <line x1="12" x2="152" y1="125" y2="125" stroke="#efe6f2" strokeWidth="2" />
      </g>

      {/* check badge */}
      <g transform="translate(212 236)">
        <rect width="128" height="28" rx="14" fill="#ffffff" opacity="0.95" />
        <circle cx="16" cy="14" r="8" fill="#2f9e6e" />
        <path d="M12 14.5 l3 3 l5 -6" fill="none" stroke="#fff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
        <text x="32" y="18" fontFamily="ui-sans-serif, system-ui" fontSize="11" fontWeight="600" fill="#3b2a44">4/4 tests passed</text>
      </g>
    </svg>
  );
}
