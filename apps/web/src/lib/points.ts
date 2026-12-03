// apps/web/src/lib/points.ts
// Ranking points per solved problem. Mirrors POINTS in apps/api/app/services/community.py
// (also returned as `points_rule` by GET /rankings); keep both in sync.
import type { Difficulty } from "@/lib/api/models";

export const POINTS: Record<Difficulty, number> = { easy: 10, medium: 20, hard: 30 };

/**
 * Opening the official solution BEFORE solving cuts the problem's points by this share; the easier the problem,
 * the bigger the cut. Mirrors REVEAL_PENALTY_PCT / POINTS_AFTER_REVEAL in apps/api/app/services/community.py.
 */
export const REVEAL_PENALTY_PCT: Record<Difficulty, number> = { easy: 70, medium: 50, hard: 30 };
export const POINTS_AFTER_REVEAL: Record<Difficulty, number> = { easy: 3, medium: 10, hard: 21 };
