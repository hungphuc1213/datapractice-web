// apps/web/src/components/certificates/CertificateArt.tsx
// Course certificate artwork (owner reference "Certificate_A4_landscape", 2026-12-03): A4 landscape, ivory paper,
// brand-gradient frame + thin gold frame with diamond corners, faint guilloche circles, LYDATA wordmark,
// "CHỨNG NHẬN / HOÀN THÀNH KHÓA HỌC", the holder's name in serif italic, the course in serif, date / seal / issuer.
// Drawn on a fixed 1123 x 794 px canvas (A4 at 96 dpi) and scaled to the container, so screen, print and the
// verify page look identical. The verification id is printed small under the seal.
"use client";

import { useEffect, useRef, useState } from "react";
import { Be_Vietnam_Pro, Playfair_Display } from "next/font/google";
import { BRAND } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

const serif = Playfair_Display({ subsets: ["latin", "vietnamese"], weight: ["400", "600", "700"], style: ["normal", "italic"] });
const sans = Be_Vietnam_Pro({ subsets: ["latin", "vietnamese"], weight: ["400", "500", "600"] });

export const CERT_W = 1123;
export const CERT_H = 794;
const GOLD = "#c08f4f";
const INK = "#22173a";
const PURPLE = "#5b3a9e";
const WINE = "#8f2f5c";

export interface CertificateArtProps {
  holder: string;
  course: string;
  summary: string; // e.g. "7 chủ đề · 70 bài"
  dateText: string; // already formatted in the UI language
  certId: string;
  labels: { big: string; kicker: string; certifies: string; completed: string; date: string; issuedBy: string; idLabel: string };
  verifyText?: string; // e.g. "verify at https://…/verify/LY-…"
}

/** The fixed labels of the artwork in the UI language ("completed" depends on the course type: caller adds it). */
export function useCertificateLabels() {
  const { t } = useI18n();
  return {
    big: t("cert.big"),
    kicker: t("cert.kicker"),
    certifies: t("cert.certifies"),
    date: t("cert.date"),
    issuedBy: t("cert.issuedBy"),
    idLabel: t("cert.idLabel"),
  };
}

/** Font size that keeps a line inside `max` px (rough glyph-width estimate, serif ~0.5 em per character). */
function fit(text: string, base: number, max: number, em = 0.5): number {
  return Math.max(28, Math.min(base, Math.floor(max / Math.max(1, text.length * em))));
}

function Corner({ x, y, sx, sy }: { x: number; y: number; sx: 1 | -1; sy: 1 | -1 }) {
  // Small bracket inside each corner of the gold frame.
  return <path d={`M ${x} ${y + sy * 52} V ${y} H ${x + sx * 52}`} fill="none" stroke={GOLD} strokeWidth={2} />;
}

function Diamond({ x, y }: { x: number; y: number }) {
  return <rect x={x - 9} y={y - 9} width={18} height={18} transform={`rotate(45 ${x} ${y})`} fill={GOLD} />;
}

function Seal({ cx, cy }: { cx: number; cy: number }) {
  const beads = Array.from({ length: 40 }, (_, i) => {
    const a = (i / 40) * Math.PI * 2;
    return <circle key={i} cx={cx + Math.cos(a) * 58} cy={cy + Math.sin(a) * 58} r={5.2} fill={GOLD} />;
  });
  return (
    <g>
      {/* ribbons */}
      <path d={`M ${cx - 30} ${cy + 30} L ${cx - 46} ${cy + 96} L ${cx - 28} ${cy + 86} L ${cx - 14} ${cy + 100} L ${cx - 4} ${cy + 40} Z`} fill="#8a2c5c" />
      <path d={`M ${cx + 30} ${cy + 30} L ${cx + 46} ${cy + 96} L ${cx + 28} ${cy + 86} L ${cx + 14} ${cy + 100} L ${cx + 4} ${cy + 40} Z`} fill="#5b3a9e" />
      {beads}
      <circle cx={cx} cy={cy} r={52} fill="url(#cert-seal)" />
      <circle cx={cx} cy={cy} r={42} fill="none" stroke="#ffffff" strokeOpacity={0.55} strokeWidth={1.5} />
      <path d={`M ${cx - 20} ${cy + 1} L ${cx - 6} ${cy + 15} L ${cx + 22} ${cy - 15}`} fill="none" stroke="#fff" strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />
    </g>
  );
}

