// apps/web/src/components/store/ZaloQrDialog.tsx
// The center's Zalo QR (public/brand/zalo-qr.png) in a small modal. Used by the checkout and by the floating
// "Tư vấn Zalo" button on /pricing (UI review 2026-12-07).
"use client";

import { useEffect } from "react";
import { MessageCircle, X } from "lucide-react";
import { useI18n } from "@/lib/i18n";

export function ZaloQrDialog({ onClose }: { onClose: () => void }) {
  const { t } = useI18n();
  return (
    <div
      className="fixed inset-0 z-[60] grid place-items-center bg-black/60 p-4"
      onClick={(e) => {
        e.stopPropagation();
        onClose();
      }}
    >
      <div
        role="dialog"
        aria-modal="true"
        aria-label={t("pay.zalo.title")}
        className="relative w-full max-w-xs rounded-3xl bg-gradient-to-b from-sky-500 to-blue-600 p-4 shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <button
          onClick={onClose}
          className="absolute right-3 top-3 grid h-8 w-8 place-items-center rounded-full bg-white/20 text-white hover:bg-white/30"
          aria-label={t("pay.close")}
        >
          <X className="h-4 w-4" />
        </button>
        {/* eslint-disable-next-line @next/next/no-img-element -- static image */}
        <img src="/brand/zalo-qr.png" alt={t("pay.zalo.alt")} width={512} height={760} className="mt-6 w-full rounded-2xl bg-white" />
        <p className="mt-3 text-center text-sm font-semibold text-white">{t("pay.zalo.hint")}</p>
      </div>
    </div>
  );
}

/** Floating button (bottom-right, above the mobile tab bar) that opens the Zalo QR. */
export function ZaloFloatingButton({ open, onOpen, onClose }: { open: boolean; onOpen: () => void; onClose: () => void }) {
  const { t } = useI18n();
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [open, onClose]);
  return (
    <>
      <button
        type="button"
        onClick={onOpen}
        className="fixed bottom-20 right-4 z-30 flex items-center gap-2 rounded-full bg-gradient-to-r from-sky-500 to-blue-600 px-4 py-3 text-sm font-bold text-white shadow-lg shadow-blue-900/25 transition hover:-translate-y-0.5 hover:shadow-xl lg:bottom-6 lg:right-6 print:hidden"
      >
        <MessageCircle className="h-5 w-5" aria-hidden="true" />
        {t("plans.zalo")}
      </button>
      {open && <ZaloQrDialog onClose={onClose} />}
    </>
  );
}
