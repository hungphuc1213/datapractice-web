// apps/web/src/components/courses/CourseArt.tsx
// Original banner illustrations, one per course (catalog cards and course hero). Generic shapes only:
// no product logos or branding. All drawn on a 320 x 140 canvas.
import type { CourseKey } from "@/lib/api/models";

const MONO = "ui-monospace, SFMono-Regular, Menlo, monospace";

/** Background gradient per course: [from, to]. */
const BG: Record<CourseKey, [string, string]> = {
  foundations: ["#5d6470", "#2f3540"],
  stats: ["#8054b3", "#3f2466"],
  sql: ["#2f80c9", "#173f6b"],
  sqli: ["#2a5fa8", "#0f2443"], // deeper blue: the step after SQL Fundamentals
  pyb: ["#f0b43c", "#b4630a"], // warm amber: first steps
  pyi: ["#34507a", "#141f33"], // deep navy: functions, classes, pipelines
  python: ["#1f8a83", "#0d3f3c"], // teal: DataFrames and charts
  excel: ["#2e9d63", "#145234"],
  ct: ["#6b7280", "#2c2f38"],
  kpi: ["#af445a", "#5a1d2b"],
  viz: ["#d15b8c", "#6d2245"],
  story: ["#974c86", "#3f1838"],
  git: ["#d4572e", "#6b2412"], // burnt orange: branches and commits
  pbi: ["#c98d12", "#3d2a05"], // deep gold: a report page
  pbii: ["#9a6a12", "#241703"], // darker gold: a model and a measure
  ai: ["#5a63d8", "#1e2154"], // indigo: a prompt, a draft query and a check
  ecom: ["#e0785a", "#6e2430"], // coral: a cart and its margin
  bank: ["#2d8a78", "#10363a"], // deep green: balances and overdue buckets
  scm: ["#4a7fa5", "#1a2f45"], // steel blue: a route from warehouse to door
  mkt: ["#d9577b", "#4c1a45"], // pink: a funnel and a growth curve
  hr: ["#b98046", "#47290f"], // copper: a team and an empty seat
  mfg: ["#5b6f84", "#1c2733"], // graphite: a control chart and a gear
  saas: ["#7a5bd0", "#241a52"], // violet: stacked recurring revenue and a renewal loop
  health: ["#2f9fb0", "#0f3b47"], // cyan: a heartbeat and a row of beds
} as Record<CourseKey, [string, string]>;

