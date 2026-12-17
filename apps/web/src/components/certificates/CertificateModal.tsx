// apps/web/src/components/certificates/CertificateModal.tsx
// The certificate in a full-screen dialog: copy the verification link, download it as PDF (A4 landscape) or PNG.
// Used by /certificates ("View") and by CourseCompletionWatcher, which opens it with a congratulation banner the
// moment a learner completes a course. Downloads come from lib/certificateExport (no browser print: printing to
// PDF could save the page rotated).
"use client";

import { useRef, useState } from "react";
import { Download, FileImage, Link2, PartyPopper, X } from "lucide-react";
import { CertificateArt, useCertificateLabels } from "./CertificateArt";
import type { Certificate } from "@/lib/api/models";
import { downloadCertificatePdf, downloadCertificatePng } from "@/lib/certificateExport";
import { formatDate } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

export interface CertificateModalProps {
  issued: Certificate;
  summary: string;
  theory: boolean;
  celebrate?: boolean; // opened automatically right after the course was completed
  onClose: () => void;
}

export function CertificateModal({ issued, summary, theory, celebrate, onClose }: CertificateModalProps) {
  const { t, lang } = useI18n();
  const base = useCertificateLabels();
  const art = useRef<HTMLDivElement>(null);
  const [busy, setBusy] = useState<"pdf" | "png" | null>(null);
  const [copied, setCopied] = useState(false);
  const verifyUrl = typeof window !== "undefined" ? `${window.location.origin}/verify/${issued.id}` : `/verify/${issued.id}`;
  const fileBase = `LYDATA-${issued.title.replace(/[^A-Za-z0-9]+/g, "-").replace(/^-|-$/g, "")}-${issued.id}`;

  async function download(kind: "pdf" | "png") {
    const node = art.current?.querySelector<HTMLElement>("#certificate");
    if (!node || busy) return;
    setBusy(kind);
    try {
      if (kind === "pdf") await downloadCertificatePdf(node, `${fileBase}.pdf`);
      else await downloadCertificatePng(node, `${fileBase}.png`);
    } finally {
      setBusy(null);
    }
  }

  const btn = "flex items-center gap-1.5 rounded-xl bg-white px-4 py-2 text-sm font-semibold text-stone-800 shadow disabled:opacity-60";
  return (
    <div className="fixed inset-0 z-[70] grid place-items-center overflow-y-auto bg-stone-900/60 p-4" role="dialog" aria-modal="true">
      <div className="w-full max-w-5xl">
        {celebrate && (
          <div className="mb-3 flex items-center gap-3 rounded-2xl bg-white px-5 py-4 shadow">
            <PartyPopper className="h-8 w-8 shrink-0 text-amber-500" aria-hidden="true" />
            <div>
              <div className="font-extrabold text-stone-900">{t("cert.congratsTitle")}</div>
              <div className="text-sm text-stone-600">{t("cert.congratsBody", { course: issued.title })}</div>
            </div>
          </div>
        )}
        <div className="mb-3 flex flex-wrap justify-end gap-2">
          <button
            onClick={() => {
              void navigator.clipboard?.writeText(verifyUrl);
              setCopied(true);
            }}
            className={btn}
          >
            <Link2 className="h-4 w-4" /> {copied ? t("cert.copied") : t("cert.copyLink")}
          </button>
          <button onClick={() => void download("pdf")} disabled={busy !== null} className={btn}>
            <Download className="h-4 w-4" /> {busy === "pdf" ? t("cert.preparing") : t("cert.downloadPdf")}
          </button>
          <button onClick={() => void download("png")} disabled={busy !== null} className={btn}>
            <FileImage className="h-4 w-4" /> {busy === "png" ? t("cert.preparing") : t("cert.downloadPng")}
          </button>
          <button onClick={onClose} className="flex items-center gap-1.5 rounded-xl bg-white/90 px-3 py-2 text-sm shadow">
            <X className="h-4 w-4" /> {t("cert.close")}
          </button>
        </div>
        <div ref={art} className="overflow-hidden rounded-xl shadow-2xl">
          <CertificateArt
            holder={issued.holder}
            course={issued.title}
            summary={summary}
            dateText={formatDate(issued.issued_at, lang)}
            certId={issued.id}
            verifyText={t("cert.verifyAtUrl", { url: verifyUrl.replace(/^https?:\/\//, "") })}
            labels={{ ...base, completed: t(theory ? "cert.completedLessons" : "cert.completedProblems") }}
          />
        </div>
      </div>
    </div>
  );
}
