// apps/web/tailwind.config.ts
import type { Config } from "tailwindcss";
import typography from "@tailwindcss/typography";

const config: Config = {
  darkMode: "class",
  content: ["./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        // Brand colours (rose #AF445A -> plum #974C86 -> violet #8054B3). Change here to restyle the web.
        brand: {
          50: "#f9f2f7",
          100: "#f2e2ee",
          200: "#e4c4dc",
          400: "#b97aa9",
          500: "#a85c97",
          600: "#974c86",
          700: "#7e3e70",
          800: "#64325a",
          900: "#4b2644",
        },
        // Dark surfaces: top bars and the code editor card.
        ink: {
          700: "#2a2a30",
          800: "#1f1f24",
          900: "#16161a",
        },
      },
      backgroundImage: {
        // Header bars, primary buttons, accents
        "brand-gradient": "linear-gradient(90deg, #af445a 0%, #974c86 50%, #8054b3 100%)",
        "brand-gradient-diag": "linear-gradient(135deg, #af445a 0%, #974c86 50%, #8054b3 100%)",
      },
      fontFamily: {
        sans: ["var(--font-sans)", "ui-sans-serif", "system-ui", "sans-serif"],
        mono: ["var(--font-mono)", "ui-monospace", "SFMono-Regular", "monospace"],
      },
    },
  },
  plugins: [typography],
};

export default config;