export function CertificateArt({ holder, course, summary, dateText, certId, labels, verifyText }: CertificateArtProps) {
  const box = useRef<HTMLDivElement>(null);
  const [scale, setScale] = useState(1);
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    const update = () => setScale(el.clientWidth / CERT_W);
    update();
    const ro = new ResizeObserver(update);
    ro.observe(el);
    return () => ro.disconnect();
  }, []);

  const cx = CERT_W / 2;
  const nameSize = fit(holder, 84, 760, 0.52);
  const courseSize = fit(course, 60, 860, 0.52);

  return (
    <div ref={box} className="keep-light relative w-full overflow-hidden" style={{ aspectRatio: `${CERT_W} / ${CERT_H}` }}>
      <div
        id="certificate"
        className={`${sans.className} absolute left-0 top-0 origin-top-left bg-[#fffdf8] text-center print:!transform-none`}
        style={{ width: CERT_W, height: CERT_H, transform: `scale(${scale})`, color: INK }}
      >
        {/* Frame, guilloche, seal: one SVG layer under the text */}
        <svg className="absolute inset-0" width={CERT_W} height={CERT_H} viewBox={`0 0 ${CERT_W} ${CERT_H}`} aria-hidden="true">
          <defs>
            <linearGradient id="cert-frame" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#a33c6a" />
              <stop offset="100%" stopColor="#5f3fa6" />
            </linearGradient>
            <linearGradient id="cert-seal" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stopColor="#a33c6a" />
              <stop offset="100%" stopColor="#5f3fa6" />
            </linearGradient>
            <linearGradient id="cert-rule" gradientUnits="userSpaceOnUse" x1={cx - 300} y1={0} x2={cx + 300} y2={0}>
              <stop offset="0%" stopColor="#a33c6a" stopOpacity={0} />
              <stop offset="35%" stopColor="#a33c6a" />
              <stop offset="70%" stopColor="#5f3fa6" />
              <stop offset="100%" stopColor="#5f3fa6" stopOpacity={0} />
            </linearGradient>
          </defs>
          {[230, 270, 310].map((r) => (
            <circle key={r} cx={cx} cy={CERT_H / 2} r={r} fill="none" stroke="#e9e4ea" strokeWidth={1.2} />
          ))}
          <rect x={20} y={20} width={CERT_W - 40} height={CERT_H - 40} fill="none" stroke="url(#cert-frame)" strokeWidth={6} />
          <rect x={36} y={36} width={CERT_W - 72} height={CERT_H - 72} rx={10} fill="none" stroke={GOLD} strokeWidth={1.6} />
          <Diamond x={36} y={36} />
          <Diamond x={CERT_W - 36} y={36} />
          <Diamond x={36} y={CERT_H - 36} />
          <Diamond x={CERT_W - 36} y={CERT_H - 36} />
          <Corner x={52} y={52} sx={1} sy={1} />
          <Corner x={CERT_W - 52} y={52} sx={-1} sy={1} />
          <Corner x={52} y={CERT_H - 52} sx={1} sy={-1} />
          <Corner x={CERT_W - 52} y={CERT_H - 52} sx={-1} sy={-1} />
          <line x1={cx - 24} y1={112} x2={cx + 24} y2={112} stroke={GOLD} strokeWidth={1.5} />
          <line x1={cx - 300} y1={392} x2={cx + 300} y2={392} stroke="url(#cert-rule)" strokeWidth={2} />
          {/* signature lines */}
          <line x1={130} y1={668} x2={340} y2={668} stroke={GOLD} strokeWidth={1.2} />
          <line x1={CERT_W - 340} y1={668} x2={CERT_W - 130} y2={668} stroke={GOLD} strokeWidth={1.2} />
          <Seal cx={cx} cy={624} />
        </svg>

        <div className="absolute inset-x-0" style={{ top: 78 }}>
          <div style={{ color: PURPLE, fontSize: 17, fontWeight: 600, letterSpacing: "0.5em", paddingLeft: "0.5em" }}>{BRAND}</div>
        </div>
        <div className={`${serif.className} absolute inset-x-0`} style={{ top: 128, fontSize: 64, fontWeight: 600, letterSpacing: "0.08em", lineHeight: 1.1 }}>
          {labels.big}
        </div>
        <div className="absolute inset-x-0" style={{ top: 212, color: WINE, fontSize: 15, fontWeight: 600, letterSpacing: "0.32em" }}>
          {labels.kicker}
        </div>
        <div className="absolute inset-x-0" style={{ top: 252, color: "#6b6476", fontSize: 16 }}>
          {labels.certifies}
        </div>
        <div
          className={`${serif.className} absolute inset-x-0 italic`}
          style={{ top: 382 - nameSize * 1.12, fontSize: nameSize, fontWeight: 600, lineHeight: 1.12, whiteSpace: "nowrap" }}
        >
          {holder}
        </div>
        <div className="absolute inset-x-0" style={{ top: 408, color: "#6b6476", fontSize: 16 }}>
          {labels.completed}
        </div>
        <div className={`${serif.className} absolute inset-x-0`} style={{ top: 440, color: PURPLE, fontSize: courseSize, fontWeight: 700, lineHeight: 1.1, whiteSpace: "nowrap" }}>
          {course}
        </div>
        <div className="absolute inset-x-0" style={{ top: 440 + courseSize * 1.1 + 8, color: "#6b6476", fontSize: 14 }}>
          {summary}
        </div>

        {/* Date (left) and issuer (right) above their gold lines */}
        <div className="absolute" style={{ left: 130, width: 210, top: 590 }}>
          <div style={{ color: "#6b6476", fontSize: 12, letterSpacing: "0.18em", textTransform: "uppercase" }}>{labels.date}</div>
          <div style={{ marginTop: 10, fontSize: 19, fontWeight: 600 }}>{dateText}</div>
        </div>
        <div className="absolute" style={{ right: 130, width: 210, top: 590 }}>
          <div style={{ color: "#6b6476", fontSize: 12, letterSpacing: "0.18em", textTransform: "uppercase" }}>{labels.issuedBy}</div>
          <div style={{ marginTop: 10, fontSize: 19, fontWeight: 600, letterSpacing: "0.3em", paddingLeft: "0.3em" }}>{BRAND}</div>
        </div>
        <div className="absolute inset-x-0" style={{ top: 736, color: "#8a8494", fontSize: 10.5, letterSpacing: "0.04em" }}>
          {labels.idLabel} <span style={{ fontWeight: 600, color: "#4a4357" }}>{certId}</span>
          {verifyText ? ` · ${verifyText}` : ""}
        </div>
      </div>
    </div>
  );
}
