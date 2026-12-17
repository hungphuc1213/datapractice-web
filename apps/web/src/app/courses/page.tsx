// apps/web/src/app/courses/page.tsx
// Old catalog address: the catalog is now the home page "/" (owner request 2026-12-15). next.config.mjs
// already sends /courses to "/" with a 308; this keeps the route safe if that redirect is ever removed.
import { permanentRedirect } from "next/navigation";

export default function OldCatalog() {
  permanentRedirect("/");
}
