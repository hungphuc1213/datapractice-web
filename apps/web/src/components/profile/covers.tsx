// apps/web/src/components/profile/covers.tsx
// Profile covers (owner request 2026-12-07): six drawn templates in the brand palette (no photo licences, no extra
// request) plus the learner's own uploaded image. ProfileCover shows the upload when there is one, else the template.
// Template ids must match apps/api migration 0026 / services/covers.py TEMPLATES.
"use client";

import { useState } from "react";
import { coverSrc } from "@/lib/api/client";
import type { CoverTemplate, User } from "@/lib/api/models";
import type { Key } from "@/lib/i18n";

const VB = "0 0 1200 240";

function Mountains() {
  return (
    <>
      <defs>
        <linearGradient id="cv-m-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#d9cdf3" />
          <stop offset="60%" stopColor="#f1d6e2" />
          <stop offset="100%" stopColor="#f8e6df" />
        </linearGradient>
        <linearGradient id="cv-m-near" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#8a3f73" />
          <stop offset="100%" stopColor="#5b3a9e" />
        </linearGradient>
      </defs>
      <rect width="1200" height="240" fill="url(#cv-m-sky)" />
      <circle cx="930" cy="70" r="34" fill="#fff6ef" fillOpacity="0.85" />
      <path d="M0 170 L120 110 L210 150 L330 80 L440 140 L560 95 L680 150 L800 70 L930 135 L1040 100 L1200 150 L1200 240 L0 240 Z" fill="#b6a3dc" />
      <path d="M300 92 L330 80 L362 99 L345 104 L330 96 L314 106 Z M780 82 L800 70 L826 87 L810 91 L800 84 L790 92 Z" fill="#fff" opacity="0.85" />
      <path d="M0 200 L150 140 L260 185 L400 120 L520 180 L640 135 L760 190 L900 125 L1030 180 L1200 140 L1200 240 L0 240 Z" fill="#8e72c2" />
      <path d="M0 225 C 200 195, 380 235, 600 210 S 980 190, 1200 215 L1200 240 L0 240 Z" fill="url(#cv-m-near)" />
    </>
  );
}

function Waves() {
  return (
    <>
      <rect width="1200" height="240" fill="#f3e9f6" />
      <path d="M0 120 C 200 60, 400 180, 600 120 S 1000 60, 1200 120 L1200 240 L0 240 Z" fill="#e2c9e8" />
      <path d="M0 160 C 220 110, 420 210, 640 160 S 1020 110, 1200 160 L1200 240 L0 240 Z" fill="#c69bd2" />
      <path d="M0 200 C 240 160, 460 240, 680 200 S 1040 160, 1200 200 L1200 240 L0 240 Z" fill="#974c86" />
    </>
  );
}

function Aurora() {
  return (
    <>
      <defs>
        <linearGradient id="cv-a-bg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#1f1640" />
          <stop offset="100%" stopColor="#3b1f4f" />
        </linearGradient>
        <linearGradient id="cv-a-1" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#5eead4" stopOpacity="0" />
          <stop offset="50%" stopColor="#5eead4" stopOpacity="0.55" />
          <stop offset="100%" stopColor="#a78bfa" stopOpacity="0" />
        </linearGradient>
        <linearGradient id="cv-a-2" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#f0abfc" stopOpacity="0" />
          <stop offset="50%" stopColor="#f0abfc" stopOpacity="0.45" />
          <stop offset="100%" stopColor="#c4b5fd" stopOpacity="0" />
        </linearGradient>
      </defs>
      <rect width="1200" height="240" fill="url(#cv-a-bg)" />
      <path d="M-50 150 C 200 40, 450 200, 700 90 S 1100 40, 1250 110" fill="none" stroke="url(#cv-a-1)" strokeWidth="60" strokeLinecap="round" />
      <path d="M-50 190 C 250 110, 500 230, 760 140 S 1100 120, 1250 170" fill="none" stroke="url(#cv-a-2)" strokeWidth="40" strokeLinecap="round" />
      {[[80, 30], [260, 60], [420, 25], [610, 45], [790, 20], [950, 55], [1120, 35], [340, 110], [870, 100]].map(([x, y]) => (
        <circle key={`${x}-${y}`} cx={x} cy={y} r="1.8" fill="#fff" opacity="0.8" />
      ))}
    </>
  );
}

