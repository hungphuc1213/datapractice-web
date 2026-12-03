// apps/web/src/components/courses/StatsIllustration.tsx
// Original illustration for the "Statistics For Data Analysis" course card: a histogram with a normal curve,
// a mean / median marker, a confidence interval bar and a small scatter with a regression line.

const BARS = [8, 18, 34, 52, 66, 58, 40, 24, 12, 6];
const POINTS: [number, number][] = [
  [12, 78], [24, 70], [30, 72], [42, 58], [50, 60], [58, 46], [70, 44], [78, 34], [90, 30], [100, 20],
];

export function StatsIllustration({ className = "" }: { className?: string }) {
  const curve = Array.from({ length: 41 }, (_, i) => {
    const x = i / 40;
    const y = Math.exp(-((x - 0.45) ** 2) / (2 * 0.16 ** 2));
    return `${i === 0 ? "M" : "L"}${(24 + x * 220).toFixed(1)} ${(176 - y * 112).toFixed(1)}`;
  }).join(" ");
  return (
    <svg viewBox="0 0 480 280" className={className} role="img" aria-label="Histogram with a normal curve and a scatter plot">
      <defs>
        <linearGradient id="stBg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#8054b3" />
          <stop offset="0.55" stopColor="#974c86" />
          <stop offset="1" stopColor="#af445a" />
        </linearGradient>
        <filter id="stShadow" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#2a0f2a" floodOpacity="0.28" />
        </filter>
      </defs>

      <rect width="480" height="280" fill="url(#stBg)" />
      <circle cx="420" cy="36" r="90" fill="#ffffff" opacity="0.07" />
      <circle cx="40" cy="260" r="110" fill="#ffffff" opacity="0.06" />

      {/* histogram + normal curve */}
      <g filter="url(#stShadow)" transform="translate(28 36)">
        <rect width="268" height="208" rx="14" fill="#ffffff" />
        {BARS.map((h, i) => (
          <rect key={i} x={24 + i * 22} y={176 - h * 1.6} width="18" height={h * 1.6} rx="3" fill="#e9d8f3" />
        ))}
        <path d={curve} fill="none" stroke="#974c86" strokeWidth="2.5" />
        <line x1="123" x2="123" y1="52" y2="180" stroke="#af445a" strokeWidth="2" strokeDasharray="5 4" />
        <text x="128" y="62" fontSize="11" fontFamily="ui-monospace, Menlo, monospace" fill="#6b4b7a">mean</text>
        <line x1="24" x2="244" y1="180" y2="180" stroke="#cbb8d6" />
        {/* 95% CI bar */}
        <g transform="translate(70 194)">
          <line x1="0" x2="106" y1="0" y2="0" stroke="#3b2a44" strokeWidth="2" />
          <line x1="0" x2="0" y1="-5" y2="5" stroke="#3b2a44" strokeWidth="2" />
          <line x1="106" x2="106" y1="-5" y2="5" stroke="#3b2a44" strokeWidth="2" />
          <circle cx="53" cy="0" r="4" fill="#af445a" />
        </g>
      </g>

      {/* scatter + regression */}
      <g filter="url(#stShadow)" transform="translate(316 64)">
        <rect width="136" height="152" rx="14" fill="#1f1530" />
        <g transform="translate(14 24)">
          {POINTS.map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r="3.5" fill="#c9b6ea" />
          ))}
          <line x1="6" x2="106" y1="82" y2="18" stroke="#ffd27a" strokeWidth="2" />
        </g>
        <text x="68" y="138" textAnchor="middle" fontSize="11" fontFamily="ui-monospace, Menlo, monospace" fill="#e9defa">
          r = 0.97
        </text>
      </g>
    </svg>
  );
}