function Frame({ id, children }: { id: string; children: React.ReactNode }) {
  const [a, b] = BG[id as CourseKey] ?? ["#974c86", "#3f1838"];
  return (
    <>
      <defs>
        <linearGradient id={`art-bg-${id}`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={a} />
          <stop offset="1" stopColor={b} />
        </linearGradient>
        <filter id={`art-sh-${id}`} x="-20%" y="-20%" width="140%" height="160%">
          <feDropShadow dx="0" dy="4" stdDeviation="5" floodColor="#000" floodOpacity="0.28" />
        </filter>
      </defs>
      <rect width="320" height="140" fill={`url(#art-bg-${id})`} />
      <circle cx="292" cy="10" r="70" fill="#fff" opacity="0.07" />
      <circle cx="18" cy="138" r="64" fill="#fff" opacity="0.06" />
      <g opacity="0.08" stroke="#fff" strokeWidth="0.6">
        {Array.from({ length: 6 }, (_, i) => (
          <line key={`h${i}`} x1="0" x2="320" y1={i * 28} y2={i * 28} />
        ))}
        {Array.from({ length: 12 }, (_, i) => (
          <line key={`v${i}`} y1="0" y2="140" x1={i * 28} x2={i * 28} />
        ))}
      </g>
      <g filter={`url(#art-sh-${id})`}>{children}</g>
    </>
  );
}

const card = { fill: "#ffffff", rx: 10 } as const;
const dark = { fill: "#1d1824", rx: 10 } as const;

function Foundations() {
  // raw data -> information -> insight, as three stacked layers
  const layers = [
    { y: 84, w: 150, label: "data", op: 0.55 },
    { y: 58, w: 120, label: "information", op: 0.75 },
    { y: 32, w: 90, label: "insight", op: 1 },
  ];
  return (
    <>
      {layers.map((l) => (
        <g key={l.label}>
          <rect x={160 - l.w / 2} y={l.y} width={l.w} height="22" rx="7" fill="#fff" opacity={l.op} />
          <text x="160" y={l.y + 15} textAnchor="middle" fontFamily={MONO} fontSize="10" fill="#2f3540">{l.label}</text>
        </g>
      ))}
      <path d="M248 96 C 268 80, 268 56, 250 42" fill="none" stroke="#fff" strokeWidth="2" strokeDasharray="3 4" opacity="0.8" />
      <path d="M246 46 l4 -6 l3 7" fill="none" stroke="#fff" strokeWidth="2" opacity="0.8" />
    </>
  );
}

function Stats() {
  const bars = [10, 18, 30, 44, 54, 56, 46, 32, 20, 11];
  const curve = "M60 112 C 110 112, 120 30, 160 30 C 200 30, 210 112, 260 112";
  return (
    <>
      {bars.map((h, i) => (
        <rect key={i} x={66 + i * 19.5} y={112 - h} width="15" height={h} rx="3" fill="#fff" opacity="0.28" />
      ))}
      <path d={`${curve} Z`} fill="#fff" opacity="0.14" />
      <path d={curve} fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" />
      <line x1="160" x2="160" y1="26" y2="114" stroke="#ffd27a" strokeWidth="2" strokeDasharray="4 4" />
      <text x="166" y="24" fontFamily={MONO} fontSize="10" fill="#ffd27a">μ</text>
      <line x1="52" x2="268" y1="113" y2="113" stroke="#fff" strokeWidth="1.5" opacity="0.6" />
    </>
  );
}

function Sql() {
  return (
    <>
      <rect x="28" y="26" width="150" height="88" {...dark} />
      <text fontFamily={MONO} fontSize="10">
        <tspan x="40" y="46" fill="#7fb8ff">SELECT</tspan>
        <tspan fill="#e9e4f2"> region,</tspan>
        <tspan x="40" y="62" fill="#e9e4f2">  SUM(revenue)</tspan>
        <tspan x="40" y="78" fill="#7fb8ff">FROM</tspan>
        <tspan fill="#e9e4f2"> orders</tspan>
        <tspan x="40" y="94" fill="#7fb8ff">GROUP BY</tspan>
        <tspan fill="#e9e4f2"> 1;</tspan>
      </text>
      <rect x="194" y="34" width="100" height="74" {...card} />
      {[0, 1, 2, 3].map((r) => (
        <g key={r}>
          <rect x="194" y={34 + r * 18.5} width="100" height="18.5" rx={r === 0 ? 10 : 0} fill={r === 0 ? "#2f80c9" : r === 2 ? "#e3efff" : "transparent"} opacity={r === 0 ? 0.9 : 1} />
          <rect x="204" y={41 + r * 18.5} width="34" height="5" rx="2.5" fill={r === 0 ? "#fff" : "#9aa7b8"} />
          <rect x="252" y={41 + r * 18.5} width="30" height="5" rx="2.5" fill={r === 0 ? "#fff" : "#9aa7b8"} />
        </g>
      ))}
      <path d="M180 70 h10" stroke="#fff" strokeWidth="2" />
      <path d="M186 66 l5 4 l-5 4" fill="none" stroke="#fff" strokeWidth="2" />
    </>
  );
}

function Sqli() {
  // A CTE feeding a window function, and the ranked result with a running total bar per row.
  return (
    <>
      <rect x="24" y="22" width="166" height="96" {...dark} />
      <text fontFamily={MONO} fontSize="9.5">
        <tspan x="34" y="40" fill="#7fb8ff">WITH</tspan>
        <tspan fill="#e9e4f2"> m </tspan>
        <tspan fill="#7fb8ff">AS</tspan>
        <tspan fill="#e9e4f2"> (...)</tspan>
        <tspan x="34" y="56" fill="#7fb8ff">SELECT</tspan>
        <tspan fill="#e9e4f2"> month,</tspan>
        <tspan x="34" y="72" fill="#ffd27f">  RANK()</tspan>
        <tspan fill="#7fb8ff"> OVER</tspan>
        <tspan fill="#e9e4f2"> (</tspan>
        <tspan x="34" y="88" fill="#7fb8ff">    PARTITION BY</tspan>
        <tspan fill="#e9e4f2"> city</tspan>
        <tspan x="34" y="104" fill="#7fb8ff">    ORDER BY</tspan>
        <tspan fill="#e9e4f2"> rev)</tspan>
      </text>
      <rect x="204" y="30" width="94" height="80" {...card} />
      {[0, 1, 2, 3].map((r) => (
        <g key={r}>
          <circle cx="216" cy={44 + r * 18} r="6" fill={r === 0 ? "#2a5fa8" : "#c9d8ee"} />
          <text x="216" y={47 + r * 18} fontFamily={MONO} fontSize="7.5" textAnchor="middle" fill={r === 0 ? "#fff" : "#2a5fa8"}>
            {r + 1}
          </text>
          <rect x="228" y={40 + r * 18} width={60 - r * 12} height="8" rx="4" fill="#2a5fa8" opacity={0.9 - r * 0.18} />
        </g>
      ))}
      <path d="M192 70 h8" stroke="#fff" strokeWidth="2" />
    </>
  );
}

function Pyb() {
  // First steps: values in labelled boxes (variables and their types), stacked like toy blocks.
  const blocks = [
    { x: 46, y: 78, w: 78, label: "int", val: "42" },
    { x: 132, y: 78, w: 78, label: "str", val: '"hi"' },
    { x: 218, y: 78, w: 62, label: "bool", val: "True" },
    { x: 88, y: 34, w: 82, label: "list", val: "[1, 2]" },
    { x: 178, y: 34, w: 72, label: "dict", val: "{k: v}" },
  ];
  return (
    <>
      {blocks.map((b) => (
        <g key={b.label}>
          <rect x={b.x} y={b.y} width={b.w} height="38" rx="9" fill="#fff" />
          <rect x={b.x} y={b.y} width={b.w} height="13" rx="6" fill="#7a4306" opacity="0.85" />
          <text x={b.x + 8} y={b.y + 10} fontFamily={MONO} fontSize="8.5" fill="#ffe1a8">{b.label}</text>
          <text x={b.x + b.w / 2} y={b.y + 31} textAnchor="middle" fontFamily={MONO} fontSize="11" fontWeight="700" fill="#7a4306">{b.val}</text>
        </g>
      ))}
      <g transform="translate(272 26)">
        <circle r="13" fill="#fff" />
        <path d="M-5 0 l4 4 l7 -8" fill="none" stroke="#16a34a" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
      </g>
    </>
  );
}

function Pyi() {
  // Reusable code: a class card feeding a read -> clean -> save pipeline.
  const steps = ["read()", "clean()", "save()"];
  return (
    <>
      <rect x="22" y="26" width="104" height="88" {...card} />
      <rect x="22" y="26" width="104" height="22" rx="10" fill="#ffd27a" />
      <text x="32" y="41" fontFamily={MONO} fontSize="10" fontWeight="700" fill="#141f33">class Order</text>
      <text fontFamily={MONO} fontSize="9" fill="#34507a">
        <tspan x="32" y="64">+ id: int</tspan>
        <tspan x="32" y="80">+ total()</tspan>
        <tspan x="32" y="96">+ is_valid()</tspan>
      </text>
      {steps.map((s, i) => (
        <g key={s} transform={`translate(${158 + i * 56} 70)`}>
          <rect x="-24" y="-17" width="48" height="34" rx="9" fill={i === 1 ? "#ffd27a" : "#fff"} opacity={i === 1 ? 1 : 0.9} />
          <text y="4" textAnchor="middle" fontFamily={MONO} fontSize="8.5" fill="#141f33">{s}</text>
        </g>
      ))}
      {/* connectors: class -> read -> clean -> save */}
      <path d="M127 70 h6 M183 70 h6 M239 70 h6" stroke="#ffd27a" strokeWidth="2.5" strokeLinecap="round" />
      <g transform="translate(262 30)">
        {Array.from({ length: 8 }, (_, i) => (
          <rect key={i} x="-3" y="-15" width="6" height="7" rx="1.5" fill="#ffd27a" transform={`rotate(${i * 45})`} />
        ))}
        <circle r="10" fill="#ffd27a" />
        <circle r="4" fill="#141f33" />
      </g>
    </>
  );
}

function PythonDa() {
  // Data analysis: a DataFrame grouped into a bar chart, with a trend line on top.
  const bars = [44, 62, 36, 74];
  return (
    <>
      <rect x="22" y="24" width="128" height="92" {...card} />
      {[0, 1, 2, 3, 4].map((r) => (
        <g key={r}>
          <rect x="22" y={24 + r * 18.4} width="128" height="18.4" rx={r === 0 ? 10 : 0} fill={r === 0 ? "#1f8a83" : r % 2 ? "#fff" : "#e7f5f3"} />
          <text x="30" y={36.5 + r * 18.4} fontFamily={MONO} fontSize="8.5" fill={r === 0 ? "#fff" : "#5b8f8a"}>{r === 0 ? "" : r - 1}</text>
          <rect x="46" y={31 + r * 18.4} width="38" height="5" rx="2.5" fill={r === 0 ? "#fff" : "#9cc3bf"} />
          <rect x="96" y={31 + r * 18.4} width="44" height="5" rx="2.5" fill={r === 0 ? "#fff" : "#9cc3bf"} />
        </g>
      ))}
      <text x="160" y="30" fontFamily={MONO} fontSize="9" fill="#bff0ea">.groupby()</text>
      <path d="M152 70 h14 M160 64 l7 6 l-7 6" fill="none" stroke="#fff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
      <line x1="180" x2="298" y1="116" y2="116" stroke="#fff" strokeWidth="1.5" opacity="0.6" />
      {bars.map((h, i) => (
        <rect key={i} x={188 + i * 27} y={116 - h} width="19" height={h} rx="4" fill="#fff" opacity={i === 3 ? 1 : 0.55} />
      ))}
      <polyline points="197,66 224,52 251,74 278,38" fill="none" stroke="#ffd27a" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx="278" cy="38" r="4" fill="#ffd27a" />
    </>
  );
}

function Excel() {
  return (
    <>
      <rect x="30" y="20" width="260" height="24" {...dark} rx={7} />
      <text x="42" y="36" fontFamily={MONO} fontSize="10">
        <tspan fill="#9d8bbd" fontStyle="italic">fx </tspan>
        <tspan fill="#e9e4f2">=</tspan>
        <tspan fill="#86efac">SUMIFS</tspan>
        <tspan fill="#e9e4f2">(D:D, C:C, A2)</tspan>
      </text>
      <rect x="30" y="52" width="160" height="70" {...card} rx={8} />
      {[0, 1, 2, 3].map((r) =>
        [0, 1, 2].map((c) => (
          <rect
            key={`${r}-${c}`}
            x={36 + c * 51}
            y={57 + r * 15.5}
            width="47"
            height="12"
            rx="2"
            fill={r === 0 ? "#2e9d63" : r === 1 && c === 2 ? "#bbf7d0" : "#eef2ef"}
            stroke={r === 1 && c === 2 ? "#2e9d63" : "none"}
            strokeWidth="1.5"
          />
        )),
      )}
      {[46, 34, 26, 18].map((h, i) => (
        <rect key={i} x={208 + i * 20} y={120 - h} width="14" height={h} rx="3" fill="#fff" opacity={i === 0 ? 1 : 0.55} />
      ))}
    </>
  );
}

function Ct() {
  const leaf = [62, 160, 258];
  return (
    <>
      <rect x="125" y="18" width="70" height="26" rx="8" fill="#fff" />
      <text x="160" y="35" textAnchor="middle" fontFamily={MONO} fontSize="10" fill="#2c2f38">why?</text>
      {leaf.map((x) => (
        <g key={x}>
          <path d={`M160 44 C 160 60, ${x} 56, ${x} 72`} fill="none" stroke="#fff" strokeWidth="2" opacity="0.7" />
          <rect x={x - 38} y="72" width="76" height="22" rx="7" fill="#fff" opacity="0.85" />
          <rect x={x - 26} y="81" width="52" height="5" rx="2.5" fill="#6b7280" />
          <path d={`M${x - 16} 94 v12 M${x + 16} 94 v12`} stroke="#fff" strokeWidth="1.5" opacity="0.5" />
          <rect x={x - 30} y="106" width="24" height="12" rx="4" fill="#fff" opacity="0.4" />
          <rect x={x + 6} y="106" width="24" height="12" rx="4" fill="#fff" opacity="0.4" />
        </g>
      ))}
    </>
  );
}

function Kpi() {
  // gauge + KPI tile
  const arc = (from: number, to: number) => {
    const p = (a: number) => [100 + 56 * Math.cos(Math.PI * (1 - a)), 104 - 56 * Math.sin(Math.PI * (1 - a))];
    const [x1, y1] = p(from);
    const [x2, y2] = p(to);
    return `M${x1.toFixed(1)} ${y1.toFixed(1)} A56 56 0 0 1 ${x2.toFixed(1)} ${y2.toFixed(1)}`;
  };
  return (
    <>
      <path d={arc(0, 1)} fill="none" stroke="#fff" strokeOpacity="0.25" strokeWidth="14" strokeLinecap="round" />
      <path d={arc(0, 0.72)} fill="none" stroke="#fff" strokeWidth="14" strokeLinecap="round" />
      <line x1="100" y1="104" x2="128" y2="66" stroke="#ffd27a" strokeWidth="3" strokeLinecap="round" />
      <circle cx="100" cy="104" r="6" fill="#ffd27a" />
      <rect x="184" y="34" width="110" height="72" {...card} />
      <rect x="196" y="46" width="48" height="6" rx="3" fill="#c9a3ad" />
      <text x="196" y="80" fontFamily={MONO} fontSize="20" fontWeight="700" fill="#5a1d2b">72%</text>
      <text x="196" y="97" fontFamily={MONO} fontSize="10" fill="#16a34a">▲ +12% vs target</text>
    </>
  );
}

function Viz() {
  const bars = [38, 52, 30, 84, 44, 34];
  return (
    <>
      <line x1="40" x2="250" y1="118" y2="118" stroke="#fff" strokeWidth="1.5" opacity="0.6" />
      {bars.map((h, i) => (
        <rect key={i} x={50 + i * 33} y={118 - h} width="24" height={h} rx="4" fill="#fff" opacity={i === 3 ? 1 : 0.35} />
      ))}
      <path d="M161 32 C 175 22, 200 20, 214 24" fill="none" stroke="#fff" strokeWidth="1.5" strokeDasharray="3 3" />
      <rect x="214" y="12" width="84" height="26" rx="8" fill="#fff" />
      <text x="256" y="29" textAnchor="middle" fontFamily={MONO} fontSize="10" fill="#6d2245">peak: Q4</text>
    </>
  );
}

function Story() {
  return (
    <>
      <rect x="70" y="38" width="150" height="84" {...card} opacity={0.35} transform="rotate(-6 145 80)" />
      <rect x="84" y="30" width="150" height="84" {...card} opacity={0.6} transform="rotate(-2 159 72)" />
      <rect x="100" y="24" width="150" height="88" {...card} />
      <rect x="112" y="36" width="100" height="7" rx="3.5" fill="#974c86" />
      <rect x="112" y="48" width="64" height="5" rx="2.5" fill="#d6bfd0" />
      <polyline points="116,100 140,90 162,94 186,76 214,62" fill="none" stroke="#974c86" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx="214" cy="62" r="5" fill="#ffb020" />
      <path d="M262 66 h26 M280 58 l8 8 l-8 8" fill="none" stroke="#fff" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
    </>
  );
}

function Git() {
  // A main line with a feature branch that forks off and merges back (generic graph, no logo).
  const main = [52, 108, 164, 220, 276];
  return (
    <>
      <line x1="40" x2="290" y1="92" y2="92" stroke="#fff" strokeWidth="3" opacity="0.7" />
      <path d="M108 92 C 124 92, 124 46, 146 46 L 200 46 C 222 46, 222 92, 240 92" fill="none" stroke="#ffd2bf" strokeWidth="3" />
      {main.map((x) => (
        <circle key={x} cx={x} cy="92" r="8" fill="#fff" />
      ))}
      <circle cx="152" cy="46" r="8" fill="#ffd2bf" />
      <circle cx="196" cy="46" r="8" fill="#ffd2bf" />
      <rect x="172" y="104" width="96" height="22" rx="7" fill="#fff" />
      <text x="220" y="119" textAnchor="middle" fontFamily={MONO} fontSize="10" fill="#6b2412">git merge</text>
    </>
  );
}

function Pbi() {
  // A one-page report: three KPI tiles, a column chart and a trend line (generic shapes, no product logo).
  const bars = [30, 46, 38, 58, 50, 66];
  return (
    <>
      <rect x="58" y="18" width="204" height="108" {...card} />
      {[70, 134, 198].map((x, i) => (
        <g key={x}>
          <rect x={x} y="28" width="54" height="24" rx="6" fill="#fbf1d6" />
          <rect x={x + 7} y="34" width={i === 1 ? 22 : 30} height="4" rx="2" fill="#c9a45a" />
          <rect x={x + 7} y="42" width="36" height="6" rx="3" fill="#7a5508" />
        </g>
      ))}
      {bars.map((h, i) => (
        <rect key={i} x={74 + i * 17} y={116 - h} width="11" height={h} rx="2" fill={i === 5 ? "#c98d12" : "#e8cf93"} />
      ))}
      <polyline points="190,104 206,96 220,100 234,82 250,70" fill="none" stroke="#7a5508" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx="250" cy="70" r="4.5" fill="#c98d12" />
    </>
  );
}

function Pbii() {
  // A small star schema (one dashed, inactive relationship) and a DAX formula.
  return (
    <>
      <g stroke="#e8cf93" strokeWidth="2.5" fill="none">
        <path d="M96 42 L124 66" />
        <path d="M96 104 L124 80" strokeDasharray="5 4" />
      </g>
      {[24, 88].map((y) => (
        <g key={y}>
          <rect x="34" y={y} width="62" height="34" {...card} />
          <rect x="34" y={y} width="62" height="9" rx="4" fill="#c98d12" />
          <rect x="42" y={y + 15} width="34" height="4" rx="2" fill="#e8cf93" />
          <rect x="42" y={y + 23} width="24" height="4" rx="2" fill="#f0e2bd" />
        </g>
      ))}
      <rect x="124" y="50" width="58" height="46" {...card} />
      <rect x="124" y="50" width="58" height="9" rx="4" fill="#7a5508" />
      {[66, 75, 84].map((y, i) => (
        <rect key={y} x="132" y={y} width={[40, 28, 36][i]} height="4" rx="2" fill="#e8cf93" />
      ))}
      <rect x="196" y="34" width="104" height="76" {...dark} />
      <g fontFamily={MONO} fontSize="9.5" fontWeight="600">
        <text x="206" y="54" fill="#ffd479">SUMX</text>
        <text x="232" y="54" fill="#ffffff">(</text>
        <text x="214" y="70" fill="#ffffff">VALUES(…),</text>
        <text x="214" y="86" fill="#ffd479">[Revenue]</text>
        <text x="206" y="101" fill="#ffffff">)</text>
      </g>
    </>
  );
}

function Ai() {
  // A prompt bubble, the drafted query below it, and the reviewer's check mark.
  return (
    <>
      <rect x="44" y="20" width="150" height="38" {...card} />
      <path d="M60 56 l0 12 l14 -12 z" fill="#ffffff" />
      <rect x="56" y="31" width="96" height="5" rx="2.5" fill="#8a91e6" />
      <rect x="56" y="42" width="66" height="5" rx="2.5" fill="#cfd2f5" />
      <path d="M178 27 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3 l8 -3 z" fill="#5a63d8" />
      <rect x="92" y="70" width="178" height="54" {...dark} />
      <g fontFamily={MONO} fontSize="9.5" fontWeight="600">
        <text x="104" y="87" fill="#a9b0ff">SELECT</text>
        <text x="144" y="87" fill="#ffffff">channel, SUM(net)</text>
        <text x="104" y="101" fill="#a9b0ff">FROM</text>
        <text x="133" y="101" fill="#ffffff">orders</text>
        <text x="104" y="115" fill="#a9b0ff">GROUP BY</text>
        <text x="156" y="115" fill="#ffffff">channel</text>
      </g>
      <circle cx="262" cy="70" r="15" fill="#2fb573" />
      <polyline points="255,70 260,75.5 270,64.5" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round" />
    </>
  );
}

function Ecom() {
  // Shopping basket on the left, the GMV-to-margin steps on the right.
  return (
    <>
      <rect x="36" y="26" width="104" height="90" {...card} />
      <path d="M52 48 h10 l9 34 h42 l8 -25 h-52" fill="none" stroke="#e0785a" strokeWidth="4.5" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx="77" cy="96" r="5.5" fill="#6e2430" />
      <circle cx="107" cy="96" r="5.5" fill="#6e2430" />
      <rect x="156" y="26" width="132" height="90" {...card} />
      {[
        [168, 66, "#6e2430"],
        [197, 50, "#e0785a"],
        [226, 36, "#f0a68f"],
        [255, 20, "#2fb573"],
      ].map(([x, h, c]) => (
        <rect key={x as number} x={x as number} y={106 - (h as number)} width="20" height={h as number} rx="3" fill={c as string} />
      ))}
    </>
  );
}

function Bank() {
  // Bank front, and a stack of overdue buckets turning red.
  return (
    <>
      <rect x="36" y="24" width="112" height="92" {...card} />
      <path d="M50 56 L92 35 L134 56 Z" fill="#2d8a78" />
      {[58, 78, 98, 118].map((x) => (
        <rect key={x} x={x} y="62" width="8" height="30" rx="2" fill="#7fc1b3" />
      ))}
      <rect x="50" y="97" width="84" height="8" rx="3" fill="#10363a" />
      <rect x="164" y="24" width="124" height="92" {...card} />
      {[
        ["0", 72, "#2fb573"],
        ["1-30", 46, "#e2b33c"],
        ["31-90", 30, "#e0785a"],
        ["90+", 18, "#c8402f"],
      ].map(([l, w, c], i) => (
        <g key={l as string}>
          <text x="172" y={45 + i * 20} fontSize="9" fontWeight="700" fill="#6b7280" fontFamily={MONO}>
            {l}
          </text>
          <rect x="204" y={37 + i * 20} width={w as number} height="11" rx="3" fill={c as string} />
        </g>
      ))}
    </>
  );
}

function Scm() {
  // Warehouse, dashed route, truck and destination pin.
  return (
    <>
      <rect x="32" y="24" width="256" height="92" {...card} />
      <path d="M48 62 L72 46 L96 62 V96 H48 Z" fill="#4a7fa5" />
      <rect x="60" y="74" width="24" height="22" rx="2" fill="#dbe8f1" />
      <path d="M106 96 C150 96 150 52 198 52 S238 84 250 84" fill="none" stroke="#9db9cd" strokeWidth="3" strokeDasharray="6 6" strokeLinecap="round" />
      <rect x="146" y="58" width="34" height="22" rx="3" fill="#1a2f45" />
      <path d="M180 64 h10 l7 8 v8 h-17 z" fill="#e2b33c" />
      <circle cx="157" cy="82" r="5" fill="#fff" stroke="#1a2f45" strokeWidth="3" />
      <circle cx="187" cy="82" r="5" fill="#fff" stroke="#1a2f45" strokeWidth="3" />
      <path d="M262 92 c-10 -13 -14 -18 -14 -26 a14 14 0 0 1 28 0 c0 8 -4 13 -14 26 z" fill="#2fb573" />
      <circle cx="262" cy="66" r="5" fill="#fff" />
    </>
  );
}

function Mkt() {
  // Funnel from impressions to customers, with a growth curve.
  return (
    <>
      <rect x="32" y="24" width="256" height="92" {...card} />
      <path d="M48 40 H132 L122 56 H58 Z" fill="#d9577b" />
      <path d="M60 60 H120 L112 76 H68 Z" fill="#e98aa5" />
      <path d="M70 80 H110 L104 98 H76 Z" fill="#6b2350" />
      <polyline points="156,96 184,86 212,88 240,64 270,42" fill="none" stroke="#2fb573" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx="270" cy="42" r="6" fill="#2fb573" />
      <line x1="150" x2="276" y1="102" y2="102" stroke="#e5dfe4" strokeWidth="2" />
    </>
  );
}

function Hr() {
  // Team chart: one lead, three people, one empty seat.
  return (
    <>
      <rect x="32" y="20" width="256" height="100" {...card} />
      <path d="M160 58 V72 M84 86 V72 H236 V86 M160 72 V86" fill="none" stroke="#cdd6d3" strokeWidth="2.5" />
      <circle cx="160" cy="36" r="8" fill="#b06a2c" />
      <path d="M144 58 a16 13 0 0 1 32 0 z" fill="#b06a2c" />
      <circle cx="84" cy="92" r="7" fill="#e2b33c" />
      <path d="M70 112 a14 11 0 0 1 28 0 z" fill="#e2b33c" />
      <circle cx="160" cy="92" r="7" fill="#2fb573" />
      <path d="M146 112 a14 11 0 0 1 28 0 z" fill="#2fb573" />
      <circle cx="236" cy="92" r="7" fill="none" stroke="#b9b2ae" strokeWidth="2" strokeDasharray="3 3" />
      <path d="M222 112 a14 11 0 0 1 28 0 z" fill="none" stroke="#b9b2ae" strokeWidth="2" strokeDasharray="3 3" />
    </>
  );
}

function Mfg() {
  // Control chart: centre line, limits, one point out of control, and a gear.
  return (
    <>
      <rect x="32" y="22" width="256" height="96" {...card} />
      <line x1="104" x2="276" y1="40" y2="40" stroke="#d5564a" strokeWidth="1.5" strokeDasharray="5 4" />
      <line x1="104" x2="276" y1="70" y2="70" stroke="#b9c2c9" strokeWidth="1.5" />
      <line x1="104" x2="276" y1="100" y2="100" stroke="#d5564a" strokeWidth="1.5" strokeDasharray="5 4" />
      <polyline points="112,74 134,62 156,78 178,66 200,58 222,34 244,72 268,68" fill="none" stroke="#4c5f73" strokeWidth="3" strokeLinejoin="round" />
      <circle cx="222" cy="34" r="6" fill="#d5564a" />
      <circle cx="68" cy="70" r="17" fill="none" stroke="#e08a2e" strokeWidth="8" strokeDasharray="8.9 4.45" />
      <circle cx="68" cy="70" r="12" fill="#e08a2e" />
      <circle cx="68" cy="70" r="5" fill="#fff" />
    </>
  );
}

function Saas() {
  // Recurring revenue: stacked months that grow, and a renewal loop.
  const base = [26, 34, 42, 52, 62];
  return (
    <>
      <rect x="32" y="22" width="256" height="96" {...card} />
      {base.map((h, i) => (
        <g key={i}>
          <rect x={52 + i * 30} y={106 - h} width="20" height={h} rx="3" fill="#7a5bd0" />
          <rect x={52 + i * 30} y={106 - h - 9} width="20" height="8" rx="3" fill="#3fb58a" />
        </g>
      ))}
      <path d="M 262 70 A 22 22 0 1 1 252 51" fill="none" stroke="#7a5bd0" strokeWidth="6" strokeLinecap="round" />
      <path d="M 247 41 L 262 53 L 244 60 Z" fill="#7a5bd0" />
      <circle cx="240" cy="70" r="6" fill="#e08a2e" />
    </>
  );
}

function Health() {
  // A heartbeat line above a row of beds: occupied, occupied, free, occupied.
  return (
    <>
      <rect x="32" y="22" width="256" height="96" {...card} />
      <polyline points="48,56 104,56 116,36 130,74 142,48 150,56 272,56" fill="none" stroke="#d5564a" strokeWidth="3.5" strokeLinejoin="round" strokeLinecap="round" />
      {[0, 1, 2, 3].map((i) => (
        <g key={i} transform={`translate(${50 + i * 57} 84)`}>
          <rect width="46" height="12" rx="4" fill={i === 2 ? "#d5dee2" : "#2f9fb0"} />
          <rect y="-6" width="5" height="26" rx="2" fill="#5d7480" />
          <rect x="41" y="4" width="5" height="16" rx="2" fill="#5d7480" />
        </g>
      ))}
    </>
  );
}

const ART: Partial<Record<CourseKey, () => JSX.Element>> = {
  foundations: Foundations,
  stats: Stats,
  sql: Sql,
  sqli: Sqli,
  pyb: Pyb,
  pyi: Pyi,
  python: PythonDa,
  excel: Excel,
  ct: Ct,
  kpi: Kpi,
  viz: Viz,
  story: Story,
  git: Git,
  pbi: Pbi,
  pbii: Pbii,
  ai: Ai,
  ecom: Ecom,
  bank: Bank,
  scm: Scm,
  mkt: Mkt,
  hr: Hr,
  mfg: Mfg,
  saas: Saas,
  health: Health,
};

export function CourseArt({ courseKey, className = "" }: { courseKey: CourseKey; className?: string }) {
  const Motif = ART[courseKey];
  return (
    <svg viewBox="0 0 320 140" preserveAspectRatio="xMidYMid slice" className={className} aria-hidden="true">
      <Frame id={courseKey}>{Motif ? <Motif /> : null}</Frame>
    </svg>
  );
}
