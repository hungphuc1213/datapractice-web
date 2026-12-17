// apps/web/src/middleware.ts
// Guests can browse courses, rankings, discuss and the store. Pages that only make sense for a signed-in
// learner (their submissions) redirect to /login. The API still checks the session on every call.
import { NextResponse, type NextRequest } from "next/server";

const COOKIE = "practice_session"; // apps/api Settings.cookie_name
// The old Vercel address sends every page to the custom domain (owner request 2026-12-15), so sign-in,
// cookies and links always use one origin. Other *.vercel.app hosts (previews) are left alone.
const OLD_HOSTS = new Set(["community-lydata.vercel.app"]);
const CANONICAL_ORIGIN = "https://community.datawithly.com";
const PRIVATE_PATHS = ["/submissions", "/profile", "/certificates", "/notes", "/settings"];

export function middleware(req: NextRequest) {
  const { pathname, search } = req.nextUrl;
  if (OLD_HOSTS.has((req.headers.get("host") ?? "").toLowerCase())) {
    return NextResponse.redirect(new URL(pathname + search, CANONICAL_ORIGIN), 308);
  }
  const isPrivate = PRIVATE_PATHS.some((p) => pathname === p || pathname.startsWith(`${p}/`));
  const hasSession = Boolean(req.cookies.get(COOKIE)?.value);

  if (isPrivate && !hasSession) {
    const url = req.nextUrl.clone();
    url.pathname = "/login";
    url.search = `?next=${encodeURIComponent(pathname + search)}`;
    return NextResponse.redirect(url);
  }
  // /login is not redirected even with a cookie: the cookie may be expired. The login page asks the API.
  return NextResponse.next();
}

export const config = {
  // Skip the API proxy, Next internals and static files.
  matcher: ["/((?!api/|_next/|favicon.ico|.*\\.[a-zA-Z0-9]+$).*)"],
};
