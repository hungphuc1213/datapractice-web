// apps/web/src/app/not-found.tsx
// Custom 404 (audit): site header (with its search), a way back and course suggestions instead of the bare page.
"use client";

import Link from "next/link";
import { Compass, Search } from "lucide-react";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { AVAILABLE_COURSES, courseHref, courseText } from "@/lib/courses";
import { useI18n } from "@/lib/i18n";

export default function NotFound() {
  const { t } = useI18n();
  return (
    <>
      <AppHeader />
      <main className="page-container py-16 text-center">
        <Compass className="mx-auto h-12 w-12 text-brand-500" aria-hidden="true" />
        <p className="mt-4 text-sm font-bold uppercase tracking-[0.2em] text-brand-600">404</p>
        <h1 className="mt-2 text-3xl font-extrabold tracking-tight text-stone-900">{t("nf.title")}</h1>
        <p className="mx-auto mt-2 max-w-md text-stone-600">{t("nf.body")}</p>
        <p className="mx-auto mt-4 flex max-w-md items-center justify-center gap-2 text-sm text-stone-500">
          <Search className="h-4 w-4" aria-hidden="true" /> {t("nf.search")}
        </p>
        <div className="mt-8 flex flex-wrap justify-center gap-2">
          {AVAILABLE_COURSES.slice(0, 6).map((c) => (
            <Link key={c.key} href={courseHref(c)} className="rounded-full border border-stone-200 bg-white px-3 py-1.5 text-sm font-medium text-stone-700 hover:border-brand-400 hover:text-brand-700">
              {courseText(t, c).title}
            </Link>
          ))}
        </div>
        <Link href="/courses" className="mt-8 inline-block rounded-xl bg-brand-gradient px-5 py-2.5 text-sm font-bold text-white">
          {t("nf.courses")}
        </Link>
      </main>
      <AppFooter />
    </>
  );
}
