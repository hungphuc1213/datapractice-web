// apps/web/src/components/Providers.tsx
"use client";

import { I18nProvider } from "@/lib/i18n";
import type { UiOverrides } from "@/lib/sanity";
import { ThemeProvider } from "@/lib/theme";
import { GateProvider } from "./AccessGate";
import { ConsentGate } from "./ConsentGate";
import { CourseCompletionWatcher } from "./certificates/CourseCompletionWatcher";

export function Providers({ children, ui }: { children: React.ReactNode; ui?: UiOverrides }) {
  return (
    <ThemeProvider>
      <I18nProvider overrides={ui}>
        <GateProvider>
          <ConsentGate>
            {children}
            <CourseCompletionWatcher />
          </ConsentGate>
        </GateProvider>
      </I18nProvider>
    </ThemeProvider>
  );
}
