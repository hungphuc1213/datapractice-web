// apps/web/src/components/courses/PythonIllustration.tsx
// Original illustration for the "Python For Data Analysis" course card: a notebook cell, a DataFrame and a trend line.

export function PythonIllustration({ className = "" }: { className?: string }) {
  return (
    <svg viewBox="0 0 480 280" className={className} role="img" aria-label="Notebook cell, DataFrame and trend chart">
      <defs>
        <linearGradient id="pyBg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#8054b3" />
          <stop offset="0.55" stopColor="#974c86" />
          <stop offset="1" stopColor="#af445a" />
        </linearGradient>
        <filter id="pyShadow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#2a0f2a" floodOpacity="0.28" />
        </filter>
      </defs>

      <rect width="480" height="280" fill="url(#pyBg)" />
      <circle cx="60" cy="40" r="95" fill="#ffffff" opacity="0.07" />
      <circle cx="440" cy="250" r="110" fill="#ffffff" opacity="0.06" />
      <g opacity="0.1" fill="#fff">
        {Array.from({ length: 10 }, (_, r) =>
          Array.from({ length: 16 }, (_, c) => <circle key={`${r}-${c}`} cx={20 + c * 30} cy={15 + r * 30} r="1.4" />),
        )}
      </g>

      {/* notebook cell */}
      <g filter="url(#pyShadow)" transform="translate(36 40)">
        <rect width="200" height="122" rx="12" fill="#1f1530" />
        <text x="12" y="22" fontFamily="ui-monospace, Menlo, monospace" fontSize="10" fill="#9d8bbd">In [3]:</text>
        <g fontFamily="ui-monospace, SFMono-Regular, Menlo, monospace" fontSize="11">
          <text x="14" y="44"><tspan fill="#ff8fb1">def</tspan><tspan fill="#ffd27a"> solve</tspan><tspan fill="#e9defa">(orders):</tspan></text>
          <text x="26" y="62" fill="#e9defa">out = (orders</text>
          <text x="34" y="78" fill="#e9defa">.<tspan fill="#b79bff">groupby</tspan>(<tspan fill="#8fe3b0">&quot;city&quot;</tspan>)</text>
          <text x="34" y="94" fill="#e9defa">.<tspan fill="#b79bff">agg</tspan>(revenue=(<tspan fill="#8fe3b0">&quot;amount&quot;</tspan>,</text>
          <text x="34" y="110" fill="#8fe3b0">&quot;sum&quot;<tspan fill="#e9defa">)))</tspan></text>
        </g>
      </g>

      {/* DataFrame */}
      <g filter="url(#pyShadow)" transform="translate(256 54)">
        <rect width="186" height="108" rx="10" fill="#ffffff" />
        <rect width="186" height="24" rx="10" fill="#f3e8f5" />
        <rect y="14" width="186" height="10" fill="#f3e8f5" />
        <g fontFamily="ui-monospace, Menlo, monospace" fontSize="10">
          <text x="12" y="16" fill="#6b4b7a" fontWeight="700">city</text>
          <text x="104" y="16" fill="#6b4b7a" fontWeight="700">revenue</text>
          {[
            ["Hanoi", "12,480"],
            ["Da Nang", "8,215"],
            ["Hue", "5,930"],
            ["Can Tho", "4,102"],
          ].map(([c, v], i) => (
            <g key={c}>
              <text x="12" y={42 + i * 19} fill="#3b2a44">{c}</text>
              <text x="104" y={42 + i * 19} fill="#3b2a44">{v}</text>
              {i < 3 && <line x1="10" x2="176" y1={48 + i * 19} y2={48 + i * 19} stroke="#efe6f2" />}
            </g>
          ))}
        </g>
      </g>

      {/* trend chart */}
      <g filter="url(#pyShadow)" transform="translate(96 182)">
        <rect width="300" height="74" rx="12" fill="#ffffff" opacity="0.95" />
        <polyline
          points="16,58 52,50 88,54 124,38 160,42 196,26 232,30 268,14 284,16"
          fill="none"
          stroke="#974c86"
          strokeWidth="3"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
        <polyline points="16,62 284,62" stroke="#efe6f2" strokeWidth="2" />
        {[
          [124, 38],
          [196, 26],
          [268, 14],
        ].map(([x, y]) => (
          <circle key={x} cx={x} cy={y} r="4" fill="#af445a" stroke="#fff" strokeWidth="2" />
        ))}
      </g>
    </svg>
  );
}
