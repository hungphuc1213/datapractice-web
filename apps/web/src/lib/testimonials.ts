// apps/web/src/lib/testimonials.ts
// Learner quotes shown on /courses (section "Học viên nói gì"). Decision 2026-12-03: no testimonials until real,
// consented ones exist, so the list starts EMPTY and the section stays hidden. Add only quotes the learner
// wrote and agreed to publish (keep the written consent). `vi` is shown in Vietnamese, `en` in English.
export interface Testimonial {
  name: string; // public name the learner agreed to, e.g. "Thảo H."
  role: { vi: string; en: string }; // e.g. "Data Analyst tại ..." (only with the learner's consent)
  quote: { vi: string; en: string };
}

export const TESTIMONIALS: Testimonial[] = [];

/** The "N learners" line is hidden below this many accounts: a tiny number reads as an empty site. */
export const SOCIAL_PROOF_MIN = 30;
