// apps/web/src/components/Logo.tsx
// LYDATA logo (public/brand/lydata-logo-v4.svg, owner file of 2026-12-07: mark + wordmark + "FROM DATA TO IMPACT", white/grey artwork
// on a transparent background). On light surfaces it is inverted to dark; on dark surfaces (dark mode,
// `dark` prop) it stays white. `compact` drops the tagline (public/brand/lydata-logo-v4-compact.svg): at header
// size the tagline is too small to read (UI review 2026-12-07).
import Link from "next/link";
import clsx from "clsx";
import { BRAND } from "@/lib/format";

export function Logo({ dark = false, compact = false, className }: { dark?: boolean; compact?: boolean; className?: string }) {
  return (
    <Link href="/courses" className="flex shrink-0 items-center" aria-label={BRAND}>
      {/* eslint-disable-next-line @next/next/no-img-element -- static SVG, no optimisation needed */}
      <img
        src={compact ? "/brand/lydata-logo-v4-compact.svg" : "/brand/lydata-logo-v4.svg"}
        alt={BRAND}
        width={120}
        height={40}
        className={clsx("h-10 w-auto select-none", !dark && "invert dark:invert-0", className)}
        draggable={false}
      />
    </Link>
  );
}
