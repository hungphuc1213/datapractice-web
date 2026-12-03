// apps/web/src/lib/useProblemTimer.ts
"use client";

import { useCallback, useEffect, useRef, useState } from "react";
import { api, timerBeacon } from "./api/client";
import type { ProblemTimer } from "./api/models";

const TICK_MS = 1000;
const HEARTBEAT_MS = 30_000;
const MAX_TICK_MS = 5_000; // a throttled/sleeping tab never adds more than this per tick
const MEMO_TTL_MS = 10 * 60_000; // how long the last shown total survives a reload / navigation
const memoKey = (slug: string) => `lydata.timer.${slug}`;

export interface SolveTimer {
  /** Milliseconds to display. */
  ms: number;
  /** Frozen at the first Accepted submit. */
  frozen: boolean;
  /** Counting right now (tab visible, signed in, not solved). */
  running: boolean;
  /** Signed-in learner: the time is saved on the server. */
  tracked: boolean;
  /** Send the unsent visible time (await before a submit). */
  flush: () => Promise<void>;
  /** Re-read the server timer (after an Accepted submit it comes back frozen). */
  refresh: () => Promise<void>;
}

/** Last total shown for this problem (sessionStorage; null when missing, stale or unavailable). */
function readMemo(slug: string): number | null {
  try {
    const raw = sessionStorage.getItem(memoKey(slug));
    if (!raw) return null;
    const { ms, at } = JSON.parse(raw) as { ms: number; at: number };
    return Date.now() - at < MEMO_TTL_MS && Number.isFinite(ms) ? ms : null;
  } catch {
    return null;
  }
}

function writeMemo(slug: string, ms: number): void {
  try {
    sessionStorage.setItem(memoKey(slug), JSON.stringify({ ms, at: Date.now() }));
  } catch {
    /* storage unavailable: the server value is used on the next visit */
  }
}

/**
 * Solve timer (decision 2026-11-17): counts only while the problem page is open and visible, accumulates
 * on the server across visits (heartbeats), and stops for good at the first Accepted submit (the worker
 * freezes it). Problems solved before the timer existed show no time and are not counted.
 *
 * The shown time never goes backwards: the server total only grows, so every server answer is merged
 * with Math.max, time already sent but not yet confirmed stays on screen, and the last shown total
 * survives switching tabs, Alt+Tab, reloads and in-app navigation (sessionStorage) while a keepalive
 * request delivers it.
 */
export function useProblemTimer(slug: string, initial: ProblemTimer | null, alreadySolved: boolean): SolveTimer {
  const tracked = initial !== null;
  const [serverMs, setServerMs] = useState(initial?.active_ms ?? 0);
  const [frozenMs, setFrozenMs] = useState<number | null>(initial?.solve_ms ?? null);
  const [pendingView, setPendingView] = useState(0);
  const [sendingView, setSendingView] = useState(0);
  const [visible, setVisible] = useState(true);
  const pending = useRef(0); // visible time not yet sent
  const sending = useRef(0); // sent, answer not received yet (still shown)
  const shown = useRef(0); // last total on screen, for the memo
  const lastTick = useRef(Date.now());
  const inFlight = useRef<Promise<void> | null>(null);

  const stopped = frozenMs !== null || alreadySolved;
  const running = visible && !stopped;

  useEffect(() => {
    const memo = tracked && initial?.solve_ms == null ? readMemo(slug) : null;
    setServerMs(Math.max(initial?.active_ms ?? 0, memo ?? 0));
    setFrozenMs(initial?.solve_ms ?? null);
    pending.current = 0;
    sending.current = 0;
    setPendingView(0);
    setSendingView(0);
    lastTick.current = Date.now();
  }, [slug, tracked, initial?.active_ms, initial?.solve_ms]);

  const apply = useCallback((t: ProblemTimer) => {
    setServerMs((s) => Math.max(s, t.active_ms)); // the server total never decreases
    if (t.solve_ms !== null) {
      setFrozenMs(t.solve_ms);
      pending.current = 0;
      setPendingView(0);
    }
  }, []);

  const flush = useCallback(
    async (keepalive = false) => {
      if (!tracked) return;
      if (inFlight.current) await inFlight.current;
      const send = Math.round(pending.current);
      if (send <= 0) return;
      pending.current -= send;
      sending.current += send;
      setPendingView(pending.current);
      setSendingView(sending.current);
      const p = api
        .timerBeat(slug, Math.min(send, 600_000), keepalive)
        .then((t) => {
          // Count what was sent before merging: the answer already includes it.
          setServerMs((s) => s + send);
          apply(t);
        })
        .catch(() => {
          pending.current += send; // retry with the next beat
          setPendingView(pending.current);
        })
        .finally(() => {
          sending.current -= send;
          setSendingView(sending.current);
          inFlight.current = null;
        });
      inFlight.current = p;
      await p;
    },
    [slug, tracked, apply],
  );

  const refresh = useCallback(async () => {
    if (!tracked) return;
    await api.timerBeat(slug, 0).then(apply).catch(() => undefined);
  }, [slug, tracked, apply]);

  // Tick while visible.
  useEffect(() => {
    if (!running) return;
    lastTick.current = Date.now();
    const id = setInterval(() => {
      const now = Date.now();
      const delta = Math.min(now - lastTick.current, MAX_TICK_MS);
      lastTick.current = now;
      pending.current += delta;
      setPendingView(pending.current);
    }, TICK_MS);
    return () => clearInterval(id);
  }, [running]);

  // Heartbeat.
  useEffect(() => {
    if (!tracked || stopped) return;
    const id = setInterval(() => void flush(), HEARTBEAT_MS);
    return () => clearInterval(id);
  }, [tracked, stopped, flush]);

  // Pause when hidden (tab switch, Alt+Tab to a window covering the browser, minimise) and send the
  // unsent time with a keepalive request; the page stays alive, so its answer is merged normally.
  useEffect(() => {
    const onVisibility = () => {
      const isVisible = document.visibilityState === "visible";
      setVisible(isVisible);
      if (!isVisible && tracked && !stopped) {
        writeMemo(slug, shown.current);
        void flush(true);
      }
      lastTick.current = Date.now();
    };
    const onPageHide = () => {
      if (!tracked || stopped) return;
      writeMemo(slug, shown.current);
      if (pending.current > 0) {
        timerBeacon(slug, Math.round(pending.current)); // the page may be gone before an answer
        pending.current = 0;
      }
    };
    onVisibility();
    document.addEventListener("visibilitychange", onVisibility);
    window.addEventListener("pagehide", onPageHide);
    return () => {
      document.removeEventListener("visibilitychange", onVisibility);
      window.removeEventListener("pagehide", onPageHide);
      onPageHide(); // leaving the problem (client-side navigation): send what is left
    };
  }, [slug, tracked, stopped, flush]);

  const ms = frozenMs ?? serverMs + sendingView + pendingView;
  shown.current = frozenMs === null ? ms : 0;

  return {
    ms,
    frozen: frozenMs !== null,
    running,
    tracked,
    flush: () => flush(false),
    refresh,
  };
}
