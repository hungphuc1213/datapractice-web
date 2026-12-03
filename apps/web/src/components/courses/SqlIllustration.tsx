// apps/web/src/components/courses/SqlIllustration.tsx
// Original illustration for the "SQL For Data Analysis" course card: a database, a query card and a result chart.

export function SqlIllustration({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 280" className={className} role="img" aria-label="Database, SQL query and chart">
      <defs>
        <linearGradient id="sqlBg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#af445a" />
          <stop offset="0.5" stopColor="#974c86" />
          <stop offset="1" stopColor="#8054b3" />
        </linearGradient>
        <linearGradient id="sqlDb" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0.95" />
          <stop offset="1" stopColor="#f3e8f5" stopOpacity="0.9" />
        </linearGradient>
        <filter id="sqlShadow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#2a0f2a" floodOpacity="0.28" />
        </filter>
      </defs>

      <rect width="480" height="280" fill="url(#sqlBg)" />
      {/* soft background shapes */}
      <circle cx="420" cy="40" r="90" fill="#ffffff" opacity="0.07" />
      <circle cx="40" cy="260" r="110" fill="#ffffff" opacity="0.06" />
      <g opacity="0.12" stroke="#fff" strokeWidth="1">
        {Array.from({ length: 9 }, (_, i) => (
          <line key={`v${i}`} x1={60 + i * 45} y1="0" x2={60 + i * 45} y2="280" />
        ))}
        {Array.from({ length: 6 }, (_, i) => (
          <line key={`h${i}`} x1="0" y1={30 + i * 45} x2="480" y2={30 + i * 45} />
        ))}
      </g>

      {/* database cylinder */}
      <g filter="url(#sqlShadow)" transform="translate(52 70)">
        <path d="M0 18 v104 c0 12 30 22 66 22 s66 -10 66 -22 v-104" fill="url(#sqlDb)" />
        <ellipse cx="66" cy="18" rx="66" ry="18" fill="#ffffff" />
        <path d="M0 54 c0 12 30 22 66 22 s66 -10 66 -22" fill="none" stroke="#c9a6d4" strokeWidth="2" />
        <path d="M0 90 c0 12 30 22 66 22 s66 -10 66 -22" fill="none" stroke="#c9a6d4" strokeWidth="2" />
        <circle cx="110" cy="72" r="4" fill="#af445a" />
        <circle cx="110" cy="108" r="4" fill="#8054b3" />
      </g>

      {/* query card */}
      <g filter="url(#sqlShadow)" transform="translate(190 46)">
        <rect width="170" height="120" rx="12" fill="#1f1530" />
        <circle cx="16" cy="15" r="4" fill="#ff6b81" />
        <circle cx="29" cy="15" r="4" fill="#ffc861" />
        <circle cx="42" cy="15" r="4" fill="#5fd3a0" />
        <g fontFamily="ui-monospace, SFMono-Regular, Menlo, monospace" fontSize="11">
          <text x="14" y="44"><tspan fill="#ff8fb1">SELECT</tspan><tspan fill="#e9defa"> region,</tspan></text>
          <text x="26" y="60" fill="#e9defa"><tspan fill="#b79bff">SUM</tspan>(revenue)</text>
          <text x="14" y="76"><tspan fill="#ff8fb1">FROM</tspan><tspan fill="#e9defa"> sales</tspan></text>
          <text x="14" y="92"><tspan fill="#ff8fb1">GROUP BY</tspan><tspan fill="#e9defa"> 1</tspan></text>
          <text x="14" y="108"><tspan fill="#ff8fb1">ORDER BY</tspan><tspan fill="#e9defa"> 2 </tspan><tspan fill="#ff8fb1">DESC</tspan></text>
        </g>
        <rect x="104" y="100" width="6" height="11" fill="#e9defa">
          <animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite" />
        </rect>
      </g>

      {/* result chart */}
      <g filter="url(#sqlShadow)" transform="translate(300 150)">
        <rect width="140" height="96" rx="12" fill="#ffffff" />
        <rect x="18" y="58" width="16" height="24" rx="3" fill="#e7cfe0" />
        <rect x="42" y="40" width="16" height="42" rx="3" fill="#d39bb8" />
        <rect x="66" y="28" width="16" height="54" rx="3" fill="#af445a" />
        <rect x="90" y="46" width="16" height="36" rx="3" fill="#974c86" />
        <rect x="114" y="18" width="12" height="64" rx="3" fill="#8054b3" />
        <line x1="14" y1="83" x2="128" y2="83" stroke="#e7e5e4" strokeWidth="2" />
      </g>

      {/* check badge */}
      <g filter="url(#sqlShadow)" transform="translate(204 188)">
        <rect width="84" height="34" rx="17" fill="#ffffff" />
        <circle cx="18" cy="17" r="10" fill="#22c55e" />
        <path d="M13 17 l3.5 3.5 l6.5 -7" fill="none" stroke="#fff" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" />
        <text x="34" y="22" fontFamily="ui-sans-serif, system-ui" fontSize="13" fontWeight="700" fill="#166534">
          AC
        </text>
        <text x="56" y="22" fontFamily="ui-sans-serif, system-ui" fontSize="11" fill="#57534e">
          3/3
        </text>
      </g>

      {/* connector */}
      <path d="M184 120 C196 120 192 106 204 106" fill="none" stroke="#fff" strokeOpacity="0.6" strokeWidth="2" strokeDasharray="4 4" />
      <path d="M360 140 C370 140 372 150 372 156" fill="none" stroke="#fff" strokeOpacity="0.6" strokeWidth="2" strokeDasharray="4 4" />
    </svg>
  );
}
