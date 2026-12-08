// apps/web/src/app/revalidate/sanity/route.ts — Sanity webhook: chữ giao diện / khóa học vừa Publish
// -> làm mới cache tag "sanity" (lib/sanity.ts). Ngoài /api vì /api/* được proxy sang FastAPI.
// Kiểm chữ ký giống @sanity/webhook: header "t=<ms>,v1=<base64url HMAC-SHA256('<t>.<body>')>".
import { createHmac, timingSafeEqual } from "node:crypto";
import { revalidateTag } from "next/cache";
import { NextResponse, type NextRequest } from "next/server";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const MAX_AGE_MS = 10 * 60 * 1000;

function valid(header: string | null, body: string, secret: string): boolean {
  if (!header || !secret) return false;
  const parts = Object.fromEntries(header.split(",").map((p) => p.split("=", 2) as [string, string]));
  const ts = parts.t ?? "";
  const sig = parts.v1 ?? "";
  if (!/^\d+$/.test(ts) || !sig) return false;
  const sentMs = ts.length > 11 ? Number(ts) : Number(ts) * 1000;
  if (Math.abs(Date.now() - sentMs) > MAX_AGE_MS) return false;
  const expected = createHmac("sha256", secret).update(`${ts}.${body}`).digest("base64url");
  const a = Buffer.from(expected);
  const b = Buffer.from(sig);
  return a.length === b.length && timingSafeEqual(a, b);
}

export async function POST(req: NextRequest) {
  const secret = process.env.SANITY_WEBHOOK_SECRET ?? "";
  const body = await req.text();
  if (!valid(req.headers.get("sanity-webhook-signature"), body, secret)) {
    return NextResponse.json({ detail: "invalid signature" }, { status: 401 });
  }
  revalidateTag("sanity");
  return NextResponse.json({ revalidated: true, at: new Date().toISOString() });
}
