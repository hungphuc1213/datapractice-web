// apps/web/src/components/Providers.tsx
"use client";

import { I18nProvider } from "@/lib/i18n";
import { ThemeProvider } from "@/lib/theme";
import { GateProvider } from "./AccessGate";

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <ThemeProvider>
      <I18nProvider>
        <GateProvider>{children}</GateProvider>
      </I18nProvider>
    </ThemeProvider>
  );
}
