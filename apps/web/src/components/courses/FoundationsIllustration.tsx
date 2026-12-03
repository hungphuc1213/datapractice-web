// apps/web/src/components/courses/FoundationsIllustration.tsx
// Original illustration for the "Data Foundations" course card: a data -> information -> insight ladder
// and a small pipeline (source -> warehouse -> dashboard). Generic shapes only (no product branding).

const STEPS = [
  { label: "Data", sub: "12, 8, 15, 9", x: 32, w: 116 },
  { label: "Information", sub: "Sales -18% MoM", x: 168, w: 132 },
  { label: "Insight", sub: "Promo ended → act", x: 320, w: 128 },
];

const PIPE = ["Source", "Warehouse", "Dashboard"];

export function FoundationsIllustration({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 280" className={className} role="img" aria-label="Data turning into information and insight">
      <defs>
        <linearGradient id="fdBg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#8054b3" />
          <stop offset="0.55" stopColor="#974c86" />
          <stop offset="1" stopColor="#af445a" />
        </linearGradient>
        <filter id="fdShadow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#2a0f2a" floodOpacity="0.28" />
        </filter>
        <marker id="fdArrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
          <path d="M0 0 L10 5 L0 10 z" fill="#ffffff" />
        </marker>
      </defs>

      <rect width="480" height="280" fill="url(#fdBg)" />
      <circle cx="420" cy="36" r="90" fill="#ffffff" opacity="0.07" />
      <circle cx="40" cy="260" r="110" fill="#ffffff" opacity="0.06" />

      {/* data -> information -> insight */}
      <g fontFamily="ui-sans-serif, system-ui, sans-serif">
        {STEPS.map((s, i) => (
          <g key={s.label} filter="url(#fdShadow)" transform={`translate(${s.x} ${84 - i * 22})`}>
            <rect width={s.w} height="64" rx="12" fill={i === 2 ? "#fff4dc" : "#ffffff"} />
            <text x="14" y="26" fontSize="14" fontWeight="800" fill="#3b2a44">{s.label}</text>
            <text x="14" y="46" fontSize="11" fill="#6b4b7a" fontFamily="ui-monospace, Menlo, monospace">{s.sub}</text>
          </g>
        ))}
        <path d="M150 104 L164 92" stroke="#fff" strokeWidth="2" markerEnd="url(#fdArrow)" />
        <path d="M302 82 L316 70" stroke="#fff" strokeWidth="2" markerEnd="url(#fdArrow)" />
      </g>

      {/* pipeline */}
      <g filter="url(#fdShadow)" transform="translate(32 190)">
        <rect width="416" height="58" rx="12" fill="#1f1530" />
        {PIPE.map((p, i) => (
          <g key={p} transform={`translate(${16 + i * 140} 14)`}>
            <rect width="104" height="30" rx="8" fill="#33244a" />
            <text x="52" y="20" textAnchor="middle" fontSize="11" fill="#e9defa" fontFamily="ui-monospace, Menlo, monospace">
              {p}
            </text>
            {i < PIPE.length - 1 && (
              <path d="M108 15 L132 15" stroke="#b79bff" strokeWidth="2" markerEnd="url(#fdArrow)" />
            )}
          </g>
        ))}
      </g>
    </svg>
  );
}
