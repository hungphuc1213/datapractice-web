// apps/web/src/lib/features.ts
// Feature switches. NEXT_PUBLIC_* values are read when `next dev` / `next build` starts.

export const FEATURES = {
  /** "Query to insight" tab (AI feedback needs ANTHROPIC_API_KEY on the API). Off until enabled. */
  insight: process.env.NEXT_PUBLIC_FEATURE_INSIGHT === "1",
};
