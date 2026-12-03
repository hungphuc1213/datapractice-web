// apps/web/src/lib/useUser.ts
"use client";

import { useEffect, useState } from "react";
import { api } from "./api/client";
import type { User } from "./api/models";

// undefined = not loaded yet, null = guest, User = signed in. Shared by every component of the page.
let cached: User | null | undefined;
let pending: Promise<User | null> | null = null;
const listeners = new Set<(u: User | null) => void>();

function load(): Promise<User | null> {
  if (!pending) {
    pending = api
      .me()
      .catch(() => null)
      .then((u) => {
        cached = u;
        listeners.forEach((fn) => fn(u));
        return u;
      });
  }
  return pending;
}

/** { user, ready }: user is null for guests once ready is true. */
export function useAuth(): { user: User | null; ready: boolean } {
  const [user, setUser] = useState<User | null | undefined>(cached);
  useEffect(() => {
    listeners.add(setUser);
    if (cached === undefined) void load();
    else setUser(cached);
    return () => {
      listeners.delete(setUser);
    };
  }, []);
  return { user: user ?? null, ready: user !== undefined };
}

/** The signed-in user, or null (guest or still loading). */
export function useUser(): User | null {
  return useAuth().user;
}

export function clearUserCache() {
  cached = undefined;
  pending = null;
}

/** Replace the shared user after a profile change (no reload needed). */
export function setCachedUser(u: User | null) {
  cached = u;
  pending = Promise.resolve(u);
  listeners.forEach((fn) => fn(u));
}
