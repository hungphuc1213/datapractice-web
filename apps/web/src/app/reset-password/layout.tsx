// apps/web/src/app/reset-password/layout.tsx
// The reset token arrives in the URL: never send it to another site in the Referer header.
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Reset password",
  referrer: "no-referrer",
  robots: { index: false, follow: false },
};

export default function ResetPasswordLayout({ children }: { children: React.ReactNode }) {
  return children;
}
