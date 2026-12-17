// apps/web/src/app/verify/[id]/page.tsx
// Public certificate check (audit B7): anyone with the id sees whether it is valid, the holder, the course and the
// completion date, plus the certificate artwork itself. No email, no other learner data. Course certificates only.
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { BadgeCheck, Download, ShieldAlert } from "lucide-react";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { CertificateArt, useCertificateLabels } from "@/components/certificates/CertificateArt";
import { PageLoading } from "@/components/ui/States";
import { api } from "@/lib/api/client";
import { downloadCertificatePdf } from "@/lib/certificateExport";
import type { CertificateVerify } from "@/lib/api/models";
import { BRAND, formatDate } from "@/lib/format";
import { THEORY_ONLY } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";

export default function VerifyPage() {
  const { id } = useParams<{ id: string }>();
  const { t, lang } = useI18n();
  const labels = useCertificateLabels();
  const [data, setData] = useState<CertificateVerify | null>(null);
  const art = useRef<HTMLDivElement>(null);
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    api
      .verifyCertificate(id)
      .then(setData)
      .catch(() => setData({ valid: false, certificate: null }));
  }, [id]);
  const c = data?.certificate;
  return (
    <>
      <AppHeader />
      <main className="page-container py-12">
        {!data && <PageLoading />}
        {data && (
          <div className="mx-auto max-w-xl rounded-2xl border border-stone-200 bg-white p-8 text-center shadow-sm">
            {data.valid && c ? (
              <>
                <BadgeCheck className="mx-auto h-12 w-12 text-emerald-600" aria-hidden="true" />
                <h1 className="mt-3 text-2xl font-extrabold text-stone-900">{t("verify.valid")}</h1>
                <dl className="mt-6 space-y-3 text-left text-sm">
                  <div className="flex justify-between gap-4 border-b border-stone-100 pb-2">
                    <dt className="text-stone-500">{t("verify.holder")}</dt>
                    <dd className="font-semibold text-stone-900">{c.holder}</dd>
                  </div>
                  <div className="flex justify-between gap-4 border-b border-stone-100 pb-2">
                    <dt className="text-stone-500">{t("verify.course")}</dt>
                    <dd className="text-right font-semibold text-stone-900">{c.title}</dd>
                  </div>
                  <div className="flex justify-between gap-4 border-b border-stone-100 pb-2">
                    <dt className="text-stone-500">{t("verify.date")}</dt>
                    <dd className="font-semibold text-stone-900">{formatDate(c.issued_at, lang)}</dd>
                  </div>
                  <div className="flex justify-between gap-4">
                    <dt className="text-stone-500">{t("verify.id")}</dt>
                    <dd className="font-mono font-semibold text-stone-900">{c.id}</dd>
                  </div>
                </dl>
                <p className="mt-6 text-xs text-stone-400">{t("verify.issuer", { brand: BRAND })}</p>
              </>
            ) : (
              <>
                <ShieldAlert className="mx-auto h-12 w-12 text-rose-500" aria-hidden="true" />
                <h1 className="mt-3 text-2xl font-extrabold text-stone-900">{t("verify.invalid")}</h1>
                <p className="mt-2 text-sm text-stone-600">{t("verify.invalidBody", { id })}</p>
                <Link href="/" className="mt-6 inline-block text-sm font-semibold text-brand-700 underline">
                  {t("nf.courses")}
                </Link>
              </>
            )}
          </div>
        )}
        {data?.valid && c && (
          <div className="mx-auto mt-8 flex max-w-4xl justify-end">
            <button
              disabled={busy}
              onClick={async () => {
                const node = art.current?.querySelector<HTMLElement>("#certificate");
                if (!node) return;
                setBusy(true);
                try {
                  await downloadCertificatePdf(node, `LYDATA-${c.id}.pdf`);
                } finally {
                  setBusy(false);
                }
              }}
              className="flex items-center gap-1.5 rounded-xl border border-stone-200 bg-white px-4 py-2 text-sm font-semibold text-stone-800 shadow-sm disabled:opacity-60"
            >
              <Download className="h-4 w-4" /> {busy ? t("cert.preparing") : t("cert.downloadPdf")}
            </button>
          </div>
        )}
        {data?.valid && c && (
          <div ref={art} className="mx-auto mt-3 max-w-4xl overflow-hidden rounded-xl border border-stone-200 shadow-sm">
            <CertificateArt
              holder={c.holder}
              course={c.title}
              summary=""
              dateText={formatDate(c.issued_at, lang)}
              certId={c.id}
              labels={{ ...labels, completed: t((THEORY_ONLY as ReadonlySet<string>).has(c.ref) ? "cert.completedLessons" : "cert.completedProblems") }}
            />
          </div>
        )}
      </main>
      <AppFooter />
    </>
  );
}
