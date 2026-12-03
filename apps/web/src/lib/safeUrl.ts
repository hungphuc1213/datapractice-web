// apps/web/src/lib/safeUrl.ts
// XSS hardening (decision 2026-12-02): a URL that comes from data (Markdown links/images in statements,
// editorials and AI tutor answers, notification links) may only be a same-site path or http(s)/mailto.
// Anything else (javascript:, data:, vbscript:, protocol-relative //evil.com, ...) is dropped.

const SAFE_PROTOCOL = /^(https?:|mailto:)/i;

/** The URL if it is safe to put in href/src, otherwise "" (react-markdown then renders no link target). */
export function safeUrl(url: string | null | undefined): string {
  if (!url) return "";
  // Browsers ignore control characters and whitespace inside a scheme ("java\tscript:"): strip them first.
  const clean = url.replace(/[\u0000- \u007f]+/g, "");
  if (clean.startsWith("/") && !clean.startsWith("//") && !clean.startsWith("/\\")) return url.trim();
  if (clean.startsWith("#") || clean.startsWith("?")) return url.trim();
  return SAFE_PROTOCOL.test(clean) ? url.trim() : "";
}

/** Only same-site paths, for client-side navigation (router.push). */
export function safeInternalPath(url: string | null | undefined): string | null {
  const clean = (url ?? "").replace(/[\u0000- \u007f]+/g, "");
  return clean.startsWith("/") && !clean.startsWith("//") && !clean.startsWith("/\\") ? clean : null;
}
