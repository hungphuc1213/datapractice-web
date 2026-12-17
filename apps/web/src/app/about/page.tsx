// apps/web/src/app/about/page.tsx
// About LYDATA + instructor profile (UI audit: no information about who builds the courses anywhere).
// Name / LinkedIn come from NEXT_PUBLIC_INSTRUCTOR_NAME / NEXT_PUBLIC_INSTRUCTOR_LINKEDIN (Vercel env), so the
// page never shows a made-up profile.
"use client";

import Link from "next/link";
import { Briefcase, GraduationCap, Linkedin, Target } from "lucide-react";
import { AppHeader } from "@/components/AppHeader";
import { AppFooter } from "@/components/AppFooter";
import { BRAND } from "@/lib/format";
import { useI18n } from "@/lib/i18n";

const NAME = process.env.NEXT_PUBLIC_INSTRUCTOR_NAME ?? "";
const LINKEDIN = process.env.NEXT_PUBLIC_INSTRUCTOR_LINKEDIN ?? "";

export default function AboutPage() {
  const { t } = useI18n();
  return (
    <>
      <AppHeader />
      <main className="page-container py-12">
        <p className="text-xs font-bold uppercase tracking-[0.2em] text-brand-600">{BRAND}</p>
        <h1 className="mt-1 text-3xl font-extrabold tracking-tight text-stone-900 sm:text-4xl">{t("about.title")}</h1>
        <p className="mt-4 max-w-3xl text-base leading-relaxed text-stone-600">{t("about.mission")}</p>

        <section className="mt-10 grid gap-4 sm:grid-cols-3">
          {[
            { icon: Target, h: "about.p1h", p: "about.p1" },
            { icon: GraduationCap, h: "about.p2h", p: "about.p2" },
            { icon: Briefcase, h: "about.p3h", p: "about.p3" },
          ].map(({ icon: Icon, h, p }) => (
            <div key={h} className="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">
              <Icon className="h-6 w-6 text-brand-600" aria-hidden="true" />
              <h2 className="mt-3 font-bold text-stone-900">{t(h as "about.p1h")}</h2>
              <p className="mt-1 text-sm leading-relaxed text-stone-600">{t(p as "about.p1")}</p>
            </div>
          ))}
        </section>

        <section className="mt-12 rounded-2xl border border-stone-200 bg-white p-6 shadow-sm sm:p-8">
          <h2 className="text-xl font-extrabold text-stone-900">{t("about.instructor")}</h2>
          <div className="mt-4 flex flex-col gap-5 sm:flex-row sm:items-start">
            {/* Founder photo (owner request 2026-12-15), cropped square in public/founder.jpg and filled into the circle. */}
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img
              src="/founder.jpg"
              alt={NAME || t("about.founder")}
              width={112}
              height={112}
              className="h-28 w-28 flex-none rounded-full object-cover object-[50%_30%] ring-4 ring-brand-100 shadow-sm"
            />
            <div>
              <p className="text-lg font-bold text-stone-900">{NAME || t("about.founder")}</p>
              <p className="text-sm text-brand-700">{t("about.role")}</p>
              <ul className="mt-3 list-disc space-y-1 pl-5 text-sm text-stone-600">
                <li>{t("about.exp1")}</li>
                <li>{t("about.exp2")}</li>
                <li>{t("about.exp3")}</li>
              </ul>
              {LINKEDIN && (
                <a href={LINKEDIN} target="_blank" rel="noopener noreferrer" className="mt-4 inline-flex items-center gap-1.5 text-sm font-semibold text-brand-700 underline">
                  <Linkedin className="h-4 w-4" aria-hidden="true" /> LinkedIn
                </a>
              )}
            </div>
          </div>
        </section>

        <div className="mt-10 flex flex-wrap gap-3">
          <Link href="/" className="rounded-xl bg-brand-gradient px-5 py-2.5 text-sm font-bold text-white">{t("about.ctaCourses")}</Link>
          <Link href="/pricing" className="rounded-xl border border-stone-300 px-5 py-2.5 text-sm font-bold text-stone-700">{t("about.ctaPricing")}</Link>
        </div>
      </main>
      <AppFooter />
    </>
  );
}
