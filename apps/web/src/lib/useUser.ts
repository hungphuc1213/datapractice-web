// apps/web/src/lib/useUser.ts
"use client";

import { useEffect, useState } from "react";
import { api } from "./api/client";
import type { User } from "./api/models";

let cached: User | null = null;

/** The signed-in user (fetched once per page load). */
export function useUser(): User | null {
  const [user, setUser] = useState<User | null>(cached);
  useEffect(() => {
    if (cached) return;
    api
      .me()
      .then((u) => {
        cached = u;
        setUser(u);
      })
      .catch(() => undefined);
  }, []);
  return user;
}

export function clearUserCache() {
  cached = null;
}
