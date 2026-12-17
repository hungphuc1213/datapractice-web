// apps/web/next.config.mjs
// The browser only talks to this Next.js server: /api/* is proxied to FastAPI, so the session
// cookie is first-party and no CORS is needed (architecture §6).
// Trimmed: a value piped in from a Windows shell can carry a trailing "\r" or space, which breaks the host name.
const apiTarget = (process.env.API_PROXY_TARGET ?? "http://localhost:8000").trim().replace(/\/+$/, "");

// Security headers on every page and on /api (decision 2026-12-02):
// - Clickjacking: no other site may show this app inside a frame (CSP frame-ancestors + legacy X-Frame-Options).
// - XSS defence in depth: no plugins (object-src), no <base> hijack, forms only post to this site,
//   no MIME sniffing. Rendering stays text-only (React escaping, Markdown without raw HTML, safeUrl).
const SECURITY_HEADERS = [
  {
    key: "Content-Security-Policy",
    value: "frame-ancestors 'none'; object-src 'none'; base-uri 'self'; form-action 'self'",
  },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
];

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  poweredByHeader: false,
  async headers() {
    return [{ source: "/:path*", headers: SECURITY_HEADERS }];
  },
  async redirects() {
    // The catalog is the home page (owner request 2026-12-15). Only the exact path: /courses/<slug> stays.
    return [{ source: "/courses", destination: "/", permanent: true }];
  },
  async rewrites() {
    return [{ source: "/api/:path*", destination: `${apiTarget}/api/:path*` }];
  },
};

export default nextConfig;
