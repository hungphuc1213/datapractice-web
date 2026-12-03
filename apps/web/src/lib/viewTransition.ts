// apps/web/src/lib/viewTransition.ts
// Smooth course card -> course hub navigation with the View Transitions API (Chrome/Edge/Safari 18).
// Elements that share a `view-transition-name` on both pages morph into each other. Browsers without the
// API, and visitors who prefer reduced motion, get a normal navigation.
type Push = (href: string) => void;
type TransitionDoc = Document & { startViewTransition?: (update: () => Promise<void>) => unknown };

export function navigateWithTransition(push: Push, href: string): void {
  const doc = document as TransitionDoc;
  if (!doc.startViewTransition || window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    push(href);
    return;
  }
  const target = new URL(href, window.location.href).pathname;
  doc.startViewTransition(
    () =>
      new Promise<void>((resolve) => {
        push(href);
        const started = performance.now();
        // The new page is captured once the route has changed (or after 1 s at most).
        const wait = () =>
          window.location.pathname === target || performance.now() - started > 1000 ? requestAnimationFrame(() => resolve()) : requestAnimationFrame(wait);
        requestAnimationFrame(wait);
      }),
  );
}

/** Shared name of a course's title on the catalog card and on its hub page. */
export const courseTransitionName = (key: string) => `course-title-${key}`;
