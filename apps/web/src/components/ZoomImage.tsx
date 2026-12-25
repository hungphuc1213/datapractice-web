// apps/web/src/components/ZoomImage.tsx
// Screenshot that opens full screen on click (Esc, the button or a click closes it). Small pictures keep their size.
"use client";

import { useEffect, useState } from "react";
import { createPortal } from "react-dom";
import { Maximize2, X } from "lucide-react";
import { useI18n } from "@/lib/i18n";

export function ZoomImage({ src, alt, className = "" }: { src: string; alt: string; className?: string }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);

  useEffect(() => {
    if (!open) return;
    const esc = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    window.addEventListener("keydown", esc);
    document.body.style.overflow = "hidden";
    return () => {
      window.removeEventListener("keydown", esc);
      document.body.style.overflow = "";
    };
  }, [open]);

  return (
    <>
      <button
        type="button"
        onClick={() => setOpen(true)}
        aria-label={`${t("quiz.zoom")}: ${alt}`}
        className={`group relative mx-auto block w-fit max-w-full cursor-zoom-in overflow-hidden rounded-xl border border-stone-200 bg-white focus-visible:outline-none focus-visible:ring-4 focus-visible:ring-brand-200 ${className}`}
      >
        {/* eslint-disable-next-line @next/next/no-img-element -- static WebP from /public, already sized and compressed */}
        <img src={src} alt={alt} loading="lazy" className="m-0 block h-auto max-h-[460px] w-auto max-w-full" />
        <span className="absolute bottom-2 right-2 grid h-7 w-7 place-items-center rounded-lg bg-black/55 text-white opacity-0 transition group-hover:opacity-100 group-focus-visible:opacity-100" aria-hidden="true">
          <Maximize2 className="h-3.5 w-3.5" />
        </span>
      </button>
      {open &&
        createPortal(
          <div role="dialog" aria-modal="true" aria-label={alt} className="fixed inset-0 z-50 flex flex-col bg-black/85 p-3 sm:p-6" onClick={() => setOpen(false)}>
            <button type="button" autoFocus aria-label={t("quiz.close")} className="mb-2 self-end rounded-lg bg-white/15 p-2 text-white hover:bg-white/25">
              <X className="h-5 w-5" />
            </button>
            <div className="flex min-h-0 flex-1 overflow-auto">
              {/* eslint-disable-next-line @next/next/no-img-element -- same picture */}
              <img src={src} alt={alt} className="m-auto h-auto min-w-[min(100%,900px)] max-w-[max(100%,900px)] rounded-lg bg-white" />
            </div>
          </div>,
          document.body,
        )}
    </>
  );
}
