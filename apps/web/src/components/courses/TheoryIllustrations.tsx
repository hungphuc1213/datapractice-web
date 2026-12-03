// apps/web/src/components/courses/TheoryIllustrations.tsx
// Original course-card illustrations: Data Visualization (a slide with a tagline, a highlighted bar chart and
// supporting bullets), Critical Thinking & Problem Solving (an issue tree), Python for Beginner / Intermediate,
// KPI Metrics (a scorecard) and Data Storytelling (three slides).

function Frame({ id, label, children }: { id: string; label: string; children: React.ReactNode }) {
  return (
    <svg viewBox="0 0 480 280" className="h-full w-full" role="img" aria-label={label}>
      <defs>
        <linearGradient id={`${id}Bg`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#8054b3" />
          <stop offset="0.55" stopColor="#974c86" />
          <stop offset="1" stopColor="#af445a" />
        </linearGradient>
        <filter id={`${id}Shadow`} x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="6" stdDeviation="8" floodColor="#2a0f2a" floodOpacity="0.28" />
        </filter>
      </defs>
      <rect width="480" height="280" fill={`url(#${id}Bg)`} />
      <circle cx="420" cy="36" r="90" fill="#ffffff" opacity="0.07" />
      <circle cx="40" cy="260" r="110" fill="#ffffff" opacity="0.06" />
      {children}
    </svg>
  );
}

const BARS = [42, 58, 50, 96, 64, 54];

export function VizIllustration({ className = "" }: { className?: string }) {
  return (
    <div className={className}>
      <Frame id="viz" label="An analysis slide with a tagline, a highlighted bar and notes">
        <g filter="url(#vizShadow)" transform="translate(40 32)">
          <rect width="400" height="216" rx="14" fill="#ffffff" />
          <rect x="20" y="18" width="70" height="8" rx="4" fill="#e7a3c6" />
          <rect x="20" y="34" width="230" height="12" rx="6" fill="#5b7fd6" />
          {BARS.map((h, i) => (
            <rect key={i} x={28 + i * 34} y={190 - h * 1.2} width="22" height={h * 1.2} rx="3" fill={i === 3 ? "#af445a" : "#d9cde3"} />
          ))}
          <line x1="20" x2="240" y1="190" y2="190" stroke="#cbb8d6" />
          <text x="130" y="68" fontSize="11" fontFamily="ui-sans-serif, system-ui, sans-serif" fill="#af445a" fontWeight="700">
            +78% after launch
          </text>
          {[0, 1, 2, 3].map((i) => (
            <g key={i} transform={`translate(262 ${70 + i * 28})`}>
              <circle cx="4" cy="4" r="3" fill="#8054b3" />
              <rect x="14" y="0" width={i === 3 ? 70 : 108} height="8" rx="4" fill="#e9e1ef" />
            </g>
          ))}
        </g>
      </Frame>
    </div>
  );
}

export function CtIllustration({ className = "" }: { className?: string }) {
  const lvl2 = [70, 160, 250];
  return (
    <div className={className}>
      <Frame id="ct" label="An issue tree breaking one question into sub-issues">
        <g filter="url(#ctShadow)" fontFamily="ui-sans-serif, system-ui, sans-serif">
          <g transform="translate(36 112)">
            <rect width="104" height="52" rx="10" fill="#ffffff" />
            <text x="52" y="31" textAnchor="middle" fontSize="12" fontWeight="800" fill="#3b2a44">Why did profit fall?</text>
          </g>
          {lvl2.map((y, i) => (
            <g key={y}>
              <path d={`M140 138 C170 138 170 ${y - 6} 196 ${y - 6}`} fill="none" stroke="#ffffff" strokeWidth="2" opacity="0.8" />
              <g transform={`translate(196 ${y - 26})`}>
                <rect width="104" height="40" rx="9" fill={i === 1 ? "#fff4dc" : "#ffffff"} />
                <text x="52" y="25" textAnchor="middle" fontSize="11" fontWeight="700" fill="#3b2a44">
                  {["Revenue", "Cost", "Mix"][i]}
                </text>
              </g>
              {[0, 1].map((j) => (
                <g key={j}>
                  <path d={`M300 ${y - 6} C320 ${y - 6} 320 ${y - 18 + j * 24} 340 ${y - 18 + j * 24}`} fill="none" stroke="#ffffff" strokeWidth="1.5" opacity="0.7" />
                  <rect x="340" y={y - 26 + j * 24} width="100" height="16" rx="6" fill="#ffffff" opacity="0.85" />
                </g>
              ))}
            </g>
          ))}
        </g>
      </Frame>
    </div>
  );
}

// Python for Beginner: an editor card with a short function and a "result" chip.
export function PyBeginnerIllustration({ className = "" }: { className?: string }) {
  const lines: [number, string, string][] = [
    [0, "def", " total(orders):"],
    [1, "s = ", "0"],
    [1, "for ", "o in orders:"],
    [2, "s += ", "o['qty'] * o['price']"],
    [1, "return ", "s"],
  ];
  return (
    <div className={className}>
      <Frame id="pyb" label="A short Python function that adds up order values">
        <g filter="url(#pybShadow)" fontFamily="ui-monospace, SFMono-Regular, monospace">
          <rect x="56" y="40" width="300" height="190" rx="14" fill="#1f1530" />
          {[0, 1, 2].map((i) => (
            <circle key={i} cx={76 + i * 14} cy="58" r="4" fill={["#f87171", "#fbbf24", "#34d399"][i]} />
          ))}
          {lines.map(([indent, kw, rest], i) => (
            <text key={i} x={76 + indent * 22} y={92 + i * 26} fontSize="13">
              <tspan fill="#f0abfc">{kw}</tspan>
              <tspan fill="#f5f3ff">{rest}</tspan>
            </text>
          ))}
          <g transform="translate(300 176)">
            <rect width="132" height="44" rx="12" fill="#ffffff" />
            <text x="16" y="28" fontSize="14" fontWeight="700" fill="#3b2a44">
              → 1,250,000
            </text>
          </g>
        </g>
      </Frame>
    </div>
  );
}

// Python for Intermediate: messy records flowing through clean → group → summary.
export function PyIntermediateIllustration({ className = "" }: { className?: string }) {
  const steps = ["clean", "group", "summary"];
  return (
    <div className={className}>
      <Frame id="pyi" label="Raw records flowing through clean, group and summary steps">
        <g filter="url(#pyiShadow)" fontFamily="ui-sans-serif, system-ui, sans-serif">
          <g transform="translate(34 70)">
            <rect width="110" height="140" rx="12" fill="#ffffff" />
            {["{'qty': '2 '}", "{'city': 'hcm'}", "{'price': 'N/A'}", "{'day': '03/15'}"].map((txt, i) => (
              <text key={i} x="10" y={30 + i * 30} fontSize="10" fontFamily="ui-monospace, monospace" fill="#8b5a7a">
                {txt}
              </text>
            ))}
          </g>
          {steps.map((s, i) => (
            <g key={s} transform={`translate(${172 + i * 92} ${108 + (i === 1 ? -10 : 0)})`}>
              <path d={`M-20 32 L-4 32`} stroke="#ffffff" strokeWidth="2" opacity="0.8" />
              <rect width="80" height="64" rx="12" fill={i === 2 ? "#fff4dc" : "#ffffff"} />
              <text x="40" y="38" textAnchor="middle" fontSize="12" fontWeight="700" fill="#3b2a44">
                {s}()
              </text>
            </g>
          ))}
        </g>
      </Frame>
    </div>
  );
}

// KPI Metrics: a scorecard with a north-star number and three input metrics vs target.
export function KpiIllustration({ className = "" }: { className?: string }) {
  const rows: [string, number, boolean][] = [
    ["Conversion", 0.78, true],
    ["AOV", 0.92, true],
    ["Retention D7", 0.55, false],
  ];
  return (
    <div className={className}>
      <Frame id="kpi" label="A KPI scorecard with a north star metric and input metrics against target">
        <g filter="url(#kpiShadow)" fontFamily="ui-sans-serif, system-ui, sans-serif">
          <rect x="40" y="36" width="400" height="208" rx="14" fill="#ffffff" />
          <text x="62" y="70" fontSize="11" fontWeight="700" fill="#8b6f9c">NORTH STAR · GMV</text>
          <text x="62" y="104" fontSize="28" fontWeight="800" fill="#3b2a44">12.4B</text>
          <text x="176" y="104" fontSize="13" fontWeight="700" fill="#059669">▲ 8% vs target</text>
          {rows.map(([name, pct, ok], i) => (
            <g key={name} transform={`translate(62 ${136 + i * 32})`}>
              <text y="12" fontSize="12" fill="#3b2a44">{name}</text>
              <rect x="110" y="2" width="230" height="12" rx="6" fill="#f1e9f5" />
              <rect x="110" y="2" width={230 * pct} height="12" rx="6" fill={ok ? "#8054b3" : "#af445a"} />
              <line x1={110 + 230 * 0.8} x2={110 + 230 * 0.8} y1="-2" y2="18" stroke="#3b2a44" strokeDasharray="3 2" />
            </g>
          ))}
        </g>
      </Frame>
    </div>
  );
}

// Data Storytelling: three slides in a row, beginning → middle → end, the last one with a call to action.
export function StoryIllustration({ className = "" }: { className?: string }) {
  return (
    <div className={className}>
      <Frame id="story" label="Three slides forming a story: situation, insight and call to action">
        <g filter="url(#storyShadow)" fontFamily="ui-sans-serif, system-ui, sans-serif">
          {[0, 1, 2].map((i) => (
            <g key={i} transform={`translate(${36 + i * 140} ${84 - (i === 1 ? 14 : 0)})`}>
              <rect width="124" height="112" rx="12" fill="#ffffff" />
              <rect x="12" y="14" width="70" height="8" rx="4" fill="#5b7fd6" />
              {i === 1 ? (
                [26, 40, 34, 66].map((h, j) => (
                  <rect key={j} x={16 + j * 24} y={92 - h} width="16" height={h} rx="3" fill={j === 3 ? "#af445a" : "#d9cde3"} />
                ))
              ) : (
                [0, 1, 2].map((j) => <rect key={j} x="12" y={38 + j * 16} width={i === 2 && j === 2 ? 60 : 96} height="7" rx="3.5" fill="#e9e1ef" />)
              )}
              {i === 2 && (
                <g transform="translate(12 82)">
                  <rect width="80" height="20" rx="10" fill="#8054b3" />
                  <text x="40" y="14" textAnchor="middle" fontSize="10" fontWeight="700" fill="#ffffff">Act now</text>
                </g>
              )}
              <text x="62" y="134" textAnchor="middle" fontSize="11" fontWeight="700" fill="#ffffff">
                {["Situation", "Insight", "Action"][i]}
              </text>
            </g>
          ))}
        </g>
      </Frame>
    </div>
  );
}
