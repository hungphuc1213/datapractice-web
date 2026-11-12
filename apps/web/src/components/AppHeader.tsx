// apps/web/src/components/AppHeader.tsx
import Link from "next/link";
import { Logo } from "./Logo";
import { UserMenu } from "./UserMenu";

/** Header of the list pages (topics, problems, submissions). The workspace has its own bar. */
export function AppHeader() {
  return (
    <header className="sticky top-0 z-20 border-b border-slate-200 bg-white/90 backdrop-blur">
      <div className="mx-auto flex h-14 max-w-6xl items-center justify-between px-6">
        <div className="flex items-center gap-8">
          <Logo />
          <nav className="flex gap-5 text-sm font-medium text-slate-600">
            <Link href="/problems" className="hover:text-slate-900">
              Problems
            </Link>
            <Link href="/submissions" className="hover:text-slate-900">
              Submissions
            </Link>
          </nav>
        </div>
        <UserMenu />
      </div>
    </header>
  );
}
