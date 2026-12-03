// apps/web/src/lib/motion.ts
// Small motion helpers for the catalog: every effect is skipped when the visitor prefers reduced motion.
"use client";

import { type RefObject, useEffect, useState } from "react";
import { flushSync } from "react-dom";

export function prefersReducedMotion(): boolean {
  return typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
}

type TransitionDoc = Document & { startViewTransition?: (update: () => void) => unknown };

/** Run a state update inside a view transition, so elements with a view-transition-name glide to their new place. */
export function withViewTransition(update: () => void): void {
  const doc = typeof document !== "undefined" ? (document as TransitionDoc) : null;
  if (!doc?.startViewTransition || prefersReducedMotion()) {
    update();
    return;
  }
  doc.startViewTransition(() => flushSync(update));
}

/** True once the element has scrolled into view (then stays true). */
export function useInView(ref: RefObject<Element>, rootMargin = "0px 0px -10% 0px"): boolean {
  const [seen, setSeen] = useState(false);
  useEffect(() => {
    const el = ref.current;
    if (!el || seen) return;
    if (typeof IntersectionObserver === "undefined") {
      setSeen(true);
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          setSeen(true);
          io.disconnect();
        }
      },
      { rootMargin },
    );
    io.observe(el);
    return () => io.disconnect();
  }, [ref, rootMargin, seen]);
  return seen;
}

/** Counts from 0 to `target` (ease-out, `ms` long) the first time `run` is true; null stays null. */
export function useCountUp(target: number | null, run = true, ms = 650): number | null {
  const [value, setValue] = useState<number | null>(null);
  useEffect(() => {
    if (target === null || !run) return;
    if (prefersReducedMotion() || target === 0) {
      setValue(target);
      return;
    }
    const start = performance.now();
    let frame = 0;
    const tick = (now: number) => {
      const p = Math.min(1, (now - start) / ms);
      setValue(Math.round(target * (1 - Math.pow(1 - p, 3))));
      if (p < 1) frame = requestAnimationFrame(tick);
    };
    frame = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(frame);
  }, [target, run, ms]);
  return value;
}
