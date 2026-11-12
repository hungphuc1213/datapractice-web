// apps/web/next.config.mjs
// The browser only talks to this Next.js server: /api/* is proxied to FastAPI, so the session
// cookie is first-party and no CORS is needed (architecture §6).
const apiTarget = process.env.API_PROXY_TARGET ?? "http://localhost:8000";

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  async rewrites() {
    return [{ source: "/api/:path*", destination: `${apiTarget}/api/:path*` }];
  },
};

export default nextConfig;
