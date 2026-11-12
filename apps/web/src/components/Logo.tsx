// apps/web/src/components/Logo.tsx
import Link from "next/link";
import { Database } from "lucide-react";
import { BRAND } from "@/lib/format";

export function Logo() {
  return (
    <Link href="/problems" className="flex items-center gap-2 text-[19px] font-bold tracking-tight text-slate-900">
      <span className="grid h-8 w-8 place-items-center rounded-full bg-brand-600 text-white">
        <Database className="h-4 w-4" strokeWidth={2.5} />
      </span>
      {BRAND}
    </Link>
  );
}