function Grid() {
  const lines = [];
  for (let x = 0; x <= 1200; x += 40) lines.push(<line key={`x${x}`} x1={x} y1="0" x2={x} y2="240" stroke="#ffffff" strokeOpacity="0.18" />);
  for (let y = 0; y <= 240; y += 40) lines.push(<line key={`y${y}`} x1="0" y1={y} x2="1200" y2={y} stroke="#ffffff" strokeOpacity="0.18" />);
  return (
    <>
      <defs>
        <linearGradient id="cv-g-bg" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="#974c86" />
          <stop offset="100%" stopColor="#5b3a9e" />
        </linearGradient>
      </defs>
      <rect width="1200" height="240" fill="url(#cv-g-bg)" />
      {lines}
      {/* a rising line chart: fits a data course */}
      <polyline points="0,200 120,180 240,190 360,150 480,160 600,110 720,125 840,80 960,95 1080,50 1200,60" fill="none" stroke="#fde68a" strokeWidth="4" />
      {[[360, 150], [600, 110], [840, 80], [1080, 50]].map(([x, y]) => (
        <circle key={x} cx={x} cy={y} r="6" fill="#fde68a" />
      ))}
    </>
  );
}

function Sunset() {
  return (
    <>
      <defs>
        <linearGradient id="cv-s-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#fbcfe8" />
          <stop offset="55%" stopColor="#fdba8c" />
          <stop offset="100%" stopColor="#f59e9e" />
        </linearGradient>
      </defs>
      <rect width="1200" height="240" fill="url(#cv-s-sky)" />
      <circle cx="600" cy="170" r="80" fill="#fff1e6" opacity="0.9" />
      {[150, 172, 194].map((y) => (
        <rect key={y} x="480" y={y} width="240" height="6" fill="#f59e9e" />
      ))}
      <path d="M0 200 C 300 180, 900 180, 1200 200 L1200 240 L0 240 Z" fill="#8a3f73" />
    </>
  );
}

function Confetti() {
  const dots = Array.from({ length: 70 }, (_, i) => {
    const x = (i * 173) % 1200;
    const y = (i * 97) % 240;
    const colors = ["#974c86", "#5b3a9e", "#f59e0b", "#10b981", "#ec4899"];
    return i % 3 === 0 ? (
      <rect key={i} x={x} y={y} width="10" height="4" rx="2" fill={colors[i % 5]} opacity="0.7" transform={`rotate(${(i * 37) % 180} ${x} ${y})`} />
    ) : (
      <circle key={i} cx={x} cy={y} r={i % 2 ? 3 : 5} fill={colors[i % 5]} opacity="0.55" />
    );
  });
  return (
    <>
      <rect width="1200" height="240" fill="#faf5ff" />
      {dots}
    </>
  );
}

export const COVER_TEMPLATES: { id: CoverTemplate; label: Key; Art: () => JSX.Element }[] = [
  { id: "mountains", label: "cover.mountains", Art: Mountains },
  { id: "waves", label: "cover.waves", Art: Waves },
  { id: "aurora", label: "cover.aurora", Art: Aurora },
  { id: "grid", label: "cover.grid", Art: Grid },
  { id: "sunset", label: "cover.sunset", Art: Sunset },
  { id: "confetti", label: "cover.confetti", Art: Confetti },
];

/** One drawn template filling its box (used for the profile and for the picker thumbnails). */
export function CoverArt({ template, className }: { template: CoverTemplate; className?: string }) {
  const Art = (COVER_TEMPLATES.find((c) => c.id === template) ?? COVER_TEMPLATES[0]).Art;
  return (
    <svg className={className} viewBox={VB} preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <Art />
    </svg>
  );
}

/** The learner's cover: uploaded image when present, else the chosen template. */
export function ProfileCover({ user, className = "h-36 sm:h-48" }: { user: User; className?: string }) {
  const src = coverSrc(user);
  const [broken, setBroken] = useState<string | null>(null);
  return (
    <div className={`relative overflow-hidden ${className}`}>
      {src && broken !== src ? (
        // eslint-disable-next-line @next/next/no-img-element -- private, cookie-authenticated image: not for next/image
        <img src={src} alt="" onError={() => setBroken(src)} className="absolute inset-0 h-full w-full object-cover" />
      ) : (
        <CoverArt template={user.cover_template} className="absolute inset-0 h-full w-full" />
      )}
    </div>
  );
}
