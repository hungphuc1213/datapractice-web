// apps/web/src/app/layout.tsx
import type { Metadata } from "next";
import { Inter, JetBrains_Mono } from "next/font/google";
import { Providers } from "@/components/Providers";
import { getUiOverrides } from "@/lib/sanity";
import { THEME_INIT_SCRIPT } from "@/lib/theme";
import "./globals.css";

const sans = Inter({ subsets: ["latin", "vietnamese"], variable: "--font-sans" });
const mono = JetBrains_Mono({ subsets: ["latin"], variable: "--font-mono" });

export const metadata: Metadata = {
  title: "LYDATA",
  description: "Luyện SQL, Python, Excel cho Data Analyst với dữ liệu thực tế, chấm tự động.",
};

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  // Chữ giao diện sửa trên Sanity (architecture §12); lỗi -> chữ mặc định trong code.
  const ui = await getUiOverrides();
  return (
    <html lang="vi" className={`${sans.variable} ${mono.variable}`} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: THEME_INIT_SCRIPT }} />
      </head>
      <body className="font-sans">
        <Providers ui={ui}>{children}</Providers>
      </body>
    </html>
  );
}
